# jrw-vault-core

Rust accelerator core for the JRW Content Vault.

This crate implements the version-1 deterministic Gear chunker, SHA-256 addressing and a Python-compatible object envelope. Python remains the reference orchestrator and can restore Rust-produced raw or Zstandard objects when its optional `zstandard` package is installed.

Run:

```bash
cargo test --manifest-path projects/resource-workbench/rust/Cargo.toml
cargo fmt --manifest-path projects/resource-workbench/rust/Cargo.toml -- --check
```

The crate is not yet wired into the Python CLI. Cross-language golden-vector tests and format compatibility are the gate before enabling it as a production backend.
