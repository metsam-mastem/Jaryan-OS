# JRW Rust Accelerator — Implementation Contract

**Status:** Rust reference crate implemented; Python runtime integration NOT IMPLEMENTED  
**Crate target:** \`jrw-vault-core\`

## Scope

Rust is an accelerator behind the stable Python orchestration API, not a second independent storage format.

Responsibilities:
- deterministic Gear CDC,
- SHA-256 object identifiers,
- streaming compression and decompression,
- bounded parallel chunk I/O,
- manifest validation,
- object verification and restore streaming.

Python remains responsible for:
- resource catalog and GitHub API integration,
- SOURCE/RAKE adapters,
- project/worker policy,
- SQLite job state,
- Web/API interface,
- optional Tree-sitter indexing and QR export.

## Candidate implementation stack

- Rust stable
- \`sha2\` for SHA-256
- \`zstd\` for Zstandard
- \`serde\` + \`serde_json\` for manifest parsing
- \`clap\` for CLI
- \`walkdir\` for controlled traversal
- \`tempfile\` for atomic staging
- \`rayon\` only after bounded concurrency and I/O profiling
- \`pyo3\` only if a measured FFI boundary is useful

## Non-negotiable compatibility

- Object magic: \`JRWOBJ1\\n\`
- Object header: big-endian magic[8], codec-length[u8], raw-size[u64], codec bytes, compressed payload.
- Hash: SHA-256 of uncompressed chunk bytes.
- Chunker: \`jrw-gear-cdc-v1\`, fixed deterministic gear table and identical min/average/max settings.
- Manifest: canonical JSON, UTF-8, sorted keys, compact separators.
- Root ID: SHA-256 of exact canonical manifest bytes.

Rust and Python must share golden fixtures for:
1. empty file,
2. single chunk,
3. multi-chunk source,
4. repeated chunks,
5. raw fallback,
6. zstd and non-zstd codecs,
7. Unicode paths,
8. corrupt object,
9. invalid manifest path.

## Performance gates

No claim of acceleration before measuring:
- Python reference throughput,
- Rust throughput on the same corpus and hardware,
- peak RSS,
- CPU time,
- stored bytes,
- restore throughput,
- identical root IDs and restored SHA-256 values.

## Safety gates

- No unsafe path traversal.
- No symlink following.
- No decompression beyond declared raw size and hard limits.
- No arbitrary source execution.
- No unbounded task spawning.
- No garbage collection without a root-retention policy and dry-run.
