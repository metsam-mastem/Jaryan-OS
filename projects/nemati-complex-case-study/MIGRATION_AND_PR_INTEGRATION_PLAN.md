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


## 8. Combined test-contract arithmetic — verified patch-level gaps

The individual PR patches expose additional deterministic mismatches. These are patch-review findings, not claims that a combined workflow was executed.

| Contract | Baseline in inspected diffs | #158 | #161 | #165 | Combined expectation |
|---|---:|---:|---:|---:|---:|
| Migration history rows | 2 | 3 | 4 | 3 on stale base | 5 |
| Expected schema tables | baseline list | +1 decision table | +2 queue tables | +2 artwork tables | baseline +5 |
| Explicit index inventory | 15 | 16 | still 16 (queue indexes not asserted) | 18 on stale base | 21 |
| Migration rollback commands | 2 | 3 | 4 | 3 on stale base | 5 |

### Gaps to fix in the combined branch

1. **Preflight table/column/type coverage:** #165's preflight patch adds only the two artwork tables and does not carry forward catalog_decisions, catalog_import_queue and catalog_import_queue_events, their required columns, revision integer typing or the queue JSONB checks. The final preflight must contain the union.
2. **Schema test table inventory:** #165's tableNames patch adds artwork tables to its stale baseline but omits all three catalogue tables. The combined test must assert all five new tables.
3. **Queue index assertions:** #161 creates catalog_import_queue_state_updated_idx and catalog_import_queue_events_queue_idx, but its schema test inventory still lists only the catalogue-decision index. Add both queue indexes to the asserted inventory.
4. **Index count:** #165 asserts 18 indexes on its older base; #158 adds one index and #161 adds two. If the common baseline is 15, the combined explicit inventory should assert 21, including all six indexes added by the three feature migrations (1 decision + 2 queue + 3 artwork). Confirm the baseline on the final migration sequence rather than hard-coding this arithmetic without running it.
5. **Migration history:** #165 expects three migration rows on its older base, while #158 and #161 together add two migrations. The combined stack should expect five rows if the common baseline has two. Verify against the actual migration directory and clean disposable database.
6. **Rollback workflow:** all three PRs add one db:migrate down command to the same workflow block. The combined workflow must roll back all five migrations before the absent assertion, then reapply the full stack and rerun schema checks.

**Acceptance test:** start from an empty disposable PostgreSQL database; apply the full migration sequence; run schema parity, preflight and all domain probes; roll back the full sequence; assert every feature table and index is absent while base-table preservation matches the intended test; reapply and repeat. Record the exact SHA and workflow URL. No production DB is involved.
