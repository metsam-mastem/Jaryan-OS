# Git Branch Architecture and Lifecycle

Snapshot date: 2026-12-28
Current live branch snapshot: 484 refs / 483 unique head commits
Protected branches: 0 reported by GitHub API
Open pull requests: 9
Current inventory: [JSON](branch-inventory-current-2026-12-28.json) · [CSV](branch-inventory-current-2026-12-28.csv) · [Topology graph JSON](branch-topology-current-2026-12-28.json) · [Namespace graph Mermaid](branch-topology-current-2026-12-28.mmd)

## 1. Findings

The earlier committed inventory contains 483 branch records. The refreshed five-page live snapshot contains 484 refs and 483 unique head commits. GitHub reports protected=false for all 484, including main and this architecture branch. This is a high-priority repository governance deviation. Administrative ruleset configuration was not changed.

Namespace distribution is included in branch-inventory-2026-12-28.json and CSV. Prefix duplication exists: feat/ (268) and feature/ (21) are both used. A branch name alone does not establish whether the branch is active, merged, stale or safe to remove.

## 2. Canonical branch model

| Namespace | Purpose | Lifecycle |
|---|---|---|
| main | Stable integration baseline | Long-lived; protected |
| feat/<scope>-<slug> | New capability or feature | Short-lived; PR required |
| fix/<scope>-<slug> | Defect correction | Short-lived; PR required |
| docs/<scope>-<slug> | Documentation and knowledge changes | Short-lived; PR required |
| audit/<scope>-<date> | Reproducible audit and evidence work | Short-lived; evidence retained |
| refactor/<scope>-<slug> | Internal structure without behavior change | Short-lived; regression tests |
| integration/<scope>-<slug> | Multi-module integration | Short-lived; contract and integration tests |
| release/<semver> | Release stabilization, only when needed | Time-bounded; release policy |
| hotfix/<scope>-<slug> | Urgent production correction | Short-lived; expedited review with retrospective |

New branches use one prefix vocabulary. Do not create new feature/ branches; use feat/. Existing names are preserved until individually reconciled.

## 3. Branch lifecycle

CREATED → ACTIVE → PR_OPEN → REVIEWED → MERGED → RETIRED

Alternative terminal states: SUPERSEDED, CLOSED_UNMERGED, BLOCKED.

A branch is eligible for retirement only after checking:
- open PR references and target base;
- commits unique to the branch;
- merge-base and ancestry against main;
- whether commits are reachable from another branch/tag;
- artifact/release references;
- unresolved workstream and owner status.

No automated deletion based only on age, prefix or duplicate-looking names.

## 4. Required main ruleset

Repository administrator should configure a ruleset for main:
- block force pushes and branch deletion;
- require pull requests;
- require at least one approval where practical;
- require relevant CI checks (lint, unit tests, schema validation, link/path checks, security scanning);
- dismiss stale approvals after material updates;
- require conversation resolution;
- require linear history if compatible with the selected merge strategy;
- include administrators unless an explicit emergency bypass is needed.

Add .github/CODEOWNERS with valid write-enabled owners only. GitHub code-owner review is only effective when CODEOWNERS is on the base branch and the ruleset requires it. Do not invent team/user handles. See https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-code-owners.

## 5. Branch reconciliation batches

1. Snapshot branch and PR references.
2. Associate branch heads with open/closed PRs.
3. Calculate merge-base and ahead/behind commit counts.
4. Identify exact duplicate head SHAs and ancestry-equivalent branches.
5. Identify merged and unreachable branches.
6. Produce a per-branch disposition with evidence.
7. Request review for ambiguous branches.
8. Delete only branches explicitly classified as safe and covered by an approved cleanup operation.

## 6. Current open PR snapshot

- #490: architecture/repository-structure-governance-2026-12-28 → main — DRAFT — Architecture: repository structure, branch governance and knowledge atlas model.
- #489: audit/jaryan-os-byte-inventory-2026-12-28 → main — DRAFT — Audit: Jaryan-OS recursive byte inventory and repository graph
- #488: feat/ai-business-harness-forge → main — DRAFT — AI Business Harness & AI Harnesses Forge — product foundation
- #487: feat/nemati-pulse-production-twin → main — DRAFT — feat(case-study): NEMATI PULSE production twin, atlas and manufacturing skills
- #486: feat/orbit-to-karaj-cinematic-web → feat/universal-creative-production-atlas — DRAFT — feat(web): add Orbit to Karaj cinematic website scenario
- #485: feat/signal-noise-code-film → feat/universal-creative-production-atlas — DRAFT — feat(creative): add SIGNAL / NOISE code-generated motion project
- #484: feat/neon-frontier-vertical-slice → main — DRAFT — feat(creative): NEON FRONTIER cross-media vertical slice
- #483: feat/universal-creative-production-atlas → main — DRAFT — docs(media): add universal creative production atlas
- #482: feat/ai-model-lab-foundation → main — READY — docs(ai-model-lab): establish hybrid model laboratory foundation

## 7. Current execution status

- Branch listing across 483 records: PASS.
- Protected branch count observation: PASS (0 protected in API response).
- Open PR listing: PASS (8).
- Last commit age for all branches: NOT RUN.
- Merge-base/ahead-behind analysis: NOT RUN.
- Duplicate commit/patch equivalence analysis: NOT RUN.
- Branch deletion or bulk merge: NOT RUN.
- Main ruleset change: BLOCKED (administrative write interface unavailable).


## 8. Exact branch-head equivalence

The latest recount shows 484 branch refs but 483 unique head commit SHAs. One exact duplicate-head pair exists:
- feat/ucm-context-runtime-v0.3-final
- feat/ucm-context-runtime-v0.3-review

Both point to commit 1791bd05293cee5123f678a78a988faa00078ae6. This is stronger than a name-based similarity signal but still does not establish that either ref is safe to delete. Preserve both until open/closed PR references, release references, unique commits and owner intent are checked. See branch-head-equivalence-2026-12-28.json.

The current open PR count is 9, including PR #490. The CSV/JSON branch snapshot records the earlier state of 483 refs and 8 open PRs, before this architecture branch and PR were created.


## 9. Current live snapshot — 2026-12-28

- Branch refs: 484.
- Unique head commit SHAs: 483.
- Protected branches: 0 reported.
- Open pull requests: 9.
- Exact duplicate head groups: 1 — `feat/ucm-context-runtime-v0.3-final` and `feat/ucm-context-runtime-v0.3-review` share `1791bd05293cee5123f678a78a988faa00078ae6`.
- Prefix inconsistency: `feat/` has 268 branches while legacy `feature/` has 21. New work uses `feat/`; existing refs are preserved pending PR/ancestry analysis.
- PR association coverage: all open PRs plus the latest 100 all-state PR records were checked. No match in this sample is not proof that a branch has no PR history.
- Branches have not been deleted, rebased or force-pushed by this audit.
