# JARYAN Resource Workbench

**Short name:** JRW  
**Status:** Architecture and contract foundation — runtime NOT IMPLEMENTED  
**Target:** Local-first web application + persistent local worker + GitHub-backed catalog

JARYAN Resource Workbench is the governed acquisition and source-library interface for JARYAN. It turns curated resource lists into trackable acquisition projects, coordinates existing acquisition engines, and presents repository, template, design, asset and tool resources through one mobile-friendly workbench.

## Primary outcomes

- Import a resource list (JSON first; CSV/URLs later) and create an acquisition project.
- Normalize GitHub repositories, release assets, packages, UI templates, design resources, motion assets, documentation, datasets and model artifacts into typed resource records.
- Preview a project before any transfer; identify duplicates, missing revisions, unresolved licenses, size risks and unsupported sources.
- Queue, pause, resume, cancel and retry approved acquisition jobs.
- Show per-project and per-resource stage, byte progress, throughput, checksum, retry count, error and final location.
- Keep a durable local content-addressed archive and a Git-tracked metadata/provenance ledger.
- Provide a local API and machine-readable exports so JARYAN Workstation and authorized AI tools can inspect and operate the same project state.

## Existing authorities reused

| Concern | Existing authority | JRW responsibility |
|---|---|---|
| Software identity and classification | Software Intelligence Atlas (ESIA) | UI, project selection and acquisition-state projection |
| Visual/UI/design resources | Design Resource Atlas | Resource intake and license-aware acquisition requests |
| Repository source snapshots | `SOURCE/scripts/source_fetcher.py` | Job orchestration and progress projection |
| Generic HTTP artifacts, resume, SHA-256 cache, safe extraction | EKTA RAKE / `SOURCE/scripts/resource_engine.py` | Approval-aware adapter and job lifecycle |
| Resource provenance and source registry | SOURCE | Reference canonical records; do not create a competing source registry |
| Workflow/agent authorization | Plugin Orchestration and existing policy authorities | Submit typed requests; never bypass authorization |
| Local API, web UI and workspace | JARYAN Workstation | Reuse its local-first deployment and control-plane contracts |
| Product packaging | UAPGE | Future packaging adapter |

JRW is an orchestration and user-experience layer. It is not a replacement Git implementation, package manager, agent runtime, source registry, evidence ledger or downloader engine.

## Deployment model

1. **GitHub control repository:** versioned catalog references, batch manifests, project definitions, schemas, policy decisions and compact run reports.
2. **Persistent local worker:** performs transfers on the user's Windows/Linux machine or Android Termux environment, with bounded concurrency and explicit storage quotas.
3. **Local artifact store:** content-addressed blobs, source worktrees/archives and generated previews; kept outside the Git working tree.
4. **Web interface:** responsive Persian-first UI, RTL/LTR-safe, light/dark, served locally by the Workstation-compatible API.
5. **Optional GitHub Actions:** metadata validation, scheduled discovery and CI only; not the durable archive or always-on worker.

## Initial scope

This foundation defines the architecture, data contracts, security boundaries and acceptance criteria. It does not yet include a runnable web UI, worker daemon, GitHub sync adapter or end-to-end acquisition integration. Those remain **NOT IMPLEMENTED / NOT RUN** until separately delivered and tested.

## Start points

- [Architecture](ARCHITECTURE.md)
- [Data model](DATA_MODEL.md)
- [API contracts](API_CONTRACTS.md)
- [Security model](SECURITY_MODEL.md)
- [Implementation plan](IMPLEMENTATION_PLAN.md)
- [Acceptance tests](ACCEPTANCE_TESTS.md)
- [Schemas](schemas/)
