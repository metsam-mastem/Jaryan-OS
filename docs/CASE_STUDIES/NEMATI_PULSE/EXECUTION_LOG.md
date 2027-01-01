# Execution Ledger

## 2026-12-28 — Baseline
- Inspected Nematisport README, AGENTS.md, tree and open PRs.
- Confirmed scope: Persian-first commerce and operations for sports/combat apparel, custom production and commercial printing.
- Open PR #144 adds an interactive customer order/consultation studio; other open PRs include project progress and PostgreSQL rehearsal.
- Decision: keep Nematisport read-only; implement complementary production routing/quality twin in Jaryan OS.
- Jaryan branch: `feat/nemati-pulse-production-twin`, based on main `0234cc1ec6ddeffc995e91e15952305893ec5d8b`.
- Created local prototype, atlas, workflows, skills, data model, research, ADR, risk and acceptance docs.
- Browser runtime and device QA NOT RUN.
- Unknowns: actual machines, material stock, suppliers, recipes, operators, process capability, acceptance limits and capacity.

## 2026-12-28 — Automated check correction
- First GitHub Actions attempts failed at the synthetic fixture JSON parse step because the referenced fixture was absent from the first source commit.
- Added `projects/nemati-pulse/data/demo-order.json` in commit `2264286e26df07a6186d615ca0ef388d1774a272`.
- Earlier failed runs reference the pre-fixture commit; a successful run against the corrected head has not yet been observed.
- Node route-engine tests and syntax checks passed in those earlier attempts; fixture check failed. Current head validation remains PENDING.

## 2026-12-28 — CI verification
- Corrected-head workflow run: [52179648797](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52179648797) — SUCCESS.
- Passed: `npm test`, `node --check app.js`, `node --check route-engine.mjs`, and synthetic demo JSON parse.
- Browser visual QA, mobile/device QA and domain expert review remain NOT RUN/BLOCKED.


## 2026-12-28 — Factory Engine phase 2
- Added BOM requirement arithmetic with explicit allowance and unknown-stock status.
- Added operation dependency ordering with missing-dependency and cycle detection.
- Added evidence-gated work-center capability and availability checks.
- Added planning snapshot with explicit blockers and non-release constraints.
- Added unit tests and factory engine/data contract documentation.
- No real Nemati machine, stock, supplier, operator, price or capacity data was imported; Nematisport remains read-only.
- Current branch head at phase start: `28d63a399f433f9a2649011e7e87dc73dc6d6ae1`. New commits trigger the existing GitHub Actions workflow; verification pending.
