# Nematisport — Repository and Architecture Audit

**Audit date:** 2027-01-02  
**Source baseline:** `main@e9536ac79b0d5b5973fdaf38fbd7c5a2800901a0` (latest main commit inspected on 2027-01-02)  
**Method:** GitHub metadata, recursive tree, README, agent contract, package manifest, project roadmap, remediation register, PR changed-file lists, PR descriptions and exact-head workflow runs.

## 1. Executive finding

Nematisport is not a greenfield storefront. It is an evolving modular commerce and operations application. The fastest safe route is to preserve its current Next.js application and domain contracts, then close the highest-risk integration gaps in dependency order. A wholesale replacement with an ERP or commerce framework would introduce migration, identity, data and workflow costs without evidence that it is necessary.

## 2. Observed baseline

| Area | Observed state | Qualification |
|---|---|---|
| Web stack | Next.js 15.5.7, React 19.1.1, TypeScript | Confirmed in package.json |
| Runtime | Node.js 22 CI/container target | Confirmed in CI workflow |
| UI | Persian-first, bilingual RTL/LTR | Confirmed in product documentation and application scope |
| Persistence | SQLite adapter and PostgreSQL runtime/schema | SQLite is current single-instance persistence profile; PostgreSQL business-route cutover is not established |
| Identity | OIDC-oriented session and scoped RBAC foundation | Live provider, MFA, step-up and recovery qualification remain incomplete |
| Catalogue | Source provenance, review and approval foundations | Imported source content is not proof of current price, stock or rights |
| Checkout | Purchase-request intake | Not equivalent to confirmed order, stock reservation or payment |
| AI | Domain-specific AI receptionist merged | Production model/provider and knowledge-governance qualification remain separate gates |
| Deployment | Self-hosted Linux VPS target integrated by PR #170; Caddy and host backup templates merged by PR #171 | No server provisioning is evidenced |
| Clients | Android and Windows native foundations in PRs #146/#147 | PR #147 describes a health-probe vertical slice; authenticated workflows are gated |

## 3. Product domains

1. **Storefront and customer experience:** product discovery, collections, detail pages, language routes and responsive UI.
2. **Catalogue governance:** source intake, provenance, review queue, commercial/inventory/media-rights/catalog decisions and publication gate.
3. **Customer operations:** enquiry intake, customer support, AI receptionist, quotation issue/revision and customer-only acceptance.
4. **Commerce core:** purchase requests, orders, idempotency, inventory reservation, expiry, cancellation and release.
5. **Garment production:** product engineering, SKU/variants, BOM, material lots, work orders, routing, WIP, QC, subcontracting and dispatch.
6. **Print operations:** print brief, artwork intake, preflight, proof, estimate, job ticket, production route, finishing, QC and delivery.
7. **Finance and fulfilment:** integer monetary arithmetic, journal, payment lifecycle, settlement, refunds, shipping and returns.
8. **Platform operations:** identity, RBAC, audit, persistence, deployment, backup/restore, observability and release.
9. **Analytics and AI:** operational reports, approved knowledge retrieval, support routing and human escalation.

Keep garment MES and print MIS as bounded contexts. They may share customer, quotation, order, inventory and audit contracts without being forced into one production state machine.

## 4. Key architecture and documentation deviations

### 4.1 Deployment decision and operational follow-through

- PR #170 has now merged; current main commit `e9536ac79b0d5b5973fdaf38fbd7c5a2800901a0` records the owner-controlled Linux VPS decision, Docker Compose, Caddy, persistent host storage and off-host backups.
- The current main README now reflects the self-hosted target.
- PR #171 added Caddy and systemd backup templates and is now merged at `6808827934a87f8f321d87119f9db7b7ad3c24fb`. Its exact-head CI and Security checks passed before merge; post-merge workflow evidence remains unconfirmed. The systemd backup timer is a template and is not evidence that a host timer was installed or activated.
- No VPS provisioning, DNS cutover, backup timer installation or production deployment is claimed.

### 4.2 SQLite/PostgreSQL boundary

PostgreSQL runtime, pool, migrations and schema integration have passed their reported PR checks. This does not prove that the active customer/admin routes use PostgreSQL or that real SQLite data has been migrated. Keep SQLite single-host and single-instance until rehearsal, reconciliation, restore and cutover gates pass.

