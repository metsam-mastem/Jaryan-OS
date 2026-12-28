# Current-State Repository Assessment
**Snapshot:** 2026-12-28  
**Repository:** metsam-mastem/Jaryan-OS  
**Main commit:** 6550c36dbe3ab7a349cd05b7706c19bbac3d2d58  
**Git tree:** 5d947222eee05e86070468a812e1e49c10b59f0a

## 1. Repository byte and tree census

| Metric | Verified value |
|---|---:|
| Recursive tree entries (including directories) | 4,532 |
| Tracked blobs | 4,053 |
| Directory/tree entries | 477 |
| Raw tracked blob bytes | 18,796,298 |
| Successful blob reads | 4,053 / 4,053 |
| Blob read failures | 0 |
| Gitlinks | 2 |
| Symlinks | 0 |
| Git LFS pointer files | 0 |
| Exact SHA-256 duplicate groups | 3 |
| Paths in exact duplicate groups | 6 |
| Tree truncated | No |

**Raw-byte result: PASS** for the exact main commit and tree listed above. The census reads each tracked blob by Git object identity; it is not a semantic duplicate scan, secret scan, license clearance or recursive submodule payload audit.

- Workflow: [52192605508](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52192605508)
- Architecture validation workflow: [52192605445](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52192605445)
- Artifact: `jaryan-os-byte-census-6550c36dbe3ab7a349cd05b7706c19bbac3d2d58`
- Artifact size: 654,057 bytes
- Artifact SHA-256: `83e21f99f623d8b9dd1a91b5d74655f90d5df24d553ed82b0faa3f4aeee2e2b4`

## 2. Live Git branch snapshot

The post-PR-492 inventory is a point-in-time snapshot captured after PR #492 merged and before the inventory-refresh PR was opened.

| Metric | Verified value |
|---|---:|
| Observed branch refs | 487 |
| Exported branch rows | 486 |
| Unique branch-head SHAs | 485 |
| Protected refs reported by GitHub | 0 |
| Open PRs at capture | 7 |
| Exact duplicate-head groups | 1 |
| Snapshot generator branch excluded | audit/postmerge-492-branch-refresh-2026-12-28 |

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

## 3. JARYAN identity and system architecture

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

## 4. Typed artifact and release contracts

The artifact registry distinguishes knowledge, source/provenance, dataset, graph, model, software, harness/workflow, engineering, media, evidence and release outputs.

- Shared artifact envelope: [jaryan-artifact-manifest.schema.json](../../schemas/jaryan-artifact-manifest.schema.json)
- Artifact family registry: [jaryan-artifact-types.json](../../registry/jaryan-artifact-types.json)
- Release profiles: [jaryan-release-profiles.json](../../registry/jaryan-release-profiles.json)
- Canonical system graph: [jaryan-system-graph.json](../../maps/jaryan-system-graph.json)
- Mermaid system graph: [jaryan-system-graph.mmd](../../maps/jaryan-system-graph.mmd)
- Artifact lifecycle state machine: [jaryan-artifact-lifecycle.mmd](../../maps/jaryan-artifact-lifecycle.mmd)

The shared manifest binds artifact identity/type/version, lifecycle, producer, source lineage, storage, integrity digest, rights, assurance evidence and optional release metadata. Domain payload schemas remain owned by their bounded contexts.

## 5. Validation status

| Validation | Status | Evidence |
|---|---|---|
| JARYAN module/product/artifact/release registry consistency | PASS | Architecture CI run 52192605445 |
| System graph endpoint and dependency checks | PASS | Architecture CI run 52192605445 |
| Branch inventory and topology consistency | PASS | Architecture validator in same CI run |
| Validator unit tests, including negative cases | PASS | Architecture CI run 52192605445 |
| Exact tracked-blob raw-byte census | PASS | Run 52192605508 |
| Full repository test suite | NOT RUN | Not part of this focused validation |
| Branch age / last-commit analysis | NOT RUN | Requires full ref commit-date scan |
| Merge-base / ahead-behind / patch-equivalence analysis | NOT RUN | No destructive disposition made |
| Recursive audit of two gitlink targets | NOT RUN | External repositories are outside parent tree |
| Main branch protection / ruleset configuration | BLOCKED | Connected repository interface does not expose ruleset write operation |

## 6. Repository governance findings

- GitHub reports zero protected refs, including `main`. This is a high-priority administrative governance gap.
- Branch namespace inconsistency remains: `feat/` and legacy `feature/`; `integration/` and legacy `integrate/`. New work uses `feat/` and `integration/`; existing refs are preserved.
- The duplicate-head pair is retained pending PR history, unique-commit, release-reference and owner-intent checks.
- No branch refs were deleted, renamed, rebased or force-pushed during this work.
- No existing source/product directories were bulk-moved or deleted.
- Branch protection must be configured by a repository administrator; CODEOWNERS alone does not enforce required review without an active ruleset.

## 7. Historical census snapshots

These snapshots are separate and must not be combined:

| Snapshot | Commit | Tracked blobs | Bytes | Result |
|---|---|---:|---:|---|
| PR #491 post-architecture main | `e8b6209be5549bfeb2b8219bf00ddf73222f5e9a` | 4,048 | 18,754,654 | PASS |
| PR #492 merge tree / current main | `6550c36dbe3ab7a349cd05b7706c19bbac3d2d58` | 4,053 | 18,796,298 | PASS |

PR #492 merged the product-boundary documentation, refreshed Git topology exports, artifact manifest schema, artifact lifecycle contract, architecture graph projections, and validator/test enhancements. The exact current-main census is the second row.

## 8. Scope and interpretation

The byte census covers the parent repository's tracked Git blobs only. Two gitlinks are present; their target repositories and payload bytes require separate recursive audits. No LFS pointer files were detected. Exact duplicate groups are byte-identical by SHA-256; semantic duplicates are outside this check. A successful census does not establish that the repository is free of secrets, license conflicts, vulnerabilities or stale branches.
