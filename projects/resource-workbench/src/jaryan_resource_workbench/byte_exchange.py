from __future__ import annotations

import argparse
import base64
import binascii
import hashlib
import json
import os
import stat
import sys
import tempfile
from pathlib import Path

HEX_BYTES_PER_LINE = 32
BASE64_BYTES_PER_LINE = 57


class ExchangeError(RuntimeError):
    pass


def _canonical_file_path(path: Path) -> Path:
    path = Path(path).absolute()
    parent = path.parent.resolve(strict=True)
    if parent != path.parent:
        raise ExchangeError("symlinked parent directory rejected")
    return parent / path.name


def _open_regular_source(path: Path, text: bool = False):
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    info = os.fstat(fd)
    if not stat.S_ISREG(info.st_mode):
        os.close(fd)
        raise ExchangeError("source must be a regular file")
    return os.fdopen(fd, "r", encoding="ascii") if text else os.fdopen(fd, "rb")


def _create_exclusive_destination(path: Path, text: bool = False):
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0)
    try:
        fd = os.open(path, flags, 0o600)
    except FileExistsError as exc:
        raise ExchangeError("destination already exists") from exc
    info = os.fstat(fd)
    stream = os.fdopen(fd, "w", encoding="ascii", newline="\n") if text else os.fdopen(fd, "wb")
    return stream, (info.st_dev, info.st_ino)


def _remove_if_same_file(path: Path, identity: tuple[int, int] | None) -> None:
    if identity is None:
        return
    try:
        info = path.lstat()
        if (info.st_dev, info.st_ino) == identity:
            path.unlink()
    except FileNotFoundError:
        pass


def _write_sidecar_exclusive(path: Path, metadata: dict) -> None:
    fd, temporary_name = tempfile.mkstemp(prefix=".jfc-", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            json.dump(metadata, stream, sort_keys=True, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        # Hard-link publication is atomic and refuses to replace an existing sidecar.
        os.link(temporary, path, follow_symlinks=False)
    except FileExistsError as exc:
        raise ExchangeError("metadata sidecar already exists") from exc
    finally:
        temporary.unlink(missing_ok=True)


def encode_file(source: Path, destination: Path, representation: str) -> dict:
    if representation not in {"base64", "hex"}:
        raise ExchangeError("unsupported representation")
    source = _canonical_file_path(Path(source))
    destination = _canonical_file_path(Path(destination))
    if source == destination:
        raise ExchangeError("source and destination must differ")
    digest, size, destination_identity = hashlib.sha256(), 0, None
    try:
        with _open_regular_source(source) as src:
            dst, destination_identity = _create_exclusive_destination(destination, text=True)
            with dst:
                width = BASE64_BYTES_PER_LINE if representation == "base64" else HEX_BYTES_PER_LINE
                while block := src.read(width):
                    digest.update(block)
                    size += len(block)
                    token = base64.b64encode(block).decode("ascii") if representation == "base64" else block.hex()
                    dst.write(token + "\n")
                dst.flush()
                os.fsync(dst.fileno())
        metadata = {
            "format": "jfc-byte-exchange",
            "version": 1,
            "representation": representation,
            "source_name": source.name,
            "byte_length": size,
            "hash_algorithm": "sha256",
            "sha256": digest.hexdigest(),
            "line_bytes": width,
        }
        sidecar = destination.with_name(destination.name + ".jfc.json")
        _write_sidecar_exclusive(sidecar, metadata)
        return metadata
    except Exception:
        _remove_if_same_file(destination, destination_identity)
        raise


def decode_file(source: Path, destination: Path, representation: str,
                expected_sha256: str | None = None) -> dict:
    if representation not in {"base64", "hex"}:
        raise ExchangeError("unsupported representation")
    if expected_sha256 is not None:
        if len(expected_sha256) != 64 or any(c not in "0123456789abcdefABCDEF" for c in expected_sha256):
            raise ExchangeError("expected SHA-256 must contain exactly 64 hexadecimal characters")
    source = _canonical_file_path(Path(source))
    destination = _canonical_file_path(Path(destination))
    if source == destination:
        raise ExchangeError("source and destination must differ")
    digest, size, destination_identity = hashlib.sha256(), 0, None
    try:
        with _open_regular_source(source, text=True) as src:
            dst, destination_identity = _create_exclusive_destination(destination)
            with dst:
                max_line_chars = 76 if representation == "base64" else 64
                for number in range(1, 2**63):
                    line = src.readline(max_line_chars + 2)
                    if not line:
                        break
                    if len(line) > max_line_chars + 1 or (
                        len(line) == max_line_chars + 1 and not line.endswith("\n")
                    ):
                        raise ExchangeError(f"encoded line exceeds {max_line_chars} characters at line {number}")
                    token = line.strip()
                    if len(token) > max_line_chars:
                        raise ExchangeError(f"encoded line exceeds {max_line_chars} characters at line {number}")
                    if not token:
                        continue
                    try:
                        if representation == "base64":
                            raw = base64.b64decode(token, validate=True)
                        else:
                            if len(token) % 2:
                                raise ValueError("odd-length hex")
                            raw = bytes.fromhex(token)
                    except (ValueError, binascii.Error) as exc:
                        raise ExchangeError(f"invalid {representation} data at line {number}") from exc
                    digest.update(raw)
                    size += len(raw)
                    dst.write(raw)
                dst.flush()
                os.fsync(dst.fileno())
        actual = digest.hexdigest()
        if expected_sha256 is not None and actual != expected_sha256.lower():
            raise ExchangeError("reconstructed SHA-256 does not match expected digest")
        return {
            "status": "VERIFIED" if expected_sha256 is not None else "DECODED_UNVERIFIED",
            "byte_length": size,
            "sha256": actual,
        }
    except Exception:
        _remove_if_same_file(destination, destination_identity)
        raise


def main() -> None:
    parser = argparse.ArgumentParser(prog="jfc-byte", description="Streaming binary/text representation exchange")
    sub = parser.add_subparsers(dest="command", required=True)
    enc = sub.add_parser("encode")
    enc.add_argument("source", type=Path)
    enc.add_argument("destination", type=Path)
    enc.add_argument("--format", choices=("base64", "hex"), required=True)
    dec = sub.add_parser("decode")
    dec.add_argument("source", type=Path)
    dec.add_argument("destination", type=Path)
    dec.add_argument("--format", choices=("base64", "hex"), required=True)
    dec.add_argument("--sha256")
    args = parser.parse_args()
    try:
        result = encode_file(args.source, args.destination, args.format) if args.command == "encode" else decode_file(
            args.source, args.destination, args.format, args.sha256
        )
        print(json.dumps(result, indent=2))
    except (ExchangeError, OSError, ValueError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
