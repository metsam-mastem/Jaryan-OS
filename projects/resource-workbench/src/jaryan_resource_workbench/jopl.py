from __future__ import annotations

import hashlib
import re
import struct
from dataclasses import dataclass

MAGIC = b"JOPL"
PROTOCOL_VERSION = 1
FLAG_REPAIR = 0x01
KNOWN_FLAGS = FLAG_REPAIR
MAX_PAYLOAD_BYTES = 64 * 1024 * 1024
HEADER = struct.Struct(">4sBB32s16sIII32s")
HEX_64 = re.compile(r"^[0-9a-f]{64}$")
HEX_32 = re.compile(r"^[0-9a-f]{32}$")


class PacketError(ValueError):
    pass


@dataclass(frozen=True)
class Packet:
    root_id: str
    volume_id: str
    shard_index: int
    shard_count: int
    payload: bytes
    is_repair: bool = False


def encode_packet(packet: Packet) -> bytes:
    if not HEX_64.fullmatch(packet.root_id):
        raise PacketError("root_id must be 64 lowercase hexadecimal characters")
    if not HEX_32.fullmatch(packet.volume_id):
        raise PacketError("volume_id must be 32 lowercase hexadecimal characters")
    if not isinstance(packet.payload, bytes) or len(packet.payload) > MAX_PAYLOAD_BYTES:
        raise PacketError("payload must be bytes within the configured size limit")
    if not (1 <= packet.shard_count <= 0xFFFFFFFF):
        raise PacketError("shard_count is outside the supported range")
    if not (0 <= packet.shard_index < packet.shard_count):
        raise PacketError("shard_index must be less than shard_count")
    flags = FLAG_REPAIR if packet.is_repair else 0
    digest = hashlib.sha256(b"JOPL-PAYLOAD-v1\0" + packet.payload).digest()
    header = HEADER.pack(
        MAGIC, PROTOCOL_VERSION, flags, bytes.fromhex(packet.root_id),
        bytes.fromhex(packet.volume_id), packet.shard_index, packet.shard_count,
        len(packet.payload), digest
    )
    return header + packet.payload


def decode_packet(data: bytes) -> Packet:
    if not isinstance(data, bytes) or len(data) < HEADER.size:
        raise PacketError("packet is shorter than the fixed header")
    magic, version, flags, root, volume, index, count, length, expected_digest = HEADER.unpack_from(data)
    if magic != MAGIC:
        raise PacketError("invalid packet magic")
    if version != PROTOCOL_VERSION:
        raise PacketError("unsupported protocol version")
    if flags & ~KNOWN_FLAGS:
        raise PacketError("packet contains unknown flags")
    if count == 0 or index >= count:
        raise PacketError("invalid shard index/count")
    if length > MAX_PAYLOAD_BYTES:
        raise PacketError("payload length exceeds configured limit")
    if len(data) != HEADER.size + length:
        raise PacketError("packet length does not match declared payload length")
    payload = data[HEADER.size:]
    actual_digest = hashlib.sha256(b"JOPL-PAYLOAD-v1\0" + payload).digest()
    if actual_digest != expected_digest:
        raise PacketError("payload digest mismatch")
    return Packet(
        root_id=root.hex(), volume_id=volume.hex(), shard_index=index,
        shard_count=count, payload=payload, is_repair=bool(flags & FLAG_REPAIR)
    )
