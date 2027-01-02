# JARYAN Resource Workbench — Fractal-Code Extension

**Component:** JRW / JFC Byte Exchange  
**Architecture version:** 0.1.0  
**Status:** Streaming Base64 and HEX reference implementation; optical transport and cross-shard erasure recovery are planned, not implemented.

## Integration boundary

Fractal-Code extends the existing Resource Workbench. It is not a second repository, second vault, or competing object store.

- Content Vault remains authoritative for immutable chunks, manifests, content IDs, deduplication, verification and restore.
- Byte Exchange provides reversible human-readable representations for a file or stream.
- Optical transport will package existing vault chunk references and payload shards; it must not create a parallel storage namespace.
- Resource Workbench remains the intake, acquisition and lifecycle control plane.

## Single QR and 100 GB

A single standard QR symbol cannot contain a 100 GB archive. A root QR can contain a compact root ID, manifest digest, protocol version and optional resolver locator. The actual bytes must remain available in optical sheets, image sequences, removable storage, local vaults or authorized remote object stores.

For offline recovery, all required payload shards and manifests (plus sufficient repair shards) must be present in the scanned or attached media. A root QR alone is not an offline copy of the archive.

## Implemented byte representations

The byte_exchange module supports streaming Base64 and HEX export/import, SHA-256 calculation, optional expected-digest verification, refusal to overwrite existing output, partial-output cleanup on failure and sidecar JSON metadata. It does not load the complete input into memory.

Base64 adds approximately one-third representation overhead; hexadecimal approximately doubles the payload size, excluding line breaks and metadata.

## Excel and CSV policy

XLSX/CSV are catalog and inspection formats, not authoritative bulk byte containers. A workbook may list file metadata, chunk IDs, shard indexes, offsets, sizes, hashes, QR locations and recovery status. Storing 100 GB as individual spreadsheet cells is inefficient and constrained by spreadsheet row/cell limits.

## Target hierarchy

Resource Workbench
- Intake / Acquisition
- Content Vault (authoritative byte objects)
  - Chunk objects
  - Deterministic manifests
- Fractal-Code extension
  - Byte Exchange (Base64 / HEX)
  - Packet framing
  - Optical encoder / decoder
  - Cross-shard FEC
  - Root QR descriptor
  - Offline recovery workflow

## Next protocol work

Specify a versioned packet header with magic, protocol version, root ID, volume ID, shard ID, source/repair flag, payload length, codec identifier and payload digest. Define canonical manifest serialization and domain-separated hashes. Enforce hard bounds for all lengths before allocation.

Cross-shard erasure coding (for example RaptorQ or a reviewed Reed-Solomon implementation) is distinct from the Reed-Solomon error correction already inside QR symbols.

## Security requirements

Treat decoded symbols and manifests as untrusted input. Enforce packet, manifest, file-count, total-size, CPU and memory bounds. Verify shard digests before vault admission and verify root manifests and file hashes before restore. Keep encryption keys out of QR payloads and public manifests. Do not execute restored code automatically. Restore through the existing safe Content Vault path.

## Acceptance criteria

- Base64 and HEX round trips reproduce exact source bytes.
- SHA-256 matches the original input.
- Malformed text and incorrect digests fail closed.
- Existing destinations are never overwritten.
- Streaming memory use is bounded independently of source file size.
- QR root references are never described as containing the archive itself.
- Optical recovery claims require measured scan and shard-loss tests.


## Implemented since v0.1 foundation

- Bounded decoder line lengths for Base64 and HEX.
- Exclusive output creation, no-follow source opening, parent-symlink rejection and atomic sidecar publication.
- JOPL v1 fixed-header packet framing with payload integrity validation.
- CSV file/chunk catalog export from the existing Content Vault manifest.

These additions have not been independently certified by a CI run at the current branch head. Cross-shard FEC, optical capture, signatures, encryption and mobile performance measurements remain unimplemented.
