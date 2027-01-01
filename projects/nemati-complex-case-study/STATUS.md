# Nemati Complex Case Study — Status

**Snapshot:** 2027-01-02  
**Version:** 0.1.0  
**Source repository:** `metsam-mastem/Nematisport-`  
**JARYAN branch:** `case-study/nemati-complex-audit-2027-01-02`

## Evidence board

| Work item | Status | Evidence / limitation |
|---|---|---|
| Source repository identity and access | PASS | GitHub repository metadata inspected; public repository and read/write permissions visible to the connected GitHub integration |
| Recursive source tree inventory | PASS | 415 entries; API response reported `truncated=false` |
| Stack and package scripts | PASS | README, AGENTS.md and package.json inspected |
| Product scope and major domains | RESEARCHED | Storefront, catalogue, customer operations, quotation, production/print, AI support and admin foundations identified |
| Active PR inventory | PASS | 13 open PRs returned by GitHub PR search on 2027-01-02 |
| Exact-head GitHub Actions evidence | PASS | Workflow runs inspected for all 13 open PR heads; see PR matrix |
| File-overlap analysis | PASS | Changed filenames retrieved for all 13 PRs and repeated paths identified |
| Mergeability risk | BLOCKED | GitHub reports `mergeable=false` for PR #158 and #165; shared-file collision review is required |
| Full source-code audit | NOT RUN | All 415 paths and runtime behaviors have not been inspected |
| Full browser/device E2E | NOT RUN | No complete browser/device acceptance evidence was established in this audit |
| Production topology and server provisioning | NOT RUN | Self-hosted target is documented in PR #170/#171; no target server is assumed provisioned |
| Live database migration/cutover | NOT RUN | PostgreSQL runtime/schema work exists; live SQLite data migration and route cutover remain separate gates |
| JARYAN case-study deposit | IMPLEMENTED | Initial case-study documents added on a dedicated branch; PR and CI pending |

## Verified repository snapshot

- Default branch: `main`.
- Baseline referenced by current active PR descriptions: `9c226d73dd1b1b4b93039fbbcab14061fa00dc56`.
- Source tree: 415 entries, non-truncated at inspection.
- Open PRs: 13.
- Important correction to earlier preliminary report: the current PR search returned 13 open PRs, not 14.
- PR #153 is now merged; it must not be listed as active work. Its merge commit is `f429527aa725cbe6c7b30a04e1593142b9883533`.
- PR #151 and #150 are also merged. PR #140 is merged and is the parent work for the migration rehearsal chain.

## Release blockers retained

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
