# Current-State Repository Assessment
**Snapshot:** 2026-12-28  
**Repository:** metsam-mastem/Jaryan-OS  
**Main commit:** f2a1388c13838299dee88e11f3e2626d993a23d0  
**Git tree:** 79d77ca81368d05975622dbfee480aa698273dc5

## 1. Repository byte and tree census

| Metric | Verified value |
|---|---:|
| Recursive tree entries (including directories) | 4,532 |
| Tracked blobs | 4,053 |
| Directory/tree entries | 477 |
| Raw tracked blob bytes | 18,799,875 |
| Successful blob reads | 4,053 / 4,053 |
| Blob read failures | 0 |
| Gitlinks | 2 |
| Symlinks | 0 |
| Git LFS pointer files | 0 |
| Exact SHA-256 duplicate groups | 3 |
| Paths in exact duplicate groups | 6 |
| Tree truncated | No |

**Raw-byte result: PASS** for the exact main commit and tree listed above. The census reads each tracked blob by Git object identity; it is not a semantic duplicate scan, secret scan, license clearance or recursive submodule payload audit.

- Workflow: [52193929783](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52193929783)
- Artifact: `jaryan-os-byte-census-32c2bc75f30cdc409df45cb8504149fcb90035b`
- Artifact size: 654,028 bytes
- Artifact SHA-256: `06f141f22d5ff682a775941513cf47da291ddbfafcee834a7b8c3decc6bc42e5`

## 2. Live Git branch snapshot

The branch inventory is a point-in-time snapshot captured on main commit 32c2bc75f30cdc409df45cb8504149fcb90035b after PR #495 merged and before this final inventory-refresh PR was opened. Seven open PRs were observed at capture.

| Metric | Verified value |
|---|---:|
| Observed branch refs | 492 |
| Exported branch rows | 491 |
| Unique branch-head SHAs | 490 |
| Protected refs reported by GitHub | 0 |
| Open PRs at capture | 7 |
| Exact duplicate-head groups | 1 |
| Snapshot generator branch excluded | audit/final-byte-report-and-branch-refresh |

The excluded branch is omitted only to prevent self-referential moving-head data. All other observed refs are represented in the inventory. The one exact duplicate pair is:
- `feat/ucm-context-runtime-v0.3-final`
- `feat/ucm-context-runtime-v0.3-review`
- Shared head: `1791bd05293cee5123f678a78a988faa00078ae6`

This proves exact head equality, not that either branch is safe to delete. PR association is limited to all open PRs plus the latest 100 all-state PR records; no match in that sample does not prove absence of PR history.

The seven open PRs at capture were #488, #487, #486, #485, #484, #483 and #482. Branch namespace counts and all branch-to-PR associations are in the JSON/CSV inventory and graph exports.

- [Branch inventory JSON](branch-inventory-current-2026-12-28.json)
- [Branch inventory CSV](branch-inventory-current-2026-12-28.csv)
- [Branch topology JSON graph](branch-topology-current-2026-12-28.json)
- [Branch topology Mermaid projection](branch-topology-current-2026-12-28.mmd)
- [Branch governance](BRANCH_GOVERNANCE.md)

## 3. Root path ownership coverage

- Root-level paths in the recursive Git tree: 56 (40 directories + 16 files).
- Root-level path declarations in repository-topology.yml: 56.
- Unmapped root paths: 0.
- Stale declared root paths: 0.
- Result: **PASS**, all 56 root-level paths have a declared layer, owner and responsibility (manual tree-to-YAML comparison).
- Automated coverage validation and negative unit test: PASS — architecture CI run 52193648050 (5 tests).

## 4. JARYAN identity and system architecture

The accepted system identity is **JARYAN — Engineering & Production Superfactory**.

- JARYAN: ecosystem identity and end-to-end engineering/production system.
- Jaryan OS: user-space operating environment and shared capability/runtime fabric over existing host operating systems; no custom kernel claim.
- EKTA: engineering knowledge, taxonomy, evidence and specialist-atlas subsystem.
- Universal Workbench: cross-domain experience and composition surface.
- Harness Factory: governed design, composition, evaluation and packaging of task/tool/agent/workflow/domain harnesses.
- Domain/product factories: repeatable production lines with explicit inputs, processing contracts, outputs and release gates.

The architecture is a federated modular monolith with bounded contexts and adapter-based execution. Five logical planes are defined: experience, production, capability, knowledge/data and control. Their logical separation does not require separate deployments.

Canonical references:
- [System Charter](../JARYAN_PLATFORM/SYSTEM_CHARTER.md)
- [System Architecture](../JARYAN_PLATFORM/SYSTEM_ARCHITECTURE.md)
- [Input/Processing/Output Model](../JARYAN_PLATFORM/INPUT_PROCESSING_OUTPUT_MODEL.md)
- [Capability and Artifact Taxonomy](../JARYAN_PLATFORM/CAPABILITY_AND_ARTIFACT_TAXONOMY.md)
- [Artifact Lifecycle](../JARYAN_PLATFORM/ARTIFACT_LIFECYCLE.md)
- [Release Engineering](../JARYAN_PLATFORM/RELEASE_ENGINEERING.md)

