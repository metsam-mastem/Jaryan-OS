# JOPL — JARYAN Optical Packet Layout

**Protocol ID:** JOPL  
**Version:** 1  
**Implementation status:** Binary framing reference implementation; FEC, optical encoding, signing and encryption are not implemented.

## Binary packet layout

All integer fields use unsigned big-endian encoding. The fixed header is 98 bytes.

| Offset | Width | Field | Constraint |
|---:|---:|---|---|
| 0 | 4 | Magic | ASCII `JOPL` |
| 4 | 1 | Protocol version | `1` |
| 5 | 1 | Flags | bit 0 = repair shard; other bits rejected |
| 6 | 32 | Root ID | raw SHA-256 bytes |
| 38 | 16 | Volume ID | 128-bit identifier |
| 54 | 4 | Shard index | less than shard count |
| 58 | 4 | Shard count | non-zero |
| 62 | 4 | Payload length | maximum 64 MiB in v1 |
| 66 | 32 | Payload digest | SHA-256 with domain prefix |
| 98 | variable | Payload | exact declared length |

Payload digest input is `JOPL-PAYLOAD-v1\0 || payload`. This domain separation prevents accidental reuse of a plain file digest as a packet digest.

## Validation order

1. Check minimum fixed-header length.
2. Validate magic, version and reserved flags.
3. Validate shard index/count.
4. Reject declared payload sizes above the hard limit before slicing or allocation.
5. Require exact packet length; trailing bytes are rejected.
6. Verify payload digest before admission to the Content Vault.

## Identity and storage

`root_id` refers to an existing Content Vault manifest. `volume_id` groups transport packets for one export session. Shard indexes are local to the volume. Packet framing does not create another object store and does not change Content Vault chunk IDs.

## Explicit non-goals in v1

- No claim of compression or size reduction.
- No encryption or publisher authentication.
- No cross-shard FEC or recovery from missing packets.
- No QR rendering or optical scan pipeline.
- No arbitrary payload execution.

The next protocol gate is canonical manifest encoding and signed provenance. FEC selection must follow measured loss patterns and mobile CPU/RAM benchmarks.
