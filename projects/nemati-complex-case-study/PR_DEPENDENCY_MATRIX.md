# Nematisport — Pull Request Dependency and Collision Matrix

**Snapshot:** 2027-01-02  
**Open PR count returned by refreshed GitHub search:** 11  
**Rule:** Draft and active work is preserved. This case-study process did not merge, close, rebase or edit source PRs. PRs #164 and #170 were independently merged upstream during the snapshot refresh.

## 1. Current open PR inventory

| PR | Scope | Base → head | Current handling |
|---|---|---|---|
| #171 | Self-hosted host and backup templates | main → #171 branch | #170 is merged; #171 remains open and GitHub currently reports mergeable=false; CI/Security success on inspected head |
| #165 | Artwork Vault metadata and quarantine contract | main → #165 branch | Mergeability false; shared persistence/migration files; CI/PostgreSQL/Security success |
| #163 | Fast-track audit and OSS reuse documentation | main → #163 branch | Documentation-only; no workflow run returned |
| #161 | Catalogue import queue persistence and admin UI | #160 branch → #161 branch | Child of #160; shared DB/migration files; CI/PostgreSQL/Security success |
| #160 | Catalogue import queue domain contract | #158 branch → #160 branch | Child of #158; CI/PostgreSQL/Security success |
| #158 | Durable catalogue decision ledger | main → #158 branch | Mergeability false; shared persistence/admin/migration files; CI/PostgreSQL/Security success |
| #156 | Storefront completion checklist and OSS register | main → #156 branch | Documentation-only; GitHub currently reports mergeable=false; CI/Security success |
| #147 | Android and Windows native client targets | #146 branch → #147 branch | Child of #146; README/release workflow overlap; CI/native CI/Security success |
| #146 | Self-contained server installation bundle | main → #146 branch | Parent of #147; release workflow overlap; CI/Security success |
| #142 | Evidence-based migration progress dashboard | #141 branch → #142 branch | Child of #141; CI/Security success |
| #141 | Checkpointed SQLite→PostgreSQL rehearsal importer | #140-derived branch → #141 branch | #140 is merged; #141 is still Draft; CI/PostgreSQL/Security success |

## 2. Recently integrated work

- #170 — self-hosted deployment decision and docs: **merged**; merge commit/current main `e9536ac79b0d5b5973fdaf38fbd7c5a2800901a0`.
- #164 — print-job intake and prepress readiness: **merged**; merge commit `c17f2c721e8fcdfe2a5c37e248b55e427ea8c3d7`.
- #153 — commercial operations, authorization and quotation lifecycle: **merged**; merge commit `f429527aa725cbe6c7b30a04e1593142b9883533`.
- #151 — Nematisport AI receptionist: **merged**.
- #150 — integrated studio experience: **merged**.
- #148 — editorial storefront visual system: **merged**.
- #140 — migration preflight streaming/type guards: **merged**.

Do not reopen or duplicate these implementations without a concrete regression or missing acceptance criterion.

## 3. Explicit stacked chains

### Catalogue governance

`main → #158 → #160 → #161`

The queue contract and queue persistence are deliberately stacked on the decision-ledger branch. Review and integrate in dependency order. The three PRs touch shared persistence and PostgreSQL integration files, so do not independently rebase/merge them without a combined-diff review.

### Artwork and print

`main (PR #164 merged) + #165 open`, followed by issues #166 → #167 → #168 as the artwork lifecycle is implemented.

PR #164's print intake/readiness contract is integrated. PR #165 defines artwork metadata and quarantine but is not a functioning upload/storage/scanning system. Connect the approved asset lifecycle only after private storage, scanning, normalization and human prepress gates are proven.

### Self-hosted delivery

`main (PR #170 merged) → #171`

The self-hosted ADR and README alignment are already integrated by #170. PR #171 is now based on main and adds host templates; GitHub reports mergeable=false in the refreshed snapshot. Review its diff against the merged deployment docs and keep the server timer disabled until host-specific values, destination, credentials, encryption, retention and restore tests are approved.

### Native clients and packaging

`main → #146 → #147`

#147 depends on #146. Both modify release-delivery and release-engineering paths; #147 also changes README. Integrate the parent first, then reconcile the child with the accepted deployment decision in #170. Reconcile #147's README/release edits against the already-merged self-hosted decision in #170 before integration.

### Database rehearsal and dashboard

`main (via merged #140) → #141 → #142`

The importer is guarded for a disposable PostgreSQL target and is not a production cutover tool. The progress panel is a snapshot, not live GitHub synchronization. Keep those claims explicit.

## 4. Shared-path collision register

| Shared path | PRs | Risk |
|---|---|---|
| `.github/workflows/postgres-integration.yml` | #158, #161, #165 | Migration count/order and integration steps may diverge |
| `lib/local-db.mjs` | #158, #161, #165 | Multiple additive schema/store changes must be reconciled |
| `scripts/migration-preflight.py` | #158, #161, #165 | Required tables and type guards must be unioned without omissions |
| `scripts/test-postgres-schema.mjs` | #158, #161, #165 | Assertions/index counts/migration coverage must match final schema |
| `lib/local-db.test.mjs` | #158, #165 | Shared test imports and DB fixtures need combined review |
| `app/admin/catalog/page.tsx` | #158, #161 | Decision history/controls and import-queue navigation must compose |
| `README.md` | #170 (merged), #147 (open) | Reconcile #147's stale base and client/release language against current self-hosted main |
| `.github/workflows/release-delivery.yml` | #146, #147 | Server bundle and native artifacts must remain coherent |
| `docs/RELEASE-ENGINEERING.md` | #146, #147 | Delivery matrix and platform status need one canonical update |

GitHub reports `mergeable=false` for #158, #156, #146 and #171; the API also reports false for #165. The precise conflict cause has not been established; use GitHub's merge-base/merge-tree view and exact patches to diagnose before action.

## 5. Recommended integration order

1. Freeze a source snapshot and refresh PR heads/base SHAs.
2. Resolve the #158/#165 shared persistence and migration collision as one reviewed integration plan.
3. Integrate the catalogue stack #158 → #160 → #161 only after the combined schema, preflight, tests and admin UI are coherent.
4. Treat #164 as integrated; review #165's artwork metadata and shared database changes before integration.
5. Treat #170 as integrated; reconcile #171 and the #146 → #147 chain against current self-hosted main.
6. Integrate #141 → #142 after confirming #140 is present in main and migration rehearsal is still disposable-only.
7. Keep #156 and #163 documentation work aligned; avoid duplicate roadmaps and competing progress numbers.

## 6. Revalidation rule

Any rebase, conflict resolution or merge changes the commit under test. Re-run all required workflows on the resulting exact head. Existing green workflow evidence belongs only to the exact SHA that was tested.
