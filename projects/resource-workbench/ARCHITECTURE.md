# JRW — System Architecture

## 1. System boundary

JRW is a local-first resource acquisition control plane. It receives resource definitions from existing JARYAN atlases, user-supplied lists and approved external catalogs. It converts them into acquisition projects and delegates byte transfer to existing engines.

It must not duplicate:
- ESIA software catalog or taxonomy.
- Design Resource Atlas and its resource/license decisions.
- SOURCE canonical source identity, provenance or license review.
- RAKE HTTP transfer, resume, SHA-256, cache and safe extraction.
- SOURCE GitHub repository snapshot implementation.
- Plugin Orchestration, process policy, agent runtime or Workstation workspace authority.

## 2. Logical components

1. **Intake Gateway** — accepts JSON manifests and later CSV/URL batches; validates size, encoding, URL scheme and schema.
2. **Resource Resolver** — resolves canonical identity, repository URL, default branch, immutable commit/tag, upstream metadata and existing catalog references.
3. **Project Planner** — groups records, computes duplicates, unresolved review items, estimated bytes and dependency ordering.
4. **Policy Gate** — checks source trust, license evidence, local-acquisition approval, redistribution policy, domain allowlists and budgets.
5. **Job Coordinator** — persists desired state, queue order, retries, cancellation and idempotency.
6. **Worker Supervisor** — starts/stops workers, drains safely, recovers stale leases and enforces concurrency/resource quotas.
7. **Acquisition Adapters** — adapter to SOURCE GitHub snapshot fetcher; adapter to EKTA RAKE for HTTP(S) resources; future package-manager, Git LFS, DVC and object-store adapters.
8. **Artifact Store** — local content-addressed blob store plus optional durable remote object storage. Git working tree contains no bulk source archives.
9. **Metadata Ledger** — Git-tracked JSON manifests and compact reports; local SQLite operational state is rebuildable and not the canonical identity authority.
10. **Progress Event Stream** — append-only, correlated job events; API polling first, SSE later.
11. **Web Workbench** — project dashboard, resource table, review queue, worker controls, detail inspector and logs.
12. **AI/Tool Interface** — versioned REST/JSON API and export schemas for ChatGPT, MCP adapters and other approved clients.

## 3. Execution topology

`Browser / AI Client → Workstation-compatible Local API → Job Coordinator → Worker Supervisor → SOURCE / RAKE Adapter → Local Artifact Store`

GitHub is the remote versioned metadata/control repository. The persistent worker is the actual transfer executor. A GitHub Actions runner is ephemeral and cannot be treated as an always-on daemon or permanent artifact store.

## 4. Resource lifecycle

`DISCOVERED → NORMALIZED → REVIEW_REQUIRED → APPROVED → PLANNED → QUEUED → RESOLVING → DOWNLOADING → VERIFYING → ARCHIVED`

Terminal or exceptional states: `REJECTED`, `BLOCKED`, `FAILED`, `CANCELLED`, `SKIPPED_DUPLICATE`, `SKIPPED_BUDGET`.

Download completion is not installation, execution, build success, security approval or redistribution permission. Extraction and execution are separate gated actions.

## 5. Worker lifecycle

Worker state uses two independent fields:

- `desired_state`: `RUNNING` or `STOPPED`.
- `observed_state`: `STARTING`, `RUNNING`, `DRAINING`, `STOPPED`, `FAILED`.

Start is idempotent. Stop means stop accepting new jobs, finish or safely checkpoint the active transfer, release leases and exit. A forced kill is a separate operator action and must never be the default. Restart policy is bounded and records every attempt.

## 6. Progress model

Every job reports:
- stage and status;
- bytes received / known total bytes;
- percentage only when total is known;
- current throughput and ETA only when enough samples exist;
- retry count and last error;
- source revision and resolved immutable commit;
- SHA-256 and final artifact reference;
- worker ID, adapter ID/version and timestamps.

Do not fabricate percentages for unknown content lengths. Project progress is weighted by known bytes where available; otherwise report completed/total resources and indeterminate transfer count.

## 7. Storage

- `catalog/`: Git-tracked references and curated metadata; canonical IDs resolve to ESIA/SOURCE/Design Atlas records.
- `projects/`: user-authored acquisition project manifests and approval records.
- `reports/`: compact machine-readable results, hashes, byte counts and provenance.
- Local operational DB: SQLite job/event state, leases, queue and worker status.
- Local object store: SHA-256 blobs and repository archives/worktrees outside the Git checkout.
- Remote object storage: optional adapter; never assume GitHub Actions artifact retention is permanent.

No secrets, tokens, private keys, model weights or large archives are committed to the metadata repository.

## 8. Interface model

The mobile-first UI has four primary work surfaces:
- **Projects:** intake list, project state, aggregate progress and storage budget.
- **Resources:** search/filter, provenance, source type, revision, license state and duplicate resolution.
- **Queue:** priority, job state, pause/resume/cancel/retry and transfer telemetry.
- **Workers:** desired/observed state, host, adapter health, quotas, last heartbeat and controlled start/stop.

Advanced views expose logs, manifests, API endpoints, schema validation and export. Persian is the default locale; English identifiers, URLs and code remain isolated LTR.

## 9. Integration sequence

- Phase 0: contracts and governance (this foundation).
- Phase 1: local explorer and import/plan-only flow.
- Phase 2: persistent SQLite job queue and worker supervisor.
- Phase 3: SOURCE GitHub and RAKE adapters with bounded transfers and checksum evidence.
- Phase 4: GitHub metadata sync, revision monitoring and scheduled discovery.
- Phase 5: AI/MCP client surface and UAPGE packaging.
