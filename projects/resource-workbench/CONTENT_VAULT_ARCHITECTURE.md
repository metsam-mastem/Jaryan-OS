# JARYAN Content Vault — Architecture

**Component ID:** JRW-CVAULT  
**Version:** 0.1.0 reference implementation  
**Role:** Content-addressed, deduplicating, verifiable and reproducible storage for acquired source trees and resource collections.

## 1. Design intent

A resource is not stored as an opaque ZIP alone. It is represented as:
1. immutable byte chunks,
2. a deterministic file/directory manifest,
3. a root identifier derived from the manifest,
4. optional semantic indexes and QR pointers,
5. a restore procedure that verifies every chunk and file.

The source bytes remain authoritative. ASTs, embeddings, thumbnails, previews, summaries and QR codes are derived indexes and must never replace the original source.

## 2. Relationship to established systems

| System | Reused concept | JRW adaptation |
|---|---|---|
| Git packfiles | Object compression and delta reuse | Keep Git for metadata/history; do not make Git the binary object store |
| IPFS / IPLD / UnixFS | Content IDs and Merkle DAGs | Stable root ID over a deterministic manifest and chunk references |
| Borg / Restic | Content-defined chunking, deduplication, verification | Global SHA-256 object namespace across all acquired projects |
| Nix | Immutable content-addressed inputs and build recipes | Separate source identity from reproducible build recipe and output |
| Zstandard | Fast compression and seekable frames | Per-chunk codec selection; optional Zstd backend |
| Tree-sitter | Syntax trees for many languages | Optional source-structure index, linked to immutable source root |

This is a composed architecture, not a claim that the underlying algorithms are new.

## 3. Storage topology

