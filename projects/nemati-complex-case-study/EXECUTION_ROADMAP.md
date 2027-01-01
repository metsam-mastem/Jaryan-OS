# Nematisport — Fast-Track Execution Roadmap

**Version:** 0.1.0  
**Snapshot:** 2027-01-02  
**Objective:** Maximize safe delivery throughput without duplicating active work or weakening evidence gates.

## 1. Strategy

Optimize for **shortest safe path to a working commercial vertical slice**, not maximum PR count or maximum parallel activity.

Keep the existing Next.js modular monolith. Split work into independently testable workstreams. Assign one owner per shared file/contract. Integrate frequently through small, ordered PRs. Keep consequential business transitions behind explicit authorization, audit, idempotency and rollback controls.

## 2. Critical path

```mermaid
flowchart TD
  A[Refresh main and PR baselines] --> B[Resolve shared schema and migration collisions]
  B --> C[Integrate catalogue decision and queue stack]
  C --> D[Approve a verified catalogue sample]
  D --> E[Complete quote to order conversion]
  E --> F[Inventory reservation and release]
  F --> G[Garment or print work order]
  G --> H[QC and fulfilment]
  H --> I[Browser E2E and staging acceptance]
  I --> J[Production release gates]
  K[Self-hosted deployment and recovery] --> I
  L[Identity and trusted ingress] --> I
  M[Backup and restore] --> J
```

## 3. Workstreams

### WS-00 — Repository stabilization and PR reconciliation (P0)

**Goal:** Establish one coherent, mergeable code line.

Tasks:
- Refresh default branch, PR head/base SHA, changed-file lists and workflow evidence.
- Resolve #158/#165 shared persistence collisions.
- Preserve the #158 → #160 → #161 and #140 → #141 → #142 stacks.
- Reconcile README and release files across #171 and #146/#147; #170 is merged.
- Remove duplicate or stale status claims only after evidence comparison.

Acceptance:
- All PR dependencies are explicit.
- Shared-path diffs are reviewed as a combined change.
- Every resulting exact head has passing required CI/security checks.
- No unintended deletion, migration loss or authorization regression.

### WS-01 — Self-hosted infrastructure and disaster recovery (P0)

**Goal:** Make the selected server architecture operable and recoverable.

Tasks:
- Treat #170 and #171 as integrated. The #171 host backup timer is a template and must remain disabled until host-specific validation is complete.
- Define host sizing, OS patching, SSH access, firewall, TLS, secrets and persistent volume.
- Verify direct-origin isolation and trusted ingress; close issue #83.
- Choose an encrypted off-host backup destination and least-privilege credentials.
- Define owner-approved RPO/RTO, retention and restore runbook.
- Test database plus artwork manifest consistency and a timed isolated restore.
- Keep scheduled backup templates disabled until host-specific validation is complete.

Acceptance:
- Staging topology is documented and independently tested.
- No secret is committed to Git.
- Backup integrity and isolated restore are evidenced.
- RPO/RTO and monitoring are approved.
- SQLite is not horizontally shared; PostgreSQL is used for multi-instance operation only after cutover acceptance.

### WS-02 — Catalogue truth and publication (P0)

**Goal:** Make a small, trustworthy product set purchasable.

Tasks:
- Review #158 → #160 → #161 as one catalogue-governance stack.
- Verify a small seller-confirmed sample of products and variants.
- Capture price/currency policy, stock source, image provenance and rights evidence.
- Enforce four separate decisions: commercial, inventory, media rights and catalogue.
- Verify publication cannot be reached through queue state alone or unverified evidence references.
- Add safe publish/unpublish and immutable audit events.

Acceptance:
- Each live product has an owner, current price policy, variants, stock evidence and media rights.
- Publication is transactionally gated and auditable.
- Source-only and synthetic records remain non-purchasable.

### WS-03 — Customer operations and commerce lifecycle (P0/P1)

**Goal:** Complete a traceable customer-to-order flow.

Tasks:
- Reuse the merged #153 quotation and authorization foundation.
- Verify quote revision, expiry, customer-only acceptance/rejection and idempotency.
- Implement conversion from accepted quote/request into immutable order snapshot.
- Implement inventory reservation, expiry, cancellation and release as one state machine.
- Keep payment disabled until provider signatures, replay defense, settlement reconciliation and refunds are tested.

Acceptance:
- Customer cannot accept another customer's quote.
- Duplicate requests are idempotent and payload mismatches are rejected.
- Order and stock transitions are atomic, audited and concurrency-tested.
- No paid-order claim occurs without verified settlement.

### WS-04 — Print and artwork operations (P1)

**Goal:** Complete a safe artwork-to-print vertical slice.

