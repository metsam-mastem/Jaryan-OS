# JRW — API Contracts

**API base:** `/api/v1`  
**Transport:** HTTP/JSON, same-origin local service  
**Initial bind:** loopback only

## Read endpoints

- `GET /health` — service version and health.
- `GET /projects` — acquisition projects and aggregate progress.
- `GET /projects/{project_id}` — project detail and resource summary.
- `GET /resources?query=&type=&license_state=&acquisition_state=` — searchable resource records.
- `GET /jobs?project_id=&state=` — queue and job status.
- `GET /jobs/{job_id}` — telemetry and event cursor.
- `GET /workers` — desired and observed worker state.
- `GET /events?after={cursor}` — append-only event page; SSE may be added later.
- `GET /schemas/{schema_id}` — published schema version.

## Mutating endpoints

- `POST /projects/import` — validate and stage an input manifest; does not download.
- `POST /projects/{project_id}/plan` — resolve identities, duplicates, budgets and policy blockers.
- `POST /projects/{project_id}/approve` — record explicit approval for a named scope and policy version.
- `POST /projects/{project_id}/queue` — queue approved jobs.
- `POST /jobs/{job_id}/pause`, `resume`, `cancel`, `retry` — idempotent job controls.
- `PUT /workers/{worker_id}/desired-state` — set `RUNNING` or `STOPPED`; response reports observed state separately.
- `POST /projects/{project_id}/export` — export manifest/report, never raw archive bytes.

## Common contract rules

- UTF-8 JSON, bounded request body, strict schema validation and stable IDs.
- Every mutation requires same-origin validation, an idempotency key and an audit event.
- Errors use `{"error":{"code":"...","message":"...","correlation_id":"..."}}`.
- No endpoint accepts arbitrary shell commands, executable paths, argv, environment variables or filesystem paths from a caller.
- Worker control and acquisition operations are unavailable when policy evaluation is BLOCKED.
- API responses distinguish `NOT_IMPLEMENTED`, `NOT_RUN`, `BLOCKED`, `FAILED` and successful states.
- API schema versioning is independent of product release version.
