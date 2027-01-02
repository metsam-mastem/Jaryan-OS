from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .catalog import export_catalog
from .vault import ContentVault, VaultError


def main() -> None:
    parser = argparse.ArgumentParser(prog="jrw-vault", description="JARYAN content-addressed source vault")
    parser.add_argument("--vault", type=Path, default=Path.home() / ".jaryan-vault")
    sub = parser.add_subparsers(dest="command", required=True)
    pack = sub.add_parser("pack", help="pack a directory into content-addressed objects")
    pack.add_argument("source", type=Path)
    pack.add_argument("--profile", choices=["fast", "balanced", "maximum"], default="balanced")
    restore = sub.add_parser("restore", help="restore a manifest into a new directory")
    restore.add_argument("root_id")
    restore.add_argument("destination", type=Path)
    verify = sub.add_parser("verify", help="verify all referenced objects and file hashes")
    verify.add_argument("root_id")
    sub.add_parser("stats", help="show vault storage statistics")
    catalog = sub.add_parser("catalog", help="export a root manifest as a CSV inspection catalog")
    catalog.add_argument("root_id")
    catalog.add_argument("destination", type=Path)
    args = parser.parse_args()
    vault = ContentVault(args.vault)
    try:
        if args.command == "pack":
            result = vault.pack(args.source, args.profile)
        elif args.command == "restore":
            result = vault.restore(args.root_id, args.destination)
        elif args.command == "verify":
            result = vault.verify(args.root_id)
        elif args.command == "catalog":
            result = export_catalog(vault, args.root_id, args.destination)
        else:
            result = vault.stats()
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (VaultError, OSError, ValueError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        raise SystemExit(2) from exc


if __name__ == "__main__":
    main()
