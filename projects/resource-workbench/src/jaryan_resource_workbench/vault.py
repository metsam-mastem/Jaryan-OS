from __future__ import annotations

import bz2
import hashlib
import json
import lzma
import os
import re
import stat
import struct
import tempfile
import zlib
from pathlib import Path, PurePosixPath
from typing import Iterator

MAGIC = b"JRWOBJ1\n"
HEADER = struct.Struct(">8sBQ")
DIGEST_RE = re.compile(r"^[0-9a-f]{64}$")
MAX_CHUNK_BYTES = 64 * 1024 * 1024
DEFAULT_EXCLUDES = {".git", "__pycache__", ".jrw-vault"}
PROFILES = {"fast", "balanced", "maximum"}


class VaultError(RuntimeError):
    pass


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_json(value: object) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")


def _ensure_safe_directory(path: Path) -> None:
    path = Path(path).absolute()
    current = Path(path.anchor)
    for part in path.parts[1:]:
        current = current / part
        if current.is_symlink():
            raise VaultError("symlink in vault directory path rejected: " + str(current))
        if current.exists():
            if not current.is_dir():
                raise VaultError("non-directory in vault path: " + str(current))
        else:
            current.mkdir()


def _atomic_write(path: Path, data: bytes) -> None:
    _ensure_safe_directory(path.parent)
    fd, temp_name = tempfile.mkstemp(prefix=".jrw-", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(data)
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(temp_name, path)
    except Exception:
        try:
            os.unlink(temp_name)
        except FileNotFoundError:
            pass
        raise


def _gear_table() -> tuple[int, ...]:
    return tuple(
        int.from_bytes(hashlib.sha256(b"JRW-GEAR-CDC-v1" + bytes([i])).digest()[:8], "big")
        for i in range(256)
    )


GEAR = _gear_table()


def iter_chunks(path: Path, min_size: int = 256 * 1024, average_size: int = 1024 * 1024,
                max_size: int = 4 * 1024 * 1024) -> Iterator[bytes]:
    if not (0 < min_size <= average_size <= max_size <= MAX_CHUNK_BYTES):
        raise VaultError("invalid content-defined chunking bounds")
    mask = (1 << (average_size.bit_length() - 1)) - 1
    buffer = bytearray()
    rolling = 0
    with path.open("rb") as stream:
        while True:
            block = stream.read(64 * 1024)
            if not block:
                break
            for byte in block:
                buffer.append(byte)
                rolling = ((rolling << 1) + GEAR[byte]) & 0xFFFFFFFFFFFFFFFF
                length = len(buffer)
                if length >= min_size and ((rolling & mask) == 0 or length >= max_size):
                    yield bytes(buffer)
                    buffer.clear()
                    rolling = 0
    if buffer:
        yield bytes(buffer)


def _compress_candidates(profile: str) -> list[tuple[str, object]]:
    if profile not in PROFILES:
        raise VaultError("compression profile must be fast, balanced or maximum")
    if profile == "fast":
        candidates: list[tuple[str, object]] = [("zlib", lambda b: zlib.compress(b, 3))]
    elif profile == "balanced":
        candidates = [
            ("zlib", lambda b: zlib.compress(b, 6)),
            ("bz2", lambda b: bz2.compress(b, compresslevel=5)),
        ]
    else:
        candidates = [
            ("zlib", lambda b: zlib.compress(b, 9)),
            ("bz2", lambda b: bz2.compress(b, compresslevel=9)),
            ("lzma", lambda b: lzma.compress(b, preset=3)),
        ]
    try:
        import zstandard  # type: ignore
        level = 3 if profile == "balanced" else (1 if profile == "fast" else 12)
        candidates.append(("zstd", lambda b: zstandard.ZstdCompressor(level=level).compress(b)))
    except ImportError:
        pass
    return candidates


def compress_chunk(raw: bytes, profile: str = "balanced", min_saving: float = 0.01) -> tuple[str, bytes]:
    if not 0.0 <= min_saving < 1.0:
        raise VaultError("minimum compression saving must be between 0 and 1")
    best_codec, best = "raw", raw
    for codec, encoder in _compress_candidates(profile):
        packed = encoder(raw)
        if len(packed) < len(best):
            best_codec, best = codec, packed
    if best_codec != "raw" and len(best) > int(len(raw) * (1.0 - min_saving)):
        return "raw", raw
    return best_codec, best


def _decompress(codec: str, packed: bytes, expected_size: int) -> bytes:
    if expected_size < 0 or expected_size > MAX_CHUNK_BYTES:
        raise VaultError("object declares an invalid uncompressed size")
    limit = expected_size + 1
    if codec == "raw":
        raw = packed
    elif codec == "zlib":
        decoder = zlib.decompressobj()
        raw = decoder.decompress(packed, limit)
        if not decoder.eof or decoder.unused_data or decoder.unconsumed_tail:
            raise VaultError("invalid or oversized zlib object")
    elif codec == "bz2":
        decoder = bz2.BZ2Decompressor()
        raw = decoder.decompress(packed, max_length=limit)
        if not decoder.eof or decoder.unused_data:
            raise VaultError("invalid or oversized bzip2 object")
    elif codec == "lzma":
        decoder = lzma.LZMADecompressor()
        raw = decoder.decompress(packed, max_length=limit)
        if not decoder.eof or decoder.unused_data:
            raise VaultError("invalid or oversized lzma object")
    elif codec == "zstd":
        try:
            import zstandard  # type: ignore
        except ImportError as exc:
            raise VaultError("zstd object requires the optional zstandard package") from exc
        raw = zstandard.ZstdDecompressor().decompress(packed, max_output_size=limit)
    else:
        raise VaultError("unsupported object codec: " + codec)
    if len(raw) != expected_size:
        raise VaultError("object decompressed size mismatch")
    return raw


class ContentVault:
    def __init__(self, root: Path):
        self.root = Path(root).expanduser().resolve()
        self.objects = self.root / "objects" / "sha256"
        self.manifests = self.root / "manifests"

    def _object_path(self, digest: str) -> Path:
        if not DIGEST_RE.fullmatch(digest):
            raise VaultError("invalid SHA-256 object identifier")
        return self.objects / digest[:2] / (digest + ".jobj")

    def _put_chunk(self, raw: bytes, profile: str) -> tuple[dict, bool]:
        digest = sha256(raw)
        target = self._object_path(digest)
        if target.exists():
            existing = self._read_chunk(digest)
            if existing != raw:
                raise VaultError("content-addressed object collision or corruption")
            return {"sha256": digest, "raw_size": len(raw)}, True
        codec, packed = compress_chunk(raw, profile)
        codec_bytes = codec.encode("ascii")
        if len(codec_bytes) > 255:
            raise VaultError("codec identifier too long")
        payload = HEADER.pack(MAGIC, len(codec_bytes), len(raw)) + codec_bytes + packed
        _atomic_write(target, payload)
        if self._read_chunk(digest) != raw:
            target.unlink(missing_ok=True)
            raise VaultError("new object failed read-after-write verification")
        return {"sha256": digest, "raw_size": len(raw)}, False

    def _read_chunk(self, digest: str) -> bytes:
        path = self._object_path(digest)
        _ensure_safe_directory(path.parent)
        if path.is_symlink() or not path.is_file():
            raise VaultError("missing or unsafe object: " + digest)
        with path.open("rb") as stream:
            fixed = stream.read(HEADER.size)
            if len(fixed) != HEADER.size:
                raise VaultError("truncated object header: " + digest)
            magic, codec_len, raw_size = HEADER.unpack(fixed)
            if magic != MAGIC or codec_len < 1 or raw_size > MAX_CHUNK_BYTES:
                raise VaultError("invalid object header: " + digest)
            codec_raw = stream.read(codec_len)
            if len(codec_raw) != codec_len:
                raise VaultError("truncated codec header: " + digest)
            try:
                codec = codec_raw.decode("ascii")
            except UnicodeDecodeError as exc:
                raise VaultError("invalid codec header") from exc
            packed = stream.read(MAX_CHUNK_BYTES + 1024)
            if stream.read(1):
                raise VaultError("compressed object exceeds safety limit")
        raw = _decompress(codec, packed, raw_size)
        if sha256(raw) != digest:
            raise VaultError("object SHA-256 mismatch: " + digest)
        return raw

    def _manifest_path(self, root_id: str) -> Path:
        if not DIGEST_RE.fullmatch(root_id):
            raise VaultError("invalid manifest root identifier")
        return self.manifests / (root_id + ".json")

    def _load_manifest(self, root_id: str) -> dict:
        path = self._manifest_path(root_id)
        _ensure_safe_directory(path.parent)
        if path.is_symlink() or not path.is_file():
            raise VaultError("manifest not found or unsafe")
        raw = path.read_bytes()
        if sha256(raw) != root_id:
            raise VaultError("manifest root hash mismatch")
        try:
            manifest = json.loads(raw.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise VaultError("manifest is not valid UTF-8 JSON") from exc
        if not isinstance(manifest, dict):
            raise VaultError("manifest root must be a JSON object")
        if manifest.get("schema_version") != 1 or manifest.get("hash_algorithm") != "sha256":
            raise VaultError("unsupported manifest schema or hash algorithm")
        return manifest

    @staticmethod
    def _safe_relative_path(value: object) -> PurePosixPath:
        if not isinstance(value, str) or not value or "\x00" in value or "\\" in value:
            raise VaultError("invalid manifest path")
        path = PurePosixPath(value)
        if not path.parts or path.is_absolute() or any(part in {"", ".", ".."} for part in path.parts):
            raise VaultError("unsafe manifest path: " + value)
        if re.match(r"^[A-Za-z]:", path.parts[0]):
            raise VaultError("Windows drive path rejected")
        return path

    def pack(self, source: Path, profile: str = "balanced",
             exclude_dirs: set[str] | None = None) -> dict:
        original_source = Path(source).expanduser()
        if original_source.is_symlink():
            raise VaultError("source directory symlink rejected")
        source = original_source.resolve(strict=True)
        if not source.is_dir():
            raise VaultError("source must be a regular directory")
        try:
            if os.path.commonpath([str(source), str(self.root)]) == str(source):
                raise VaultError("vault must not be located inside the source directory")
        except ValueError:
            pass
        excluded = DEFAULT_EXCLUDES if exclude_dirs is None else set(exclude_dirs)
        entries: list[dict] = []
        directories: list[str] = []
        logical_bytes = 0
        chunks_added = 0
        chunks_reused = 0
        stored_added = 0

        for current, dirnames, filenames in os.walk(source, topdown=True, followlinks=False):
            current_path = Path(current)
            kept_dirs = []
            for name in sorted(dirnames):
                child = current_path / name
                if name in excluded:
                    continue
                if child.is_symlink():
                    raise VaultError("directory symlink rejected: " + str(child))
                if not child.is_dir():
                    raise VaultError("non-directory entry in directory list")
                kept_dirs.append(name)
                rel_dir = child.relative_to(source).as_posix()
                rel_dir.encode("utf-8", "strict")
                directories.append(rel_dir)
            dirnames[:] = kept_dirs

            for name in sorted(filenames):
                path = current_path / name
                if path.is_symlink():
                    raise VaultError("file symlink rejected: " + str(path))
                info = path.stat(follow_symlinks=False)
                if not stat.S_ISREG(info.st_mode):
                    raise VaultError("special file rejected: " + str(path))
                rel = path.relative_to(source).as_posix()
                rel.encode("utf-8", "strict")
                file_hash = hashlib.sha256()
                file_chunks = []
                file_size = 0
                for raw in iter_chunks(path):
                    file_hash.update(raw)
                    file_size += len(raw)
                    ref, reused = self._put_chunk(raw, profile)
                    file_chunks.append(ref)
                    if reused:
                        chunks_reused += 1
                    else:
                        chunks_added += 1
                        stored_added += self._object_path(ref["sha256"]).stat().st_size
                after_info = path.stat(follow_symlinks=False)
                stable_fields = ("st_dev", "st_ino", "st_size", "st_mtime_ns", "st_ctime_ns")
                if any(getattr(info, field) != getattr(after_info, field) for field in stable_fields):
                    raise VaultError("source file changed during pack: " + str(path))
                if file_size != info.st_size:
                    raise VaultError("source file size changed during pack: " + str(path))
                logical_bytes += file_size
                entries.append({
                    "path": rel,
                    "kind": "file",
                    "mode": stat.S_IMODE(info.st_mode) & 0o777,
                    "size": file_size,
                    "sha256": file_hash.hexdigest(),
                    "chunks": file_chunks,
                })

        entries.sort(key=lambda item: item["path"])
        directories.sort()
        manifest = {
            "schema_version": 1,
            "hash_algorithm": "sha256",
            "chunker": {"algorithm": "jrw-gear-cdc-v1", "min_bytes": 262144,
                        "average_bytes": 1048576, "max_bytes": 4194304},
            "directories": directories,
            "entries": entries,
        }
        manifest_bytes = canonical_json(manifest)
        root_id = sha256(manifest_bytes)
        manifest_path = self._manifest_path(root_id)
        manifest_path.parent.mkdir(parents=True, exist_ok=True)
        if manifest_path.exists():
            if manifest_path.read_bytes() != manifest_bytes:
                raise VaultError("manifest hash collision or corruption")
        else:
            _atomic_write(manifest_path, manifest_bytes)
        return {
            "root_id": root_id,
            "manifest": str(manifest_path),
            "files": len(entries),
            "directories": len(directories),
            "chunks_added": chunks_added,
            "chunks_reused": chunks_reused,
            "logical_bytes": logical_bytes,
            "new_object_bytes": stored_added,
            "compression_profile": profile,
        }

    def verify(self, root_id: str) -> dict:
        manifest = self._load_manifest(root_id)
        checked_objects = 0
        checked_bytes = 0
        for entry in manifest.get("entries", []):
            if not isinstance(entry, dict):
                raise VaultError("manifest file entry must be an object")
            self._safe_relative_path(entry.get("path"))
            digest = hashlib.sha256()
            total = 0
            for chunk in entry.get("chunks", []):
                if not isinstance(chunk, dict):
                    raise VaultError("manifest chunk reference must be an object")
                raw = self._read_chunk(chunk.get("sha256", ""))
                if len(raw) != chunk.get("raw_size"):
                    raise VaultError("chunk size differs from manifest")
                digest.update(raw)
                total += len(raw)
                checked_objects += 1
                checked_bytes += len(raw)
            if total != entry.get("size") or digest.hexdigest() != entry.get("sha256"):
                raise VaultError("file integrity mismatch: " + entry["path"])
        return {"root_id": root_id, "status": "VERIFIED",
                "files": len(manifest.get("entries", [])),
                "chunk_references_checked": checked_objects, "logical_bytes_verified": checked_bytes}

    def restore(self, root_id: str, destination: Path) -> dict:
        manifest = self._load_manifest(root_id)
        destination = Path(destination).expanduser().absolute()
        if destination.exists() or destination.is_symlink():
            raise VaultError("restore destination must not already exist")
        destination.mkdir(parents=True)
        try:
            directories = [self._safe_relative_path(x) for x in manifest.get("directories", [])]
            entries = manifest.get("entries", [])
            if not isinstance(entries, list):
                raise VaultError("manifest entries must be an array")
            paths = [self._safe_relative_path(x.get("path")) for x in entries if isinstance(x, dict)]
            if len(paths) != len(entries):
                raise VaultError("manifest file entry must be an object")
            all_paths = [str(x) for x in directories] + [str(x) for x in paths]
            if len(all_paths) != len(set(all_paths)):
                raise VaultError("duplicate paths in manifest")
            file_paths = {str(x) for x in paths}
            for path in paths:
                for parent in path.parents:
                    if str(parent) != "." and str(parent) in file_paths:
                        raise VaultError("file/directory path collision in manifest")
            for rel in directories:
                (destination / Path(*rel.parts)).mkdir(parents=True, exist_ok=True)
            for entry, rel in zip(entries, paths):
                target = destination / Path(*rel.parts)
                target.parent.mkdir(parents=True, exist_ok=True)
                for parent in [target.parent, *target.parent.parents]:
                    if parent == destination.parent:
                        break
                    if parent.is_symlink():
                        raise VaultError("symlink in restore path rejected")
                temp = target.with_name(target.name + ".jrw-part")
                file_hash = hashlib.sha256()
                total = 0
                try:
                    with temp.open("xb") as stream:
                        for chunk in entry.get("chunks", []):
                            if not isinstance(chunk, dict):
                                raise VaultError("manifest chunk reference must be an object")
                            raw = self._read_chunk(chunk.get("sha256", ""))
                            if len(raw) != chunk.get("raw_size"):
                                raise VaultError("chunk size differs from manifest")
                            stream.write(raw)
                            file_hash.update(raw)
                            total += len(raw)
                        stream.flush()
                        os.fsync(stream.fileno())
                    if total != entry.get("size") or file_hash.hexdigest() != entry.get("sha256"):
                        raise VaultError("restored file integrity mismatch: " + entry["path"])
                    os.chmod(temp, int(entry.get("mode", 0o644)) & 0o777)
                    os.replace(temp, target)
                except Exception:
                    temp.unlink(missing_ok=True)
                    raise
            return {"root_id": root_id, "status": "RESTORED",
                    "files": len(entries), "destination": str(destination)}
        except Exception:
            import shutil
            shutil.rmtree(destination, ignore_errors=True)
            raise

    def stats(self) -> dict:
        objects = [p for p in self.objects.glob("*/*.jobj") if p.is_file() and not p.is_symlink()]
        manifests = [p for p in self.manifests.glob("*.json") if p.is_file() and not p.is_symlink()]
        return {
            "object_count": len(objects),
            "manifest_count": len(manifests),
            "stored_bytes": sum(p.stat().st_size for p in objects),
            "manifest_bytes": sum(p.stat().st_size for p in manifests),
            "storage_root": str(self.root),
        }
