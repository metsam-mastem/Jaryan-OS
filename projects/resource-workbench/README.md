# JARYAN Resource Workbench

**Short name:** JRW  
**Version:** 0.1.0  
**Status:** S1 local intake + S2 content-vault reference implementation  
**Target:** Local-first web application + persistent local worker + GitHub-backed catalog

JARYAN Resource Workbench is the governed acquisition and source-library interface for JARYAN. It turns curated resource lists into trackable acquisition projects, coordinates existing acquisition engines, and presents repository, template, design, asset and tool resources through one mobile-friendly workbench.

## Current implementation

- Local Python standard-library HTTP service and responsive Persian-first web UI.
- Loopback-only binding; non-loopback binds are rejected.
- JSON batch import with bounded request size, resource-count cap, HTTPS URL validation, typed resource validation and duplicate-ID rejection.
- SQLite persistence for projects, resource records and import events.
- Content Vault reference engine: deterministic content-defined chunking, SHA-256 addressing, cross-project chunk deduplication, per-chunk codec selection, deterministic manifests, integrity verification and safe restore.
- CLI commands for packing, verifying, restoring and inspecting vault statistics.
- Unit/API tests and a path-scoped GitHub Actions validation workflow.

The intake service does not yet execute acquisition jobs. The vault packs a directory already present on local storage; adapters that connect SOURCE/RAKE acquisition to the vault remain a later integration stage.

## Existing authorities reused

| Concern | Existing authority | JRW responsibility |
|---|---|---|
| Software identity and classification | Software Intelligence Atlas (ESIA) | UI, project selection and acquisition-state projection |
| Visual/UI/design resources | Design Resource Atlas | Resource intake and license-aware acquisition requests |
| Repository source snapshots | `SOURCE/scripts/source_fetcher.py` | Future job orchestration and progress projection |
| Generic HTTP artifacts, resume, SHA-256 cache, safe extraction | EKTA RAKE / `SOURCE/scripts/resource_engine.py` | Future approval-aware adapter and job lifecycle |
| Resource provenance and source registry | SOURCE | Reference canonical records; do not create a competing source registry |
| Workflow/agent authorization | Plugin Orchestration and existing policy authorities | Submit typed requests; never bypass authorization |
| Local API, web UI and workspace | JARYAN Workstation | Reuse its local-first deployment and control-plane contracts |
| Product packaging | UAPGE | Future packaging adapter |

## Run locally

From the repository root:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench \
  --data-dir "$HOME/.jaryan-resource-workbench" --host 127.0.0.1 --port 8766
```

Open `http://127.0.0.1:8766/ui`.

Pack a source directory into the local Content Vault:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" pack ./some-source-repository --profile balanced
```

Verify and restore using the returned root ID:

```bash
PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" verify ROOT_ID

PYTHONPATH=projects/resource-workbench/src python -m jaryan_resource_workbench.vault_cli \
  --vault "$HOME/.jaryan-vault" restore ROOT_ID ./restored-copy
```

Install optional Zstandard support with `pip install '.[zstd]'` from this project directory.

Run tests:

```bash
PYTHONPATH=projects/resource-workbench/src python -m unittest discover \
  -s projects/resource-workbench/tests -v
```

## API

- `GET /api/v1/health`
- `GET /api/v1/projects`
- `GET /api/v1/resources?project_id={id}`
- `POST /api/v1/projects/import`

See [API contracts](API_CONTRACTS.md).

## Content Vault

See [Content Vault architecture](CONTENT_VAULT_ARCHITECTURE.md) and [Rust accelerator contract](RUST_ACCELERATOR_SPEC.md).

The vault stores Git-tracked metadata separately from bulk objects. GitHub stores source references, project manifests, root IDs, provenance and restore recipes. Local or external object storage stores the actual chunk bytes. SHA-256 identifies uncompressed chunks; deterministic manifests produce stable root IDs. Compression is selected per chunk and raw data is retained when compression does not save enough space.

## Deployment and storage model

1. **GitHub control repository:** versioned catalog references, batch manifests, project definitions, schemas, policy decisions and compact run reports.
2. **Persistent local worker:** future transfer executor on Windows/Linux or Android Termux, with bounded concurrency and explicit storage quotas.
3. **Content Vault:** content-addressed objects, deterministic manifests and derived indexes outside the Git working tree.
4. **Web interface:** responsive Persian-first UI, RTL/LTR-safe, light/dark, served locally.
5. **Optional GitHub Actions:** metadata validation and CI only; not the durable archive or always-on worker.

## Security and limitations

Discovery and import are data-only. No arbitrary command execution, package installation, build, test, extraction or source execution is exposed. License approval for local acquisition and redistribution remain separate.

SHA-256 detects corruption relative to a trusted manifest; it does not authenticate the publisher. Manifest signatures, encryption, remote object storage, garbage collection, Tree-sitter indexing, QR resolution and the Rust accelerator are not implemented yet.
