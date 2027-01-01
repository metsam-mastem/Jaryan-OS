# Integration Candidate — Execution Checklist

**Status:** PROPOSED / NOT EXECUTED  
**Snapshot:** 2027-01-02  
**Scope:** Read-only integration planning for source PRs #158, #160, #161 and #165 in `metsam-mastem/Nematisport-`.

This checklist is a controlled handoff. It does not create a source-repository branch, modify source PRs, run migrations, or certify compatibility.

## 1. Current source PR state

| PR | State | Draft | Mergeable | Current interpretation |
|---|---|---:|---:|---|
| #158 | open | yes | no | Catalogue decision ledger; blocked by mergeability |
| #160 | open | yes | yes | Import queue contract; dependency input |
| #161 | open | yes | yes | Import queue persistence; coordinate with #158/#160 |
| #165 | open | yes | no | Artwork vault; shared migration/test workflow collision |

All four remain unmerged. Mergeability is a GitHub snapshot, not a correctness verdict. No source PR was changed during this pass.

## 2. Combined migration contract to verify

Assuming the shared baseline still contains two migrations and 15 indexes:

- Migration inventory: 2 baseline + #158 (1) + #161 (1) + #165 (1) = **5**.
- PostgreSQL rollback workflow: five `db:migrate -- down` operations before the absence assertion.
- Index inventory arithmetic: 15 baseline + 1 decision + 2 queue + 3 artwork = **21**.
- Required tables: baseline tables plus `catalog_decisions`, `catalog_import_queue`, `catalog_import_queue_events`, `artwork_assets`, and `artwork_review_events`.

These are derived expectations from the inspected patches, not observed results from a combined database run. Reconfirm baseline counts and migration order against the exact integration base before treating them as acceptance criteria.

## 3. Known patch-level gaps

1. #165's preflight patch checks the two artwork tables but omits the three catalogue tables and their column/type/JSONB checks from #158/#161.
2. #165's schema-test patch adds only the artwork tables to its table inventory; it omits the three catalogue tables.
3. #161 creates two queue indexes, while its schema-test patch does not assert both queue indexes.
4. The PRs independently edit the same PostgreSQL integration workflow rollback sequence. Reconcile once in the combined result; do not stack duplicate edits blindly.
5. The migration and index totals above must be checked against the exact common base and all migration files, not inferred from PR metadata alone.

## 4. Execution order

- [ ] Freeze the integration base SHA and capture all four current head SHAs.
- [ ] Re-read each complete patch and its base; record file-level overlap.
- [ ] Resolve dependency order: contract/schema definitions before persistence and tests; confirm #160's role in #161.
- [ ] Build one combined candidate in an authorized source-repository branch. Do not edit the original PR branches.
- [ ] Reconcile preflight table, column, type, JSONB, constraint and index assertions for all five feature tables.
- [ ] Reconcile migration count and rollback count in PostgreSQL workflow.
- [ ] Run clean-database up migration; assert all expected tables, columns, constraints and indexes.
- [ ] Run down migration; assert feature tables and indexes are absent and baseline remains intact.
- [ ] Run the complete repository test, lint, type-check, security and PostgreSQL integration suites on the combined candidate.
- [ ] Record exact candidate SHA, workflow run IDs, outcomes and artifacts.
- [ ] Only after evidence is green, prepare a human-reviewed merge sequence for the original PRs or replace them with one integrated PR.

## 5. Stop conditions

Stop and report a blocker if:
- any PR head changes during integration;
- the common base differs from the recorded base;
- migration order is ambiguous or non-deterministic;
- a schema assertion is missing or weaker than the migration contract;
- rollback leaves feature objects behind or damages baseline objects;
- any workflow result is absent, stale, skipped, or tied to a different SHA.

## 6. Evidence boundary

At this snapshot, PR #500's latest recorded head has no associated `pull_request` workflow runs returned by GitHub. This is **no workflow evidence found**, not a failed run. The source PRs' earlier green runs are historical exact-head evidence and do not validate the combined candidate.

**Next gate:** obtain an authorized source-repository integration branch or a local disposable PostgreSQL environment. Until then, keep the work at audit/checklist level and do not claim execution or verification.
