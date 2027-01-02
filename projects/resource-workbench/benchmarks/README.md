# Content Vault Benchmark Protocol

Do not publish compression-ratio claims from synthetic text alone.

For each corpus, record:
- corpus ID and source root ID,
- file count and file-type distribution,
- logical bytes,
- unique uncompressed chunk bytes,
- stored object bytes,
- deduplication ratio,
- compression ratio after deduplication,
- pack/verify/restore elapsed time,
- peak RSS and CPU time,
- exact hardware, OS, Python/Rust versions and codec versions.

Required corpus classes:
1. source repositories with repeated vendored/generated files,
2. text/documentation and JSON/YAML,
3. UI templates, SVG, CSS and JavaScript,
4. images and design assets,
5. compressed media and archives,
6. model weights and scientific datasets,
7. multiple versions of the same repositories.

Compare:
- no compression,
- zlib,
- BZip2,
- LZMA,
- optional Zstandard,
- fixed-size chunking baseline,
- content-defined chunking,
- cross-project global deduplication.

A benchmark is valid only if every profile restores byte-for-byte and all object and manifest hashes verify.