Tasks:
- Use the merged #164 print brief and review #165 artwork metadata/quarantine contract.
- Qualify private durable storage (#166).
- Add authenticated upload intent/completion and checksum/ownership/quotas (#167).
- Add isolated scanning, format normalization and human prepress review (#168).
- Connect immutable approved asset versions to print jobs.
- Add proof approval, estimate, job ticket, print route, finishing, QC and delivery.

Acceptance:
- Unsupported file types are rejected.
- Unscanned, unnormalized or unapproved assets cannot be served or sent to production.
- Asset ownership, checksums and review history are auditable.
- No public file serving is enabled by accident.

### WS-05 — Garment manufacturing (P1)

**Goal:** Model real production without prematurely building a full ERP.

Tasks:
- Define style/SKU, size-colour variants, BOM and material lots.
- Define operation routing and work-order state transitions.
- Track planned/actual quantities, WIP, scrap, rework and subcontracting.
- Add QC checkpoints and final dispatch evidence.
- Reuse ERPNext and Carbon as domain references only after exact license and API evaluation.

Acceptance:
- One garment work order can be traced from approved quote through materials, operations, QC and dispatch.
- Inventory consumption and WIP quantities reconcile.
- No unsupported supplier, capacity or lead-time assumptions enter customer quotes.

### WS-06 — Identity, reliability and client delivery (P0/P1)

Tasks:
- Close live OIDC, MFA/step-up and account recovery.
- Close trusted ingress, origin isolation and shared rate limits.
- Add browser E2E for Persian and English critical journeys.
- Test accessibility, keyboard, touch, loading/error/empty states and responsive breakpoints.
- Treat #146/#147 as packaging and health-check foundations until authenticated client flows, signing and real-device tests pass.
- Complete observability, incident response, backup and rollback.

## 4. Parallel execution plan

Parallelize only work with separate file ownership and stable contracts:

| Lane | Owner profile | Allowed focus | Shared-file restriction |
|---|---|---|---|
| A | Integration lead | PR graph, main baseline, merge-tree review | Sole owner of migration workflow files during reconciliation |
| B | Catalogue engineer | Candidate verification and approval fixtures | No concurrent edits to `lib/local-db.mjs` until lane A assigns ownership |
| C | Print engineer | Print-domain validation, proof and job lifecycle design | Avoid artwork persistence files owned by lane D |
| D | Artwork/security engineer | Private storage, upload threat model and scan contract | One owner for asset schema/migrations |
| E | Manufacturing analyst | BOM, routing, WIP and QC domain contracts | Documentation/fixtures only until data contracts are approved |
| F | QA engineer | Browser E2E plan and RTL/LTR test matrix | Do not modify shared package/CI files without integration approval |
| G | Platform engineer | VPS, ingress, backup and restore runbooks | Work on #171 host templates against the merged #170 architecture; no production activation |

## 5. Suggested first commercial demonstration

### Journey A — custom sportswear

1. Customer submits a structured garment brief.
2. Staff verifies the request and issues a versioned quotation.
3. Customer accepts the quote.
4. System creates an immutable order snapshot.
5. Materials are reserved with expiry and release rules.
6. Production work order is issued with BOM and routing.
7. QC records pass/rework.
8. Delivery and customer completion are recorded.

### Journey B — custom print

1. Customer submits a print brief.
2. Artwork is uploaded to private quarantine.
3. Scanner and normalizer report results.
4. Human prepress reviewer approves a specific asset version.
5. Staff issues a print estimate and proof.
6. Customer approves the proof.
7. Print job is routed through production and finishing.
8. QC and delivery are recorded.

## 6. Acceleration techniques

- **Vertical slices:** complete one real workflow end-to-end before expanding breadth.
- **Contract-first:** freeze API, schema, event and status contracts before parallel implementation.
- **TDD/TEIR:** test, evaluate, identify deviation, correct, retest and re-evaluate.
- **Change collision map:** assign one owner per shared file and merge chain.
- **Disposable migration rehearsal:** use synthetic fixtures and isolated targets only.
- **OSS reuse:** prefer patterns and isolated tools; do not bulk-import ERP/commerce platforms.
- **Evidence automation:** publish test result, exact SHA, workflow URL, migration version and acceptance state per PR.
- **Feature gates:** keep payment, publication, upload serving and production activation disabled until their own gates pass.

## 7. Progress model

Track four independent measures:

1. **Implementation:** accepted code/doc artifacts exist.
2. **Verification:** exact-head tests and reviews pass.
3. **Operational readiness:** deployment, identity, backup, monitoring and recovery pass.
4. **Commercial readiness:** real catalogue, quote/order, payment, production and legal gates pass.

No percentage is assigned in this initial case study because the complete weighted acceptance model has not yet been agreed. A future dashboard should calculate each track from explicit milestone states and evidence links.

## 8. Immediate next actions

1. Refresh Nematisport `main` and all open PR base/head SHAs.
2. Inspect combined patches for #158, #160, #161 and #165.
3. Produce a safe migration-order plan and exact conflict-resolution proposal.
4. Reconcile #171 and #146/#147 against the already-merged #170 self-hosted architecture.
5. Review the current #115 control issue against the live PR inventory.
6. Add the first catalogue/print E2E acceptance fixtures only after shared schema ownership is settled.
