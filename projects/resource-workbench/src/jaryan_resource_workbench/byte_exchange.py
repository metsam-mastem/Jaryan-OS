from __future__ import annotations
import argparse, base64, binascii, hashlib, json, sys
from pathlib import Path
from typing import BinaryIO

BUFFER_BYTES = 1024 * 1024
HEX_BYTES_PER_LINE = 32
BASE64_BYTES_PER_LINE = 57

class ExchangeError(RuntimeError):
    pass

def encode_file(source: Path, destination: Path, representation: str) -> dict:
    source, destination = Path(source), Path(destination)
    if source.is_symlink() or not source.is_file():
        raise ExchangeError("source must be a regular, non-symlink file")
    if destination.exists() or destination.is_symlink():
        raise ExchangeError("destination already exists")
    digest, size = hashlib.sha256(), 0
    try:
        with source.open("rb") as src, destination.open("x", encoding="ascii", newline="\n") as dst:
            width = BASE64_BYTES_PER_LINE if representation == "base64" else HEX_BYTES_PER_LINE
            if representation not in {"base64", "hex"}:
                raise ExchangeError("unsupported representation")
            while block := src.read(width):
                digest.update(block); size += len(block)
                token = base64.b64encode(block).decode("ascii") if representation == "base64" else block.hex()
                dst.write(token + "\n")
        metadata = {"format":"jfc-byte-exchange","version":1,"representation":representation,
                    "source_name":source.name,"byte_length":size,"hash_algorithm":"sha256",
                    "sha256":digest.hexdigest(),"line_bytes":width}
        sidecar = destination.with_name(destination.name + ".jfc.json")
        if sidecar.exists():
            raise ExchangeError("metadata sidecar already exists")
        sidecar.write_text(json.dumps(metadata,sort_keys=True,indent=2)+"\n",encoding="utf-8")
        return metadata
    except Exception:
        destination.unlink(missing_ok=True)
        raise

def decode_file(source: Path, destination: Path, representation: str, expected_sha256: str | None = None) -> dict:
    source, destination = Path(source), Path(destination)
    if source.is_symlink() or not source.is_file():
        raise ExchangeError("encoded source must be a regular, non-symlink file")
    if destination.exists() or destination.is_symlink():
        raise ExchangeError("destination already exists")
    digest, size = hashlib.sha256(), 0
    try:
        with source.open("r",encoding="ascii") as src, destination.open("xb") as dst:
            if representation not in {"base64", "hex"}:
                raise ExchangeError("unsupported representation")
            max_line_chars = 76 if representation == "base64" else 64
            for number in range(1, 2**63):
                line = src.readline(max_line_chars + 2)
                if not line:
                    break
                if len(line) > max_line_chars + 1 or (len(line) == max_line_chars + 1 and not line.endswith("\\n")):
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
        actual=digest.hexdigest()
        if expected_sha256 and actual != expected_sha256.lower():
            raise ExchangeError("reconstructed SHA-256 does not match expected digest")
        return {"status":"VERIFIED" if expected_sha256 else "DECODED_UNVERIFIED","byte_length":size,"sha256":actual}
    except Exception:
        destination.unlink(missing_ok=True)
        raise

def main() -> None:
    parser=argparse.ArgumentParser(prog="jfc-byte",description="Streaming binary/text representation exchange")
    sub=parser.add_subparsers(dest="command",required=True)
    enc=sub.add_parser("encode"); enc.add_argument("source",type=Path); enc.add_argument("destination",type=Path); enc.add_argument("--format",choices=("base64","hex"),required=True)
    dec=sub.add_parser("decode"); dec.add_argument("source",type=Path); dec.add_argument("destination",type=Path); dec.add_argument("--format",choices=("base64","hex"),required=True); dec.add_argument("--sha256")
    args=parser.parse_args()
    try:
        result=encode_file(args.source,args.destination,args.format) if args.command=="encode" else decode_file(args.source,args.destination,args.format,args.sha256)
        print(json.dumps(result,indent=2))
    except (ExchangeError,OSError,ValueError) as exc:
        print(json.dumps({"status":"FAIL","error":str(exc)}),file=sys.stderr); raise SystemExit(2) from exc

if __name__=="__main__": main()