### 4.3 Catalogue source truth

Telegram and other imported content are provenance evidence, not current commercial truth. A candidate must have independently supported product identity, variants, price policy, stock state and media rights before publication or purchase eligibility.

### 4.4 Artwork safety boundary

PR #165 creates metadata and quarantine contracts only. It explicitly does not enable upload, download, preview or public file serving. A durable private storage provider, upload grants, scanning, normalization and human approval remain follow-up work.

### 4.5 Native client maturity

PR #147 adds Android Kotlin/Jetpack Compose and Windows WPF foundations. Its first vertical slice checks server health. Native public-client OIDC/PKCE, bearer token validation, refresh rotation/revocation, signing and physical-device acceptance remain gates.

## 5. Collision and dependency findings

Changed-file lists were retrieved for all 13 PRs in the pre-merge snapshot. PR #164 and #170 have since merged; the shared-path collision register below is retained for the remaining open PRs where those overlaps still apply. Repeated paths include:

- `.github/workflows/postgres-integration.yml`: PRs #158, #161, #165.
- `lib/local-db.mjs`: PRs #158, #161, #165.
- `scripts/migration-preflight.py`: PRs #158, #161, #165.
- `scripts/test-postgres-schema.mjs`: PRs #158, #161, #165.
- `lib/local-db.test.mjs`: PRs #158 and #165.
- `app/admin/catalog/page.tsx`: PRs #158 and #161.
- `README.md`: PRs #170 and #147.
- `.github/workflows/release-delivery.yml` and `docs/RELEASE-ENGINEERING.md`: PRs #146 and #147.

The earlier source snapshot reported `mergeable=false` for PR #158, #156, #146 and #171; PR #171 has since merged. PR #165 also reported `mergeable=false` at that inspection. These are time-sensitive mergeability observations, not fully diagnosed conflict reports. Refresh each open PR's live state, merge base and combined diff before any integration; do not force merge or guess at a conflict resolution.

## 6. Verification evidence

GitHub Actions workflow runs associated with the inspected PR head commits returned completed/success for the following PRs (these exact-head results do not replace a new run after rebase or conflict resolution):

- #171: CI, Security analysis (exact-head checks passed before its subsequent merge; post-merge workflow evidence not confirmed).
- #170: CI, Security analysis; PR has since merged into main.
- #165: CI, PostgreSQL integration, Security analysis.
- #164: CI, Security analysis.
- #161: CI, PostgreSQL integration, Security analysis.
- #160: CI, PostgreSQL integration, Security analysis.
- #158: CI, PostgreSQL integration, Security analysis.
- #156: CI, Security analysis.
- #147: CI, Native client CI, Security analysis.
- #146: CI, Security analysis.
- #142: CI, Security analysis.
- #141: CI, PostgreSQL integration, Security analysis.

PR #163 had no pull_request workflow run returned at inspection. These are PR-head workflow results, not proof that the combined future merge tree passes.

The commit status API also showed Vercel failure statuses on many PR heads, while a Vercel deployment status was successful on some. Treat those deployment statuses separately from GitHub Actions CI; do not label them application CI failures or successes without inspecting the corresponding deployment details.

## 7. Recommended architecture direction

```text
Next.js storefront / admin / customer portal
                 |
       Existing domain API contracts
                 |
 Identity + RBAC + audit + idempotency
                 |
       PostgreSQL system of record
          /         |          \
     Commerce   Production   Support/AI
     catalog    Garment MES  Knowledge/tickets
     quotes     Print MIS    Consent/reporting
     orders     QC/WIP
          \         |          /
       Async jobs / event outbox
                 |
   Private media + artwork + delivery artifacts
```

This is a target architecture, not a statement that all services are already implemented. Start with a modular monolith and split workers/services only when workload, security, lifecycle or scale evidence justifies it.

## 8. Source and reuse policy

Use external projects as references or isolated services first. Before adopting code, record immutable upstream revision, exact file paths, SPDX license, notices, dependencies, security posture, compatibility tests, local patches and upgrade/removal plan. No external repository source was copied in this audit.
