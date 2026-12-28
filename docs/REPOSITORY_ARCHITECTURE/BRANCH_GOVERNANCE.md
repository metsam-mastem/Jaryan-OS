# Git Branch Architecture and Lifecycle

Snapshot date: 2026-12-28
Live snapshot at capture: 486 observed refs; 485 inventory rows (snapshot branch excluded) / 484 unique head commits
Protected branches: 0 reported by GitHub API
Open pull requests at capture: 8 (7 after PR #492 merges)
Current inventory: [JSON](branch-inventory-current-2026-12-28.json) · [CSV](branch-inventory-current-2026-12-28.csv) · [Topology graph JSON](branch-topology-current-2026-12-28.json) · [Namespace graph Mermaid](branch-topology-current-2026-12-28.mmd)

## 1. Findings

The refreshed five-page live snapshot observed 485 refs. The committed inventory contains 484 rows because the branch generating this inventory is excluded to avoid a self-referential moving head. Those 484 rows contain 483 unique head SHAs. GitHub reports protected=false for all 485 observed refs, including main. This is a high-priority repository governance deviation. Administrative ruleset configuration was not changed.

Namespace distribution is included in branch-inventory-current-2026-12-28.json and CSV. Prefix duplication exists: feat/ (268) and feature/ (21) are both used. A branch name alone does not establish whether the branch is active, merged, stale or safe to remove.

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

## 6. Open PR snapshot at inventory capture — 2026-12-28

- #492: `docs/postmerge-jaryan-state-2026-12-28` → `main` — DRAFT — JARYAN product boundaries and final audit evidence.
- #488: `feat/ai-business-harness-forge` → `main` — DRAFT — AI Business Harness & AI Harnesses Forge.
- #487: `feat/nemati-pulse-production-twin` → `main` — DRAFT — NEMATI PULSE production twin.
- #486: `feat/orbit-to-karaj-cinematic-web` → `feat/universal-creative-production-atlas` — DRAFT.
- #485: `feat/signal-noise-code-film` → `feat/universal-creative-production-atlas` — DRAFT.
- #484: `feat/neon-frontier-vertical-slice` → `main` — DRAFT.
- #483: `feat/universal-creative-production-atlas` → `main` — DRAFT.
- #482: `feat/ai-model-lab-foundation` → `main` — READY.

PRs #489 (byte inventory), #490 (JARYAN architecture) and #491 (branch topology / census trigger) are MERGED. The inventory JSON records the eight-PR state at capture; after PR #492 merges, seven PRs remain open.

## 7. Current execution status

- Five-page branch listing: PASS (486 observed refs).
- Branch inventory export: PASS (485 rows; self-generating branch excluded).
- Unique head-SHA grouping: PASS (484 unique heads; one remaining duplicate pair).
- Protected branch count observation: PASS (0 protected refs reported).
- Open PR listing at capture: PASS (8).
- Architecture registry/path/dependency/graph validation: PASS (main CI).
- Architecture validator unit tests: PASS (main CI).
- Mainline raw-byte census: PASS (exact current main commit recorded in CURRENT_STATE.md).
- Last commit age for all branches: NOT RUN.
- Merge-base/ahead-behind and patch-equivalence analysis: NOT RUN.
- Branch deletion or bulk merge: NOT RUN.
- Main ruleset change: BLOCKED (GitHub branch-ruleset write operation is not exposed by the connected repository interface).

## 8. Exact branch-head equivalence

One exact duplicate-head pair remains in the inventory:
- `feat/ucm-context-runtime-v0.3-final`
- `feat/ucm-context-runtime-v0.3-review`

Both point to `1791bd05293cee5123f678a78a988faa00078ae6`. This is an exact commit-equivalence signal, not deletion authorization. Preserve both until open/closed PR references, release references, unique commits and owner intent are checked. The inventory excludes only the self-generating snapshot branch; no other branch is omitted from its 485 records.

## 9. Live branch snapshot at capture — 2026-12-28

- Observed branch refs: 486.
- Inventory branch rows: 485 (the branch generating the inventory is excluded).
- Unique head commit SHAs in inventory: 484.
- Protected branches: 0 reported.
- Open pull requests at capture: 8 (7 after PR #492 merges).
- Exact duplicate head groups in inventory: 1.
- Prefix inconsistencies: `feat/` has 268 vs legacy `feature/` 21; `integration/` has 40 vs legacy `integrate/` 3. New work uses `feat/` and `integration/`; existing refs are preserved pending PR/ancestry analysis.
- PR association coverage: all open PRs plus the latest 100 all-state PR records were checked. No match in this sample is not proof that a branch has no PR history.
- No branches were deleted, rebased or force-pushed.
