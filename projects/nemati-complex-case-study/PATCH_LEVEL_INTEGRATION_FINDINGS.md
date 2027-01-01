# Patch-Level Integration Findings — Catalog and Artwork PRs

**Snapshot:** 2027-01-02  
**Repository:** `metsam-mastem/Nematisport-` (source; read-only audit)  
**Destination:** Jaryan OS case-study documentation  
**Status:** static patch inspection refreshed against current source `main`; no source writes and no combined runtime test execution.

## 1. Dependency graph confirmed from PR metadata

The PRs are not four independent changes:

```text
main @ 6bf2def
  └─ #158 decision ledger
       └─ #160 import-queue domain contract
            └─ #161 import-queue persistence + UI + migration

main @ 9c226d7
  └─ #165 artwork-vault metadata/quarantine contract
```

| PR | Head SHA | Base branch | Base SHA | Meaning |
|---|---|---|---|---|
| #158 | `8ceb26d221a10c37f1e579179e45f0281b1c3c0d` | main | `6bf2def3b2bd3ad66574f81d844d5d4f5b5658c0` | Root of catalogue stack |
| #160 | `5620e1663974cade742d07b463436a2a0d8ac3a5` | #158 branch | #158 head above | Contract-only child; no migration |
| #161 | `76929a24ce8b92616c68f5ad86ae152ff843e217` | #160 branch | #160 head above | Persistence child; adds queue migration |
| #165 | `98154913804e80f983f656c6a82c5c9bd9a7145d` | main | `9c226d73dd1b1b4b93039fbbcab14061fa00dc56` | Separate artwork line |

**Integration consequence:** preserve the #158 → #160 → #161 stack as a dependency chain. Do not retarget #161 directly to main before its contract and decision-ledger dependencies are deliberately incorporated. #165 is a separate line based on a different main SHA and needs an explicit common-base reconciliation.

## 2. Migration order and rollback contract

The migration filenames establish this chronological order:

1. `1798329600001_catalog_decision_ledger.js` — #158
2. `1798333200001_catalog_import_queue.js` — #161
3. `1798848000000_artwork_vault.js` — #165

#160 changes the domain contract/tests but adds no migration. The original PR bases had two migrations, but current `main` has since added `1798336800000_monetary_normalization.js`. Current `main` therefore asserts three migrations and 18 indexes. The combined expected count is now **six migrations** (three current baseline + decision ledger + import queue + artwork vault), and the rollback sequence must execute **six downs** before the feature-table absence check. Verify this against the final merged migration tree; filename order alone is not a runtime test.

## 3. New findings from full patch comparison

### 3.1 #161 schema-test patch is based on the stacked catalogue state

Its test patch assumes `catalog_decisions` already exists, then adds the two queue tables. It asserts 16 indexes and four migrations, consistent with its stale stacked base (15 baseline indexes + one decision index; two queue indexes are created but not included in the asserted index-name list). Current `main` already has 18 indexes and three migrations after monetary normalization. A rebased combined schema test must preserve the currency columns and three monetary indexes, then add the catalogue/artwork indexes.

This is a test coverage gap: the test does not assert `catalog_import_queue_state_updated_idx` or `catalog_import_queue_events_queue_idx`. The table and a small subset of column checks do not replace index assertions.

### 3.2 #165 is based on a different main snapshot

#165's patch starts from main SHA `9c226d7...`, while #158 starts from `6bf2def...`. Its preflight and schema test do not include catalogue tables because they were not part of its patch base. When the two lines are combined, the final files must be reconciled, not accepted as whichever patch applies last.

### 3.3 #161 changes the schema test's rollback inventory

#161 introduces a separate `rollbackTableNames` list and changes the absent-mode assertion to check only feature tables, reporting `preservedBaseTables: true`. The current combined test must include every new feature table from all three feature migrations in that rollback inventory, while separately verifying baseline tables remain present. Do not simply pass the full expected schema list to the absent assertion.

### 3.4 #165 artwork tables are metadata-only

The artwork PR adds domain validation, local SQLite metadata tables, PostgreSQL migration, schema assertions and architecture documentation. The architecture explicitly does not claim that a customer upload endpoint or production storage provider is deployed. Keep the case-study status at metadata/quarantine contract, not live artwork upload or scanning service.

## 4. Consolidated acceptance matrix

