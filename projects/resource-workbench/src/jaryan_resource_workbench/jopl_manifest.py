from __future__ import annotations

import hashlib
import json
import re
from typing import Any

HEX64 = re.compile(r"^[a-f0-9]{64}$")
HEX32 = re.compile(r"^[a-f0-9]{32}$")
MAX_SHARDS = 1_000_000
MAX_PACKET_BYTES = 64 * 1024 * 1024


class ManifestError(ValueError):
    pass


def validate_manifest(value: Any) -> dict:
    if not isinstance(value, dict):
        raise ManifestError("manifest must be a JSON object")
    required = {
        "format", "version", "content_root_id", "volume_id",
        "packet_count", "shards", "fec", "total_payload_bytes",
    }
    if set(value) != required:
        raise ManifestError("manifest fields do not match the JOPL v1 contract")
    if value["format"] != "jopl-manifest" or value["version"] != 1:
        raise ManifestError("unsupported JOPL manifest format or version")
    if not isinstance(value["content_root_id"], str) or not HEX64.fullmatch(value["content_root_id"]):
        raise ManifestError("content_root_id must be a lowercase SHA-256 identifier")
    if not isinstance(value["volume_id"], str) or not HEX32.fullmatch(value["volume_id"]):
        raise ManifestError("volume_id must be a 128-bit lowercase hexadecimal identifier")
    shards = value["shards"]
    if not isinstance(shards, list) or not 1 <= len(shards) <= MAX_SHARDS:
        raise ManifestError("shards must be a non-empty bounded array")
    if type(value["packet_count"]) is not int or value["packet_count"] != len(shards):
        raise ManifestError("packet_count must equal the number of shard descriptors")
    indexes = set()
    normalized = []
    total = 0
    for shard in shards:
        if not isinstance(shard, dict) or set(shard) != {
            "shard_index", "packet_sha256", "payload_length", "is_repair"
        }:
            raise ManifestError("invalid shard descriptor fields")
        index = shard["shard_index"]
        length = shard["payload_length"]
        if type(index) is not int or not 0 <= index < len(shards):
            raise ManifestError("shard_index is outside the manifest range")
        if index in indexes:
            raise ManifestError("duplicate shard_index")
        indexes.add(index)
        if not isinstance(shard["packet_sha256"], str) or not HEX64.fullmatch(shard["packet_sha256"]):
            raise ManifestError("packet_sha256 must be a lowercase SHA-256 identifier")
        if type(length) is not int or not 0 <= length <= MAX_PACKET_BYTES:
            raise ManifestError("payload_length is outside the configured limit")
        if type(shard["is_repair"]) is not bool:
            raise ManifestError("is_repair must be boolean")
        total += length
        normalized.append({
            "shard_index": index,
            "packet_sha256": shard["packet_sha256"],
            "payload_length": length,
            "is_repair": shard["is_repair"],
        })
    if indexes != set(range(len(shards))):
        raise ManifestError("shard indexes must form a complete zero-based range")
    if type(value["total_payload_bytes"]) is not int or value["total_payload_bytes"] != total:
        raise ManifestError("total_payload_bytes does not match the shard descriptors")
    fec = value["fec"]
    if not isinstance(fec, dict) or set(fec) != {"algorithm", "data_shards", "repair_shards"}:
        raise ManifestError("invalid FEC descriptor")
    if (
        fec["algorithm"] != "none"
        or type(fec["data_shards"]) is not int
        or fec["data_shards"] != len(shards)
        or type(fec["repair_shards"]) is not int
        or fec["repair_shards"] != 0
    ):
        raise ManifestError("JOPL v1 currently permits only explicit no-FEC manifests")
    return {
        "format": "jopl-manifest",
        "version": 1,
        "content_root_id": value["content_root_id"],
        "volume_id": value["volume_id"],
        "packet_count": len(shards),
        "shards": sorted(normalized, key=lambda item: item["shard_index"]),
        "fec": {"algorithm": "none", "data_shards": len(shards), "repair_shards": 0},
        "total_payload_bytes": total,
    }


def canonical_manifest_bytes(value: Any) -> bytes:
    normalized = validate_manifest(value)
    return json.dumps(
        normalized, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False
    ).encode("utf-8")


def manifest_id(value: Any) -> str:
    return hashlib.sha256(b"JOPL-MANIFEST-v1\0" + canonical_manifest_bytes(value)).hexdigest()