## 5. Typed artifact and release contracts

The artifact registry distinguishes knowledge, source/provenance, dataset, graph, model, software, harness/workflow, engineering, media, evidence and release outputs.

- Shared artifact envelope: [jaryan-artifact-manifest.schema.json](../../schemas/jaryan-artifact-manifest.schema.json)
- Artifact family registry: [jaryan-artifact-types.json](../../registry/jaryan-artifact-types.json)
- Release profiles: [jaryan-release-profiles.json](../../registry/jaryan-release-profiles.json)
- Canonical system graph: [jaryan-system-graph.json](../../maps/jaryan-system-graph.json)
- Mermaid system graph: [jaryan-system-graph.mmd](../../maps/jaryan-system-graph.mmd)
- Artifact lifecycle state machine: [jaryan-artifact-lifecycle.mmd](../../maps/jaryan-artifact-lifecycle.mmd)

The shared manifest binds artifact identity/type/version, lifecycle, producer, source lineage, storage, integrity digest, rights, assurance evidence and optional release metadata. Domain payload schemas remain owned by their bounded contexts.

## 6. Validation status

| Validation | Status | Evidence |
|---|---|---|
| JARYAN module/product/artifact/release registry consistency | PASS | Architecture CI run 52192781332 |
| System graph endpoint and dependency checks | PASS | Architecture CI run 52192781332 |
| Branch inventory and topology consistency | PASS | Architecture validator in same CI run |
| Validator unit tests, including negative cases | PASS | Architecture CI run 52192781332 |
| Exact tracked-blob raw-byte census on main | PASS | Main push run 52192866686 |
| Full repository test suite | NOT RUN | Not part of this focused validation |
| Branch age / last-commit analysis | NOT RUN | Requires full ref commit-date scan |
| Merge-base / ahead-behind / patch-equivalence analysis | NOT RUN | No destructive disposition made |
| Recursive audit of two gitlink targets | NOT RUN | External repositories are outside parent tree |
| Main branch protection / ruleset configuration | BLOCKED | Connected repository interface does not expose ruleset write operation |

## 7. Repository governance findings

- GitHub reports zero protected refs, including `main`. This is a high-priority administrative governance gap.
- Branch namespace inconsistency remains: `feat/` and legacy `feature/`; `integration/` and legacy `integrate/`. New work uses `feat/` and `integration/`; existing refs are preserved.
- The duplicate-head pair is retained pending PR history, unique-commit, release-reference and owner-intent checks.
- No branch refs were deleted, renamed, rebased or force-pushed during this work.
- No existing source/product directories were bulk-moved or deleted.
- Branch protection must be configured by a repository administrator; CODEOWNERS alone does not enforce required review without an active ruleset.

## 8. Historical census snapshots

These snapshots are separate and must not be combined:

| Snapshot | Commit | Tracked blobs | Bytes | Result |
|---|---|---:|---:|---|
| PR #491 post-architecture main | `e8b6209be5549bfeb2b8219bf00ddf73222f5e9a` | 4,048 | 18,754,654 | PASS |
| PR #492 merge tree | `6550c36dbe3ab7a349cd05b7706c19bbac3d2d58` | 4,053 | 18,796,298 | PASS |
| PR #493 merge tree | `599e7316c5dff94a58114e6d1296cc692721410a` | 4,053 | 18,793,996 | PASS |
| PR #494 merge tree | `6f98ece54bc4ad83cb53a656dc805d62189658fb` | 4,053 | 18,794,861 | PASS |
| PR #495 merge tree | `32c2bc75f30cdc409df45cb8504149fcb90035b5` | 4,053 | 18,798,029 | PASS |\n| PR #496 merge tree / current main | `f2a1388c13838299dee88e11f3e2626d993a23d0` | 4,053 | 18,799,875 | PASS |

PR #492 established the typed artifact lifecycle and manifest contract. PR #493 refreshed branch inventory and reconciled current-state evidence. The latest mainline census is the sixth row. Main was advanced to f2a1388c13838299dee88e11f3e2626d993a23d0 by PR #496; its tree and census metrics match the recorded 4,053-blob / 18,799,875-byte result.

## 9. Scope and interpretation

The byte census covers the parent repository's tracked Git blobs only. Two gitlinks are present; their target repositories and payload bytes require separate recursive audits. No LFS pointer files were detected. Exact duplicate groups are byte-identical by SHA-256; semantic duplicates are outside this check. A successful census does not establish that the repository is free of secrets, license conflicts, vulnerabilities or stale branches.
