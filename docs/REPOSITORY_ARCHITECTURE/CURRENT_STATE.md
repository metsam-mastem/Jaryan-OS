# Current-State Architecture Assessment

Snapshot: 2026-12-28
Commit: 0234cc1ec6ddeffc995e91e15952305893ec5d8b

## 1. Measured repository baseline

| Metric | Value |
|---|---:|
| Recursive Git tree entries | 4,474 |
| Tracked blobs | 3,997 |
| Directories | 475 |
| Sum of declared blob sizes | 15,385,882 bytes |
| Remote branches at initial snapshot | 483 |
| Protected branches at initial snapshot | 0 |
| Latest recount after creating this architecture branch | 484 |
| Protected branches at latest recount | 0 |
| Open pull requests at initial branch snapshot | 8 |
| Latest open pull request recount | 9 |
| Tree truncated | No |

Branch inventory includes all five API pages (100 + 100 + 100 + 100 + 83) and is a point-in-time snapshot taken before this architecture branch was created. A fresh five-page recount now returns 484 branches, all 484 reported unprotected. The committed inventory remains the original 483-branch snapshot for reproducibility; the additional architecture branch is identified separately. It does not infer branch age or safe deletion from names.

## 2. Structural observations

The root contains multiple classification and ownership areas: docs, architecture, governance, maps, taxonomy, encyclopedia, catalogs, registry, data, sources, resources, references, research, projects, apps, runtime, rust, tools, scripts, tests, workflows, orchestration, execution-lab, decision-lab, plugins, integrations, assets, cad, examples, manifests, schemas, templates, benchmarks, config, enablement and upds.

These paths are not automatically duplicates. They have different, sometimes overlapping roles. Their canonical authority, scope, file types and read/write ownership must be explicit in the topology map before consolidation.

## 3. High-priority deviations

| ID | Finding | Evidence | Risk | Required correction |
|---|---|---|---|---|
| RA-001 | Historical identity mismatch | Prior root README identified EKTA as sole product; owner decision now accepted in ADR-JOS-IDENTITY-0001 | Historical links and module names may still reflect EKTA-only identity | Root README updated; legacy README preserved; JARYAN/EKTA crosswalk published |
| RA-002 | Large branch inventory | 483 branches across 30+ prefixes | Stale work, duplicate implementation, difficult release traceability | Branch inventory, PR association, merge-base and last-commit audit |
| RA-003 | No protected branches reported | GitHub branches API returned protected=false for all 483, including main | Accidental direct updates/deletions and weak merge controls | Owner/admin configure ruleset; verify status checks and review requirements |
| RA-004 | Broad root ownership | 40+ top-level directories and multiple registry/catalog/data roots | Ambiguous source of truth and inconsistent contribution paths | Machine-readable topology and module contracts |
| RA-005 | Repository map is not synchronized with every current root | docs/REPOSITORY_MAP.md does not enumerate every root and later addition | Navigation drift | Generate root inventory from Git tree and validate map coverage |
| RA-006 | Atlas registry and knowledge coverage have different maturity | Atlas of Atlases says registry/federation foundation; explorer/graph/search coverage remain staged | False completeness claims | Separate content, runtime, evidence and validation maturity |
| RA-007 | External submodule content is outside parent tree | .gitmodules references GTC and 3DCAP | Parent byte census misses external payloads | Recursive submodule audit and source provenance |

## 4. Branch namespace distribution

| Prefix | Branches |
|---|---:|
| feat | 268 |
| docs | 52 |
| integration | 40 |
| fix | 22 |
| feature | 21 |
| audit | 19 |
| research | 9 |
| knowledge | 7 |
| chore | 6 |
| architecture | 4 |
| dependabot | 4 |
| workbench | 4 |
| integrate | 3 |
| project | 3 |
| data | 2 |
| orchestration | 2 |
| archive-intake | 1 |
| artwork | 1 |
| assurance | 1 |
| build | 1 |
| engineering | 1 |
| jaryan | 1 |
| jaryan-os | 1 |
| (root) | 1 |
| methodology | 1 |
| ops | 1 |
| parseh | 1 |
| refactor | 1 |
| references | 1 |
| runtime | 1 |
| security | 1 |
| test | 1 |
| work | 1 |

There are 268 feat branches, 52 docs, 40 integration, 22 fix, 21 feature and 19 audit. Simultaneous use of feat/ and feature/ is a naming inconsistency. This snapshot does not establish that these branches are stale or redundant.

## 5. Open pull requests at initial baseline

- #489 Audit: Jaryan-OS recursive byte inventory and repository graph — audit/jaryan-os-byte-inventory-2026-12-28 → main; DRAFT; updated 2026-12-27T23:25:59Z.
- #488 AI Business Harness & AI Harnesses Forge — product foundation — feat/ai-business-harness-forge → main; DRAFT; updated 2026-12-27T22:46:56Z.
- #487 feat(case-study): NEMATI PULSE production twin, atlas and manufacturing skills — feat/nemati-pulse-production-twin → main; DRAFT; updated 2026-12-27T22:45:18Z.
- #486 feat(web): add Orbit to Karaj cinematic website scenario — feat/orbit-to-karaj-cinematic-web → feat/universal-creative-production-atlas; DRAFT; updated 2026-12-27T22:03:40Z.
- #485 feat(creative): add SIGNAL / NOISE code-generated motion project — feat/signal-noise-code-film → feat/universal-creative-production-atlas; DRAFT; updated 2026-12-27T21:19:16Z.
- #484 feat(creative): NEON FRONTIER cross-media vertical slice — feat/neon-frontier-vertical-slice → main; DRAFT; updated 2026-12-27T21:11:35Z.
- #483 docs(media): add universal creative production atlas — feat/universal-creative-production-atlas → main; DRAFT; updated 2026-12-27T21:19:23Z.
- #482 docs(ai-model-lab): establish hybrid model laboratory foundation — feat/ai-model-lab-foundation → main; READY; updated 2026-12-27T07:58:25Z.