| Area | Combined requirement |
|---|---|
| Migration history | Six expected migrations (3 current baseline + 3 feature migrations) |
| Up schema | Decision ledger + two queue tables + two artwork tables |
| Rollback absence | All five feature tables absent after six downs; baseline tables preserved |
| Baseline preservation | Baseline tables still present after rollback |
| Index inventory | Assert 24 expected indexes (18 current baseline + 6 feature indexes), after exact combined-tree verification |
| Queue indexes | Explicitly assert both queue indexes |
| Preflight | Include all five feature tables and their required column/type/JSONB checks |
| Append-only | Exercise decision and queue-event immutability; artwork review-event immutability |
| Runtime | Run PostgreSQL runtime probe for queue persistence and idempotency |
| Artwork scope | Do not imply file storage, scanning, normalization or upload API exists |

## 5. Evidence and limits

- PR #158, #160, #161 and #165 were fetched as open, unmerged PRs in this snapshot.
- Their current head/base relationships are recorded above.
- Earlier green checks belong to their exact historical heads; they do not prove compatibility after rebasing or combining.
- No combined candidate was built, no disposable PostgreSQL database was run, and no security/runtime test is claimed.
- Jaryan OS PR #500 remains a separate documentation-only Draft PR. Its scoped documentation workflow has passed on exact head `a94c05b5a7f416de449515b551ac35a66270b3d1`; later status-only commit evidence is tracked in `STATUS.md`.

## 6. Next controlled action

First obtain the latest common main SHA and reconcile the #158 → #160 → #161 stack against it. Then rebase/rebuild #165 on that same base in an authorized candidate branch, merge the schema/preflight/test contracts once, and run the complete PostgreSQL acceptance matrix. Keep all original PRs untouched until the candidate passes.


## 7. Current-main reconciliation — 2027-01-02

**Current source main:** `4591aeea69c5d6b4fa38f4801e5caa02887aeac1`.

| PR | Current state | Base lag vs current main | Exact-head CI |
|---|---|---:|---|
| #158 | open, Draft, mergeability unknown | 12 commits | CI, PostgreSQL integration, Security: success |
| #160 | open, Draft, mergeable true / unstable | 12 commits | CI, PostgreSQL integration, Security: success |
| #161 | open, Draft, mergeable true / unstable | 12 commits | CI, PostgreSQL integration, Security: success |
| #165 | open, Draft, mergeability unknown | 8 commits | CI, PostgreSQL integration, Security: success |

These successful runs are tied to the listed historical heads, not to the current-main combined tree.

### 7.1 Mainline files that now collide with the feature stack

Comparing each PR's old base with current `main` shows that mainline has also changed the following shared files:

- `.github/workflows/postgres-integration.yml`
- `lib/local-db.mjs`
- `lib/local-db.test.mjs`
- `scripts/migration-preflight.py`
- `scripts/test-postgres-schema.mjs`

Mainline also added the monetary-normalization migration `1798336800000_monetary_normalization.js`, expanded currency/minor-unit schema assertions and raised the baseline index inventory from 15 to 18. The feature branches must be reconciled with these changes, not merely replayed as if the old base still existed.

### 7.2 Updated combined arithmetic

| Contract | Old branch-base assumption | Current-main combined target |
|---|---:|---:|
| Baseline migrations | 2 | 3 |
| Feature migrations | 3 | 3 |
| Total migrations | 5 | **6** |
| Baseline indexes | 15 | 18 |
| Feature indexes | 6 | 6 |
| Total indexes | 21 | **24** |
| Rollback downs before absence check | 5 | **6** |
| Feature tables | 5 | 5 |

The six feature indexes are one decision-ledger index, two import-queue indexes and three artwork indexes. The final index list must explicitly assert both queue indexes; their creation without assertion is insufficient.

### 7.3 Required reconciliation order

1. Rebuild the catalogue stack on current `main`, preserving monetary-normalization columns, constraints and indexes.
2. Integrate #158, then #160, then #161 in dependency order.
3. Reconcile #165's artwork metadata migration and append-only review events into the same combined preflight/schema-test inventory.
4. Update PostgreSQL workflow rollback count to six and test feature-table absence separately from baseline-table preservation.
5. Update migration preflight with all five feature tables, required columns, integer/timestamp/JSONB expectations and data checks.
6. Re-run CI, PostgreSQL integration and Security analysis on the combined candidate head. Do not reuse historical green checks as combined evidence.

**Mergeability is not conflict resolution evidence.** GitHub currently returns `mergeable=null` / `unknown` for #158 and #165, and `mergeable=true` / `unstable` for #160 and #161. The current base-lag and shared-path findings still require a combined candidate and fresh checks. Original source PRs remain untouched.
