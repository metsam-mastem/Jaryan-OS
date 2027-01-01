# Nematisport — Migration and PR Integration Plan

**Snapshot:** 2027-01-02  
**Purpose:** Convert live PR evidence into a safe, deterministic integration sequence. This is a case-study plan; no Nematisport source PR was changed or merged by this work.

## 1. Fresh repository evidence

- Latest repository commit observed: `8e624762da03c55ee3e53775738b860d2d58b81f`, whose diff records #171 as merged.
- Current open PR search returned 10 PRs.
- #171 is merged at `6808827934a87f8f321d87119f9db7b7ad3c24fb`. Exact-head CI and Security passed before merge; post-merge workflow evidence was not confirmed.
- #158, #156, #146, #163 and #165 report `mergeable=false`.
- #160 and #161 report `mergeable=true`, but remain open and unmerged. Their metadata contains non-null `merge_commit_sha` values despite `merged=false`; treat the explicit merged flag/state as authoritative and do not infer integration.
- #141 and #142 remain open; #140 is merged.

## 2. Catalogue stack: #158 → #160 → #161

| PR | Role | Exact-head evidence inspected | Integration condition |
|---|---|---|---|
| #158 | Durable four-stage decision ledger | CI #651, PostgreSQL #57, Security #395 — PASS | Reconcile stale base and mergeability; preserve migration and workflow semantics |
| #160 | Import queue domain contract | CI #695, PostgreSQL #72, Security #439 — PASS | Integrate only after #158; verify contract against the persistence implementation |
| #161 | Durable queue persistence and admin API | CI #695, PostgreSQL #72, Security #439 — PASS | Integrate after #160; review complete combined schema/API/admin diff |

The exact-head green runs are evidence for those SHAs only. They do not prove the combined stack or a post-rebase head.

## 3. Artwork PR #165: concrete collision

PR #165 adds the artwork metadata migration `1798848000000_artwork_vault.js` and edits `lib/local-db.mjs`, `scripts/migration-preflight.py`, and PostgreSQL schema tests.

The inspected #165 preflight patch adds `artwork_assets` and `artwork_review_events`, but its resulting expected-table list does not include the catalogue tables added by #158 and #161 (`catalog_decisions`, `catalog_import_queue`, `catalog_import_queue_events`). A naive merge/replacement of the preflight file could therefore drop checks for already-integrated catalogue capabilities.

**Required resolution:** construct one unioned preflight contract; confirm every required table, column, JSONB/integer/timestamp type and migration rollback count; then run the combined PostgreSQL integration suite on the exact resulting head. Do not resolve this by choosing one branch's file wholesale.

The #165 exact head has green CI run #734, PostgreSQL integration #94 and Security #478. This is useful evidence, not proof of compatibility with the current main or catalogue stack.

## 4. Migration sequencing controls

1. Freeze the latest main SHA and all PR head/base SHAs.
2. Reconcile #158 against current main first.
3. Integrate #160 and #161 in their declared stack order after reviewing the combined diff.
4. Rebase/reconcile #165 against the resulting schema baseline; union all shared preflight and test assertions.
5. Verify migration ordering, idempotence, rollback and reapply across the full sequence. The artwork migration timestamp is later than the two catalogue migrations, but timestamp order alone is not sufficient proof.
6. Re-run CI, PostgreSQL integration, security and relevant route tests on each resulting exact head.
7. Only then consider merge readiness. No production database cutover is implied.

## 5. Release and migration branches

- #170 and #171 are integrated. #171's systemd timer is a template; no host installation or scheduled backup activation is evidenced.
- #146 → #147 remains a stacked release/client chain. Reconcile its old base against #170/#171 and current release documentation. Native clients remain health-check foundations; authenticated workflows and signing are separate gates.
- #140 is integrated; #141 → #142 remains a rehearsal/import and snapshot-dashboard chain. The importer remains disposable-target-only, and the dashboard is not live GitHub synchronization.
- #163 remains open with stale baseline and mergeability false. Avoid maintaining competing progress snapshots; refresh it only after implementation PRs are reconciled.

## 6. Do not do

- Do not merge a PR because its historical exact-head checks passed.
- Do not assume a non-null `merge_commit_sha` means a PR is merged when GitHub reports `merged=false`.
- Do not replace shared migration/preflight files with one branch's version without schema-union review.
- Do not activate payments, publication, upload serving, scheduled backups or production migration as part of this documentation task.
- Do not claim product completion from PR counts, changed-file counts or green CI alone.

## 7. Immediate next gate

Produce a combined schema and migration review for #158/#160/#161/#165, then validate the unioned files against a disposable PostgreSQL instance. Until that is done, the catalogue/artwork integration lane remains **BLOCKED**.
