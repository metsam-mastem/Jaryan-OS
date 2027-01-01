# Nemati Complex Case Study — Status

**Snapshot:** 2027-01-02 (source snapshot plus JARYAN PR #500 integration check)  
**Version:** 0.1.1  
**Source repository:** `metsam-mastem/Nematisport-`  
**Latest repository commit observed:** `8e624762da03c55ee3e53775738b860d2d58b81f` (records #171 integration)  
**JARYAN branch:** `case-study/nemati-complex-audit-2027-01-02`

## Evidence board

| Work item | Status | Evidence / limitation |
|---|---|---|
| Source repository identity and access | PASS | GitHub repository metadata inspected |
| Recursive source tree inventory | PASS | 483 entries; API response reported `truncated=false` |
| Stack and package scripts | PASS | README, AGENTS.md and package.json inspected |
| Product scope and major domains | RESEARCHED | Storefront, catalogue, customer operations, quotation, production/print, AI support and admin foundations identified |
| Current open PR inventory | PASS | 10 open PRs returned by refreshed GitHub search; #171 has since merged |
| Exact-head GitHub Actions evidence | PASS | Workflow runs inspected for all 13 PR heads in the pre-merge snapshot; PR #164 and #170 have since merged |
| File-overlap analysis | PASS | Changed filenames retrieved for all 13 PRs in the pre-merge snapshot; shared-path risks remain relevant to open PRs |
| Mergeability risk | BLOCKED | GitHub reports `mergeable=false` for PRs #158, #156, #146, #163 and #165 |
| Full source-code audit | NOT RUN | All 415 paths and runtime behaviors have not been inspected |
| Full browser/device E2E | NOT RUN | No complete browser/device acceptance evidence was established in this audit |
| Production topology and server provisioning | NOT RUN | Self-hosted target is integrated; no target server is assumed provisioned |
| Live database migration/cutover | NOT RUN | PostgreSQL runtime/schema work exists; live SQLite data migration and route cutover remain separate gates |
| JARYAN case-study deposit | IMPLEMENTED | 10 case-study documentation paths; dedicated Markdown-link validator and PR workflow added; exact-head workflow PASS |

## Verified repository snapshot

- Default branch: `main`.
- Latest repository commit observed: `8e624762da03c55ee3e53775738b860d2d58b81f`; its diff records PR #171 as merged.
- Source tree: 483 entries, non-truncated at the refreshed inspection snapshot.
- Open PRs: 10 (latest search).
- PR #170 — self-hosted deployment decision: merged at `e9536ac79b0d5b5973fdaf38fbd7c5a2800901a0`.
- PR #171 — Caddy and host backup templates: merged at `6808827934a87f8f321d87119f9db7b7ad3c24fb`; exact-head CI/Security passed, post-merge workflow evidence not confirmed.
- PR #164 — print-job intake/prepress readiness: merged at `c17f2c721e8fcdfe2a5c37e248b55e427ea8c3d7`.
- PR #153 — commercial operations and quotation lifecycle: merged at `f429527aa725cbe6c7b30a04e1593142b9883533`.
- PR #151 and #150 are merged. PR #140 is merged and is the parent work for the migration rehearsal chain.

## Control-record drift

Nematisport issue #115 was last updated before PR #164 and #170 merged. It still lists both as open Draft PRs. Its control text is stale against the live PR state. Refresh issue #115 before using it as the sole operational board.

PR #171 is merged. PR #158, #156, #146, #163 and #165 reported `mergeable=false` in the earlier source snapshot; refresh each PR before action.\n\n### JARYAN case-study PR #500 (2027-01-02 recheck)\n\n- State: open Draft; head `dfb4477a526a92981265b9bebd08ed9b6cfe5d5e`.\n- Base: `main@e1590e61f3a0dfd7a5208d456315bc81f8c02d06`; compare reports `ahead_by=29`, `behind_by=0`, with the merge base equal to current `main`.\n- GitHub PR API reports `mergeable=true`, `mergeable_state=clean`. The earlier `mergeable=false` observation is no longer current.\n- Before adding a scoped workflow, the exact-head check-runs and Actions workflow runs returned zero; commit statuses had no entries. Existing JARYAN workflows did not include `projects/nemati-complex-case-study/**` in their path filters.\n- Added `tools/validate_case_study_docs.py` and `.github/workflows/nemati-case-study-docs.yml`. The new workflow is scoped to the case-study docs and validator and runs on PR/push path changes.\n- Exact-head GitHub Actions run `53208097373` completed with `success` on `a94c05b5a7f416de449515b551ac35a66270b3d1`; the `case-study-docs` job and link-validation step both passed. [Run evidence](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/53208097373).\n- Keep Draft until JARYAN validators and review are run; do not infer CI success from a clean mergeability result.

## Source PR stack — current-main recheck (2027-01-02)\n\nCurrent Nematisport `main`: `4591aeea69c5d6b4fa38f4801e5caa02887aeac1`. PRs #158/#160/#161 are 12 commits behind this main; #165 is 8 commits behind. Historical exact-head CI, PostgreSQL integration and Security runs all returned success, but those runs do not validate the current combined tree. Current baseline has 3 migrations and 18 indexes; combining the three feature migrations implies 6 migrations and 24 indexes, subject to final-tree verification. Shared changed paths include the PostgreSQL workflow, local DB schema/tests, migration preflight and PostgreSQL schema test. See `PATCH_LEVEL_INTEGRATION_FINDINGS.md` for the detailed arithmetic and safe integration sequence.\n\n## Release blockers retained

1. Trusted ingress, direct-origin isolation and distributed rate limiting (Nematisport issue #83).
2. Live OIDC provider qualification, MFA/step-up and recovery evidence (Remediation SEC-03).
3. Seller-confirmed product, variant, price, inventory and media-rights evidence.
4. Database rehearsal, row-level reconciliation, approved cutover and rollback.
5. Backup and restore drill with owner-approved RPO/RTO and off-host protection (issue #172).
6. Payment callback signatures, replay defense, settlement reconciliation and refunds.
7. Garment and print production traceability, QC and subcontracting.
8. Browser E2E, accessibility, RTL/LTR device acceptance and performance baseline.
9. Jurisdiction-specific customer policies and legal approval.

## Progress reporting rule

Do not publish one overall completion percentage from the number of files, PRs or tests. Maintain separate implementation, verification, operational-readiness and commercial-readiness measures. Each measure needs weighted gates and linked evidence. Until the weights and complete acceptance inventory are agreed, overall product completion is **NOT RUN**.
