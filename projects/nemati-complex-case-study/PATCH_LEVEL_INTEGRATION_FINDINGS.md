# Patch-Level Integration Findings — Catalog and Artwork PRs

**Snapshot:** 2027-01-02  
**Repository:** `metsam-mastem/Nematisport-` (source; read-only audit)  
**Destination:** Jaryan OS case-study documentation  
**Status:** static patch inspection; no source writes and no runtime test execution.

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

#160 changes the domain contract/tests but adds no migration. If the common baseline contains two migrations, the combined expected count is five. The rollback sequence must execute five downs before the absence check. Verify the migration runner's ordering semantics against the actual baseline; filename order alone is not a runtime test.

## 3. New findings from full patch comparison

### 3.1 #161 schema-test patch is based on the stacked catalogue state

Its test patch assumes `catalog_decisions` already exists, then adds the two queue tables. It asserts 16 indexes and four migrations, which is consistent with the then-current stacked base (15 baseline indexes + one decision index; two queue indexes are created but not included in the asserted index-name list).

This is a test coverage gap: the test does not assert `catalog_import_queue_state_updated_idx` or `catalog_import_queue_events_queue_idx`. The table and a small subset of column checks do not replace index assertions.

### 3.2 #165 is based on a different main snapshot

#165's patch starts from main SHA `9c226d7...`, while #158 starts from `6bf2def...`. Its preflight and schema test do not include catalogue tables because they were not part of its patch base. When the two lines are combined, the final files must be reconciled, not accepted as whichever patch applies last.

### 3.3 #161 changes the schema test's rollback inventory

#161 introduces a separate `rollbackTableNames` list and changes the absent-mode assertion to check only feature tables, reporting `preservedBaseTables: true`. The current combined test must include every new feature table from all three migrations in that rollback inventory, while separately verifying baseline tables remain present. Do not simply pass the full expected schema list to the absent assertion.

### 3.4 #165 artwork tables are metadata-only

The artwork PR adds domain validation, local SQLite metadata tables, PostgreSQL migration, schema assertions and architecture documentation. The architecture explicitly does not claim that a customer upload endpoint or production storage provider is deployed. Keep the case-study status at metadata/quarantine contract, not live artwork upload or scanning service.

## 4. Consolidated acceptance matrix

| Area | Combined requirement |
|---|---|
| Migration history | Five expected migrations, subject to baseline confirmation |
| Up schema | Decision ledger + two queue tables + two artwork tables |
| Rollback absence | All five feature tables absent after five downs |
| Baseline preservation | Baseline tables still present after rollback |
| Index inventory | Assert 21 expected indexes if 15-index baseline is reconfirmed |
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
- The Jaryan OS case-study PR #500 was observed open and draft with `mergeable=false` after the latest documentation commit. No workflow runs were returned for that head. This needs a separate branch-conflict/CI investigation; do not mark it ready or merge it based on this audit.

## 6. Next controlled action

First obtain the latest common main SHA and reconcile the #158 → #160 → #161 stack against it. Then rebase/rebuild #165 on that same base in an authorized candidate branch, merge the schema/preflight/test contracts once, and run the complete PostgreSQL acceptance matrix. Keep all original PRs untouched until the candidate passes.
