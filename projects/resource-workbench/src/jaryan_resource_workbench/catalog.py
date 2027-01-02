from __future__ import annotations

import csv
import os
import tempfile
from pathlib import Path

from .vault import ContentVault, VaultError


FIELDS = (
    "root_id", "file_path", "file_size", "file_sha256",
    "chunk_index", "chunk_sha256", "chunk_raw_size",
)


def export_catalog(vault: ContentVault, root_id: str, destination: Path) -> dict:
    destination = Path(destination).absolute()
    if destination.parent.resolve(strict=True) != destination.parent:
        raise VaultError("symlinked catalog parent directory rejected")
    manifest = vault._load_manifest(root_id)
    fd, temp_name = tempfile.mkstemp(prefix=".jrw-catalog-", dir=destination.parent)
    temporary = Path(temp_name)
    row_count = 0
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=FIELDS, extrasaction="raise")
            writer.writeheader()
            entries = manifest.get("entries", [])
            if not isinstance(entries, list):
                raise VaultError("manifest entries must be an array")
            for entry in entries:
                if not isinstance(entry, dict):
                    raise VaultError("manifest file entry must be an object")
                chunks = entry.get("chunks", [])
                if not isinstance(chunks, list):
                    raise VaultError("manifest chunks must be an array")
                base = {
                    "root_id": root_id,
                    "file_path": entry.get("path", ""),
                    "file_size": entry.get("size", 0),
                    "file_sha256": entry.get("sha256", ""),
                }
                if not chunks:
                    writer.writerow({**base, "chunk_index": "", "chunk_sha256": "", "chunk_raw_size": ""})
                    row_count += 1
                for index, chunk in enumerate(chunks):
                    if not isinstance(chunk, dict):
                        raise VaultError("manifest chunk reference must be an object")
                    writer.writerow({
                        **base, "chunk_index": index,
                        "chunk_sha256": chunk.get("sha256", ""),
                        "chunk_raw_size": chunk.get("raw_size", 0),
                    })
                    row_count += 1
            stream.flush()
            os.fsync(stream.fileno())
        # Atomic publication without replacing a pre-existing catalog.
        os.link(temporary, destination, follow_symlinks=False)
        return {"status": "EXPORTED", "root_id": root_id, "rows": row_count,
                "destination": str(destination)}
    except FileExistsError as exc:
        raise VaultError("catalog destination already exists") from exc
    finally:
        temporary.unlink(missing_ok=True)