\`\`\`text
GitHub: Jaryan-OS
  ├── resource catalog / source references
  ├── acquisition project manifests
  ├── compact vault root records (CID-like IDs)
  ├── schema + policy + provenance + restore recipes
  └── CI tests and signed release metadata
          |
          v
Persistent JRW Worker (Windows / Linux / Android Termux)
  ├── acquisition adapters (SOURCE / RAKE)
  ├── content-defined chunker
  ├── compression selector
  ├── hash + integrity verifier
  ├── safe restore engine
  └── optional source indexer
          |
          v
Content Vault (local disk / attached disk / object storage)
  ├── objects/sha256/ab/<digest>.jobj
  ├── manifests/<root-id>.json
  ├── indexes/source-structure/
  └── catalog/export/
\`\`\`

GitHub is the control plane and versioned index. It is not the bulk data plane. GitHub documents a 100 MiB hard block for regular Git files and recommends keeping repositories small; Git LFS has plan-specific limits. See the official GitHub large-file and LFS documentation.

## 4. Deterministic identity

- Chunk ID: \`SHA256(uncompressed_chunk_bytes)\`.
- Object path: \`objects/sha256/{first-two-hex}/{digest}.jobj\`.
- Manifest bytes: canonical UTF-8 JSON with sorted keys and compact separators.
- Root ID: \`SHA256(canonical_manifest_bytes)\`.
- Compression codec and raw size are recorded in each object header.
- Timestamps and machine-specific absolute paths are excluded from the canonical manifest.

Changing any file byte, relative path, executable bit, directory entry or chunker schema changes the root ID. Identical source trees with the same policy produce the same root ID.

## 5. Content-defined chunking

Reference implementation: deterministic Gear rolling hash.

- minimum chunk: 256 KiB
- target average: 1 MiB
- maximum chunk: 4 MiB
- maximum accepted object on read: 64 MiB
- boundaries are content-derived, so inserting bytes near the beginning does not shift every later chunk as fixed-size chunking would.

These are initial tunable defaults, not universal optima. Benchmark against actual JARYAN source, binary, media and design corpora before changing them.

## 6. Compression profiles

| Profile | Candidate codecs | Intended use |
|---|---|---|
| fast | zlib level 3; optional Zstd level 1 | CPU-limited devices |
| balanced | zlib level 6, BZip2 level 5; optional Zstd level 3 | default general-purpose intake |
| maximum | zlib 9, BZip2 9, LZMA 3; optional Zstd 12 | archival jobs where CPU cost is acceptable |

The selector keeps the smallest candidate only when it clears the minimum savings threshold; otherwise it stores raw bytes. This prevents already-compressed media and archives from being needlessly recompressed. The first implementation benchmarks candidates per chunk; production tuning must use a representative corpus and may cache codec decisions by file signature.

## 7. Deduplication and recovery

- Deduplication occurs across files, projects and snapshots because chunk objects are globally addressed by SHA-256.
- Repeated chunks are referenced, not copied.
- A manifest records exact chunk order, file size, file hash, relative path and safe permission bits.
- Restore refuses an existing destination, rejects traversal and symlinks, verifies every chunk and verifies each reconstructed file hash.
- A root ID can be used to verify or restore a complete snapshot.
- Garbage collection is intentionally not part of v0.1. It must be mark-and-sweep from retained root manifests, support dry-run, grace periods and protected roots before deletion is enabled.

## 8. Source code as a tree of leaves

The source archive remains byte-exact. A separate derived index may represent:

\`\`\`text
Repository Root ID
  ├── Directory Node
  │    ├── File Node (path, blob hash, language)
  │    │    ├── Module / namespace
  │    │    ├── Class / type
  │    │    ├── Function / method
  │    │    └── Import / dependency edge
  │    └── Resource Node (image, font, model, template, media)
  └── Dependency / capability / license edges
\`\`\`

Tree-sitter is the preferred initial multi-language parser. Index records point back to source file hashes and byte ranges. They do not replace the source. Semantic summaries and embeddings are optional, rebuildable caches.

## 9. QR and compact references

A QR code is a transport encoding for a short root reference, not a compression algorithm and not a place to store the data. A QR may encode \`jrw://vault/{root_id}\` or a signed HTTPS resolver URL. The resolver fetches the manifest and then the required objects from an authorized store.

For large manifests, QR contains only the root ID or a short resolver URL. Never embed credentials or private storage URLs in QR codes.

## 10. Rust / Python execution boundary

- Python owns orchestration, catalog ingestion, policies, adapters, metadata and user-facing CLI/API.
- The current Python module is the executable reference implementation.
- Rust is the planned high-throughput core for chunking, hashing, compression, verification and parallel I/O after profiling proves Python is the bottleneck.
- The Rust implementation must consume the same versioned object and manifest format and pass cross-language golden vectors.
- No separate Rust codec is allowed to silently change IDs or manifests.

## 11. Security and trust

- SHA-256 detects corruption relative to a trusted manifest; it does not prove who published that manifest.
- Manifest authenticity requires a detached Ed25519 signature or a trusted Git commit/release signature.
- Encryption at rest is a separate optional layer; compression must happen before encryption.
- Do not execute downloaded source, install packages or run build scripts during packing.
- Reject symlinks, special files, traversal paths, oversized chunks and invalid codec headers.
- Restore writes only into a new destination.
- Future remote fetchers must defend against SSRF, DNS rebinding, redirects to private IPs, archive bombs and quota exhaustion.
- Garbage collection must never run without a verified retained-root set and a dry-run report.

## 12. Current implementation boundary

Implemented:
- deterministic Gear CDC chunking,
- SHA-256 content addressing,
- global chunk deduplication,
- raw/zlib/BZip2/LZMA and optional Zstandard candidate selection,
- atomic object and manifest writes,
- deterministic root manifests,
- integrity verification,
- safe new-directory restore,
- storage statistics and CLI,
- unit tests.

Not implemented:
- Rust reference crate for Gear CDC, SHA-256 and Python-compatible raw/Zstandard object envelopes (not yet integrated into the Python CLI),
- source-code AST index,
- QR generation/resolution,
- encryption/signatures,
- remote object-store adapter,
- GitHub catalog sync,
- retention and garbage collection,
- concurrent worker scheduler and crash recovery.

## 13. Acceptance gates

- Round-trip restores exact bytes and safe file modes.
- Identical trees produce the same root ID.
- Repeated chunks create no duplicate objects.
- Modified files reuse unaffected chunks.
- Corrupt object, manifest, traversal path and symlink fixtures fail closed.
- Cross-language Rust/Python golden vectors match before Rust becomes a production backend.
- Benchmark reports logical bytes, unique raw bytes, stored bytes, dedup ratio, compression ratio, pack/restore throughput and CPU time.
