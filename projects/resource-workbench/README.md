# JARYAN Resource Workbench

**Short name:** JRW  
**Version:** 0.1.0  
**Status:** Content Vault CLI reference implementation; web/API/worker integration NOT IMPLEMENTED  
**Target:** Local-first resource acquisition and source-library workbench

JARYAN Resource Workbench is the governed acquisition and source-library subsystem for JARYAN. It is designed to turn curated resource lists into trackable acquisition projects and to coordinate source, template, design, asset and tool resources.

## Implemented in this change

- Content-defined chunking using a deterministic Gear rolling hash.
- SHA-256 content addressing over uncompressed bytes.
- Global chunk deduplication across files and snapshots within one vault.
- Per-chunk compression selection with raw fallback (zlib, BZip2, LZMA; optional Zstandard).
- Deterministic canonical manifests and stable root identifiers.
- Atomic object writes, read-after-write verification and bounded decompression.
- Integrity verification and safe restore into a new destination.
- CLI commands for pack, verify, restore and statistics.
- Unit tests and a dedicated GitHub Actions validation workflow.

The earlier Resource Workbench web UI, intake API, persistent worker supervisor and acquisition-job integration are architecture targets; they are not part of this executable slice. This vault currently packs directories already present on local storage. SOURCE/RAKE download adapters are not yet connected.

## Run locally

From the repository root:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" pack ./some-source-repository --profile balanced
```

Copy the returned `root_id`, then verify and restore:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" verify ROOT_ID

PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" restore ROOT_ID ./restored-copy
```

Show storage statistics:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" stats
```

Optional Zstandard support:

```bash
python -m pip install zstandard
```

Run tests:

```bash
PYTHONPATH=projects/resource-workbench/src python -m unittest discover \
  -s projects/resource-workbench/tests -v
```

## Storage architecture

See [Content Vault architecture](CONTENT_VAULT_ARCHITECTURE.md), [Rust accelerator contract](RUST_ACCELERATOR_SPEC.md) and [benchmark protocol](benchmarks/README.md).

GitHub stores source references, project manifests, root IDs, provenance, schemas and restore recipes. Local or external object storage stores the actual chunk bytes. SHA-256 identifies uncompressed chunks; deterministic manifests produce stable root IDs. Compression is selected per chunk and raw data is retained when compression does not save enough space.

## Planned integration

1. Web UI and REST API for resource intake and project status.
2. Queue engine and persistent worker supervisor.
3. SOURCE GitHub snapshot and EKTA RAKE HTTP acquisition adapters.
4. Vault ingestion immediately after verified acquisition.
5. GitHub metadata sync using feature branches and draft PRs.
6. Tree-sitter source-structure index, QR root references and signed manifests.
7. Rust accelerator implementing the exact same object and manifest format.
8. Remote object-store adapters, retention and mark-and-sweep garbage collection.

## Security and limitations

Discovery and import remain data-only. Downloaded code is never executed by the vault. SHA-256 detects corruption relative to a trusted manifest; it does not authenticate the publisher. Manifest signatures, encryption, remote object storage, garbage collection, Tree-sitter indexing and QR resolution are not implemented yet. The Rust reference crate exists and passes CI, but it is not yet integrated into the Python CLI or worker.

GitHub is the control plane, not the bulk data plane. GitHub documents a 100 MiB hard block for regular Git files and recommends keeping repositories small; Git LFS has plan-specific limits. Large immutable objects belong in a dedicated local or object-storage backend.


## Fractal-Code byte exchange

The Fractal-Code extension is integrated into this Resource Workbench; it reuses the Content Vault rather than creating a second object store.

Streaming Base64 and HEX export/import are available:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.byte_exchange encode ./archive.zip ./archive.zip.b64.txt --format base64

PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.byte_exchange decode ./archive.zip.b64.txt ./restored.zip --format base64 --sha256 EXPECTED_SHA256
```

For HEX, replace `base64` with `hex`. The encoder writes a sidecar metadata file ending in `.jfc.json`. The decoder verifies the supplied SHA-256 before accepting the reconstructed output. Both modes stream data and do not load a multi-gigabyte file into memory.

See [Fractal-Code architecture](FRACTAL_CODE_ARCHITECTURE.md). Excel/CSV are reserved for chunk catalogs and inspection reports, not bulk storage of 100 GB of byte values. A single root QR is a compact recovery locator, not a container for the archive bytes. Optical transport and cross-shard error recovery remain planned work.

## JOPL packet framing and CSV inspection

The JOPL v1 binary packet reference implementation validates packet magic, version, flags, shard indexes, bounded payload length, exact packet framing and a domain-separated SHA-256 payload digest. It does not yet implement optical encoding, encryption, signatures or cross-shard FEC.

Export a CSV inspection catalog for an existing vault root:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" catalog ROOT_ID ./root-catalog.csv
```

The catalog lists file and chunk references; it does not contain the underlying object bytes. CSV output is created atomically and an existing destination is never replaced.

See [JOPL packet specification](JOPL_PACKET_SPEC.md).

JOPL manifest identity is a domain-separated SHA-256 over canonical UTF-8 JSON. Its v1 validator enforces complete unique shard indexes and explicitly records FEC as `none`; it does not imply that missing shards can currently be reconstructed.