## 6. Accepted identity and architecture interpretation

The owner-approved identity is JARYAN — Engineering & Production Superfactory. Jaryan OS is the user-space operating environment and shared capability/runtime fabric; EKTA is the engineering knowledge and evidence subsystem; Universal Workbench is the experience/composition surface; Harness Factory and domain factories are production systems. The repository is not evidenced as a conventional OS source tree with a custom kernel, boot chain, device drivers and dedicated distribution build. The Jaryan-OS repository name is not proof of those capabilities.

The initial machine-readable architecture baseline registers 12 modules, 10 products, 11 artifact families and 10 release profiles. The typed graph contains 19 nodes and 22 edges. Structural reference checks against the branch tree were run and returned zero unresolved module dependencies, canonical paths, product paths or graph endpoints. Architecture registry/path/dependency/graph validation and validator unit tests passed on main after merge of PR #490. The full repository test suite and every product build matrix remain NOT RUN.

## 7. Scope limits

- Branch age and reachability are not assessed; no commit-date or merge-base scan was performed.
- No branch ref was deleted, rebased or force-pushed; PR #489 and PR #490 were merged through their pull-request workflows.
- No protection rule was changed; administrative configuration was not available.
- Full semantic duplicate detection across all branch contents is NOT RUN.
- Root path ownership is proposed in the topology manifest and requires validation against subsystem contracts.


## 8. Raw-byte verification evidence

A GitHub Actions run completed successfully for the PR 489 synthetic merge snapshot:
- Commit: a0520c78e24aed6a0797c7a2e29fcd1976bde06c
- Tree SHA: dcfceed65fedd6f3abc536352a16dbb7dd012d02
- 4,002 tracked blobs; 4,002 successful raw-byte reads; 0 read failures.
- Total blob bytes: 17,980,824.
- 2 gitlinks; 0 symlinks; 0 LFS pointers.
- 3 exact SHA-256 duplicate groups across 6 paths.
- Workflow run: https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52187918563
- Artifact SHA-256: f9b21be321cd72fa0575ee6c28ccc1e8abf63f142d4f0c806bc65807b6c55845.

This PASS applies only to the recorded pre-architecture tree. A separate raw-byte census of the final post-architecture main commit is recorded in section 11; the two snapshots must not be combined.


## 9. Branch-head equivalence

The earlier post-merge inventory observed 485 branch refs, excluding the self-generating inventory branch from its 484 rows; those rows contained 483 unique head commits. The refreshed post-PR-491 inventory observes 486 refs, excludes its self-generating branch, and records 485 branch rows / 484 unique head SHAs. It captures eight open PRs including PR #492; seven remain after this PR merges. Exactly one remaining duplicate pair points to 1791bd05293cee5123f678a78a988faa00078ae6: feat/ucm-context-runtime-v0.3-final and feat/ucm-context-runtime-v0.3-review. This is not deletion authorization. Seven PRs remain open after PRs #489, #490 and #491 were merged; the branch inventory snapshot in this PR records eight open PRs including PR #492 before its merge.


## 10. Post-merge live state — 2026-12-28

- JARYAN identity, architecture and root navigation merged to `main` in commit `ab9673f1a2f392c6e3cb411771e9f7902ef7e226` (PR #490).
- Repository byte inventory and census workflow merged to `main` in commit `b3266ffd87203381b6afdb3b1df34cf3b92f16c4` (PR #489).
- Current main tree: 4,048 tracked blobs and 477 directory entries; recursive tree not truncated.
- Architecture CI on main: PASS — run [52191175804](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52191175804).
- Raw-byte census on pre-architecture main commit: PASS — run [52191125977](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52191125977).\n- PR #491 (post-merge branch inventory and byte-census trigger) merged in commit `e8b6209be5549bfeb2b8219bf00ddf73222f5e9a`.\n- Final raw-byte census on current main: PASS — see section 11 and workflow [52191608092](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52191608092).
- GitHub repository description remains the legacy text `Actually Actionable Audit`; the connected GitHub integration does not expose repository-description editing. Root README and in-repository identity documents are corrected.
- Branch protection/ruleset activation remains BLOCKED because no repository ruleset write operation is exposed. CODEOWNERS is present but does not enforce review without a ruleset.


## 11. Final mainline raw-byte census — 2026-12-28

- Main commit: `e8b6209be5549bfeb2b8219bf00ddf73222f5e9a`.
- Git tree SHA: `4dfe3a1673436ddfb2c404462ed52bb8046c5687`.
- Recursive tree entries including directories: 4,527.
- Tracked blobs: 4,048; successful raw-byte reads: 4,048; read failures: 0.
- Tracked blob bytes: 18,754,654.
- Gitlinks: 2; symlinks: 0; Git LFS pointers: 0.
- Exact SHA-256 duplicate groups: 3 across 6 paths.
- Result: **PASS** for this exact main commit and tracked snapshot.
- Workflow: [52191608092](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52191608092).
- Artifact: `jaryan-os-byte-census-e8b6209be5549bfeb2b8219bf00ddf73222f5e9a`, 653,286 bytes, SHA-256 `c69385758eea6ab230efa13592580ec03ebb6ddfe08dd8a0c450803163a70865`.

Scope remains explicit: parent-repository tracked blobs only. The two gitlink targets, external LFS payloads (none detected as pointers), unreachable Git history objects and semantic duplicates are outside this census. The raw-byte audit does not prove that the repository contains no secrets or that all source licenses are cleared.
