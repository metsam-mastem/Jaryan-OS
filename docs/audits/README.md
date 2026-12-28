# EKTA Audit Register

Current repository-wide audit package (2026-12-20):

1. [Repository intelligence audit](EKTA_REPOSITORY_INTELLIGENCE_AUDIT_2026-12-20.md) — evidence boundary, inventory axes, preliminary findings and acceptance gates.
2. [Execution plan](EKTA_REPOSITORY_AUDIT_EXECUTION_PLAN_2026-12-20.md) — parallel workstreams, dependencies, priority and completion rules.
3. [Integration and dependency register](EKTA_INTEGRATION_AND_DEPENDENCY_REGISTER_2026-12-20.md) — subsystem families, integration goals and weakly useful standalone fragments.
4. [Byte-level audit method](EKTA_BYTE_LEVEL_AUDIT_METHOD_2026-12-20.md) — exact tracked-blob hashing and scope limits.
5. [Byte census tool](../../tools/audit_repository_bytes.py) — reproducible SHA-256 manifest and exact duplicate detection.
6. [Byte census workflow](../../.github/workflows/ekta-byte-audit.yml) — exact-revision CI artifact generation.
7. [Exact-duplicate triage](EKTA_EXACT_DUPLICATE_TRIAGE_2026-12-20.md) — disposition of both byte-identical groups; no deletion.
8. [Live PR and branch inventory](EKTA_LIVE_PR_BRANCH_INVENTORY_2026-12-20.md) — all 22 open PRs and 364 branches, with six confirmed dirty PRs.
9. [Dirty PR overlap map](EKTA_DIRTY_PR_OVERLAP_MAP_2026-12-20.md) — shared README and canonical registry paths across six dirty PRs.

## Verified byte-census evidence

- PR: #354 — https://github.com/metsam-mastem/EKTA/pull/354
- PR head SHA: `e7113ddabd3b57dc031cdf8f1fd6e3203730fd78`.
- GitHub Actions run: https://github.com/metsam-mastem/EKTA/actions/runs/50615029984
- Run conclusion: SUCCESS; job `tracked-byte-census` and all steps succeeded.
- Checkout commit (PR merge ref): `549ed5fa23923a55d23c5f82c0856f77c205821a`; tree SHA: `7092195c838617bbd9796499f73e00f534cf70c9`.
- Tree entries including directories: 2,292; tracked blobs: 1,950.
- Blob reads: 1,950 successful / 0 failed.
- Tracked blob bytes: 9,419,717.
- Gitlinks: 2; symlinks: 0; LFS pointers: 0.
- Exact duplicate groups: 2; paths in those groups: 4. These are candidates for review, not authorization to delete.
- Artifact: `ekta-byte-census-549ed5fa23923a55d23c5f82c0856f77c205821a`, 338,749 bytes, retained until 2027-03-20.

The workflow tested the GitHub-generated pull-request merge ref, which contains the PR head merged with its base. The PR head and checkout commit are recorded separately to avoid conflating them.

## Remaining evidence status

- Tracked-blob byte census: GREEN for the recorded checkout commit.
- Semantic duplicate and conflict review: NOT RUN.
- Full canonical ID/reference scan: NOT RUN.
- Full PR/branch reconciliation: PARTIAL; live open PR inventory exists, detailed branch disposition remains.
- Recovery/backup drill: NOT RUN.
- PR #354 merge: NOT DONE; latest metadata reports mergeable/clean, but merge still requires the repository's review and required-check policy.

Update this index only with exact commit and evidence references. Do not mark pending items complete from plans alone.


## JARYAN-OS verified repository census — 2026-12-28

Current main snapshot:
- Commit: `f2a1388c13838299dee88e11f3e2626d993a23d0`
- Git tree SHA: `79d77ca81368d05975622dbfee480aa698273dc5`
- Recursive tree entries: 4,532 (477 directories + 4,053 blobs + 2 gitlinks).
- Raw-byte census: PASS — 4,053/4,053 blob reads successful; 0 failures; 18,799,875 tracked bytes.
- Exact duplicate groups: 3 across 6 paths.
- Gitlinks: 2; symlinks: 0; LFS pointers: 0.
- Workflow run: [52193929783](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52193929783).
- Artifact SHA-256: `06f141f22d5ff682a775941513cf47da291ddbfafcee834a7b8c3decc6bc42e5`.

## Current audit artifacts

1. [Verified byte-level audit report](JARYAN_OS_BYTE_LEVEL_AUDIT_2026-12-28.md) — current raw-byte result, extension inventory, top-level distribution and scope limits.
2. [Tracked file inventory CSV](JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv) — all 4,053 tracked blobs with path, mode, Git object ID, size and extension. Git object IDs are not raw-byte SHA-256 values.
3. [Exact duplicate graph JSON](JARYAN_OS_BYTE_DUPLICATE_GRAPH_2026-12-28.json) and [Mermaid](JARYAN_OS_BYTE_DUPLICATE_GRAPH_2026-12-28.mmd) — current exact byte-identity groups.
4. [Current Git branch inventory JSON](../REPOSITORY_ARCHITECTURE/branch-inventory-current-2026-12-28.json) and [CSV](../REPOSITORY_ARCHITECTURE/branch-inventory-current-2026-12-28.csv).
5. [Current Git branch topology graph](../REPOSITORY_ARCHITECTURE/branch-topology-current-2026-12-28.json) and [Mermaid overview](../REPOSITORY_ARCHITECTURE/branch-topology-current-2026-12-28.mmd).
6. [JARYAN system architecture graph](../../maps/jaryan-system-graph.json) and [Mermaid projection](../../maps/jaryan-system-graph.mmd).
7. [Artifact lifecycle state machine](../../maps/jaryan-artifact-lifecycle.mmd).

## Historical graph snapshots

- `JARYAN_OS_REPOSITORY_GRAPH_2026-12-28.json` and its Mermaid overview are retained as the earlier 4,475-entry metadata snapshot; they are not the current 4,532-entry tree.
- The current path-level inventory CSV and branch/system graphs are the current projections.
- The raw-byte workflow artifact is the authority for per-blob raw SHA-256 manifest data; the repository CSV is a Git metadata inventory, not a substitute for that manifest.

