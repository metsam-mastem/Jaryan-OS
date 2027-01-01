# Nematisport — Focused Code-Path Audit

**Snapshot:** 2027-01-02  
**Source main:** `e9536ac79b0d5b5973fdaf38fbd7c5a2800901a0`  
**Scope:** Selected high-risk API and domain paths; not a full security audit or complete source review.

## 1. Executive summary

The inspected paths confirm that the application deliberately separates purchase requests from stock-reserving orders and keeps external payment disabled. The most important architectural gap is persistence: PostgreSQL runtime and a read-only catalogue adapter exist, but key identity, inquiry, checkout, quotation, manager and AI receptionist paths still call SQLite-backed stores directly. This supports the documented conclusion that PostgreSQL business-route cutover is not complete.

## 2. Findings

### F-01 — Business persistence is still SQLite-centred

**Status:** VERIFIED  
**Priority:** P0 release architecture gate

Evidence:
- `app/api/checkout/requests/route.ts` imports `createCartCheckoutRequest` and `consumeRateLimit` from `lib/local-db.mjs`.
- `app/api/inquiries/route.ts` writes through `saveOrderInquiry` in `lib/local-db.mjs`.
- `lib/quotation-store.mjs` opens the local database directly for quotation creation and customer decisions.
- `lib/identity-server.ts` resolves sessions through `lib/identity-store.mjs`; that store hashes opaque tokens and persists sessions/role bindings in SQLite.
- `app/api/ai-receptionist/chat/route.ts` initializes and uses the SQLite-backed receptionist store.
- `lib/store-persistence.mjs` supports a PostgreSQL selection for storefront product reads, but this is a read projection, not a complete write-path abstraction.

**Impact:** A PostgreSQL migration rehearsal or schema integration test does not make the application multi-instance or PostgreSQL-authoritative. The cutover requires a complete route/store inventory, dual-store parity, transaction semantics, data reconciliation and rollback.

**Next action:** Build a persistence adapter matrix by domain and operation (read/write/transaction/idempotency/audit), then migrate one bounded vertical slice at a time. Do not silently add fallback from failed PostgreSQL to SQLite.

### F-02 — Public rate limiting is intentionally coarse

**Status:** VERIFIED  
**Priority:** P0 public-release blocker

Evidence:
- Checkout and inquiry handlers use the literal client key `single-instance`.
- The source comments explicitly reject caller-controlled forwarding headers until the proxy contract is verified.
- `consumeRateLimit` stores counters in the local database and uses an immediate SQLite transaction.
- Nematisport issue #83 already records the trusted-ingress and distributed-rate-limit acceptance requirements.

**Impact:** The current global bucket can throttle unrelated customers and is not consistent across multiple application instances. It is a safe interim posture against spoofed forwarded headers, not a production-grade per-client distributed limiter.

**Next action:** Verify direct-origin blocking and the actual reverse-proxy contract in staging. Prefer edge-managed or shared atomic rate limiting. Test forged/missing forwarding headers, concurrency and multi-instance behavior. Do not trust arbitrary `X-Forwarded-For`, `Forwarded` or `X-Real-IP` values.

### F-03 — Checkout is a purchase request, not an order reservation

**Status:** VERIFIED  
**Priority:** P0 commercial workflow gate

Evidence:
- `POST /api/checkout/requests` validates customer fields, item identifiers, quantities and an idempotency key.
- `createCartCheckoutRequest` re-reads active variants and server-side prices, checks current stock and writes immutable line snapshots plus an audit event.
- The function does not decrement stock or create a reservation.
- `POST /api/checkout/orders` returns HTTP 410 with `order_reservation_disabled`.

**Impact:** This is a deliberate and correct boundary while expiry, cancellation, release, payment and reconciliation are incomplete. A purchase request must not be presented as a confirmed order.

**Next action:** Implement one transactional reservation state machine with idempotent reserve, expiry, cancellation and release operations; test concurrent requests and rollback before enabling order conversion.

### F-04 — Payment is explicitly disabled

**Status:** VERIFIED  
**Priority:** P0 release gate

Evidence:
- Zarinpal request endpoint returns HTTP 503 with `external_payment_disabled`.
- Zarinpal callback endpoint returns HTTP 503 and does not activate a live callback flow.

**Impact:** No external payment lifecycle is currently available through these routes. This is a safety gate, not a defect to remove.

**Next action:** Keep disabled until provider selection, signed callback verification, replay resistance, amount/currency reconciliation, idempotent settlement, refund and staging evidence are complete.

### F-05 — Quotation lifecycle has useful integrity controls, but remains SQLite-backed

**Status:** VERIFIED  
**Priority:** P1 integration gate

Evidence:
- Quote issue/revision validates currency, dates, line counts, integer minor-unit amounts, discount, tax and total overflow.
- Manager access is checked against inquiry scope using server-side role/permission data.
- Idempotency keys are bound to a request fingerprint.
- Accepted quotations are immutable; revision numbers are monotonic.
- Customer decision endpoint requires same-origin, authenticated session, matching customer ownership and latest revision; expiry is persisted and audited.

**Impact:** This is a strong domain foundation. It is not yet a full quote-to-order lifecycle, and the implementation uses the SQLite store.

**Next action:** Preserve the existing guards; add accepted-quotation-to-order conversion only with immutable currency/tax/discount snapshots and transactional inventory reservation.

### F-06 — OIDC session foundation is server-side and revocable

**Status:** VERIFIED for inspected code; live provider assurance NOT RUN  
**Priority:** P0 release gate

Evidence:
- OIDC callback checks state against an HttpOnly state cookie and consumes a one-time login transaction.
- The callback passes PKCE verifier, expected state and nonce to the OIDC client and checks issuer/subject claims.
- Session tokens are opaque random values; only SHA-256 digests are stored.
- Session resolution checks revocation, expiry, active user status and current role bindings.
- Role changes revoke existing sessions.

**Limitations:** No live provider staging evidence, MFA/step-up, recovery assurance or native public-client authentication was established by this code inspection.

**Next action:** Qualify a real OIDC provider, define MFA and recovery, test session revocation and role changes, and separately design native Authorization Code + PKCE public clients.

### F-07 — AI receptionist is consent-aware but provider-dependent

**Status:** VERIFIED for inspected path  
**Priority:** P1 operational qualification

Evidence:
- Chat requests use same-origin validation and bounded message length.
- A visitor token is signed and stored in an HttpOnly cookie.
- A new conversation requires explicit consent.
- Retrieval uses approved knowledge records and attaches source IDs to assistant messages.
- Rate limiting is keyed by a visitor-token hash.
- Provider configuration requires endpoint, API key and model; requests have a 20-second timeout.

**Limitations:** The inspected provider adapter sends requests to a configured HTTP endpoint. This does not establish a local/offline model runtime. Provider privacy, retention, endpoint ownership, retrieval quality and live operational behavior require separate acceptance.

**Next action:** Add provider capability profiles (local/remote), explicit data-flow and retention policy, retrieval evaluation fixtures, fallback/human escalation and staging tests.

### F-08 — Print intake is a readiness contract, not production approval

**Status:** VERIFIED  
**Priority:** P1

Evidence:
- `lib/print-job-domain.mjs` validates process, quantity, substrate, dimensions, units, color process, artwork state and finishing.
- The returned contract explicitly sets `productionApproved: false`.
- `ready_for_preflight` means the brief is sufficiently structured for preflight, not that artwork is safe, proofed or approved for production.

**Next action:** Connect the contract to private artwork storage, scan/normalization evidence, human proof approval, job ticket, route, QC and delivery only after each gate is implemented.

## 3. Cross-cutting test questions

1. Does every mutating API use the same-origin/CSRF policy appropriate to its authentication mode?
2. Are all privileged operations authorized server-side and scope-checked against persisted current role bindings?
3. Are all state transitions transactional, idempotent and audited?
4. Are money values represented consistently across quotation, order, payment and reporting?
5. Does any route or helper silently fall back from PostgreSQL to SQLite?
6. Are private artwork bytes, metadata, checksums and review state backed up as one recoverable unit?
7. Are AI prompt inputs, retrieved sources, provider requests and outputs governed by consent and retention rules?

These are audit questions, not confirmed defects.

## 4. Recommended implementation order

1. Complete persistence operation matrix and select the first PostgreSQL vertical slice.
2. Resolve shared PR migration/schema collisions before adding more persistence tables.
3. Close trusted ingress and distributed rate limiting.
4. Finish catalogue publication gate and seller-confirmed sample.
5. Complete quote-to-order conversion and inventory reservation.
6. Complete artwork storage and prepress gates.
7. Add browser E2E for customer quote, purchase request, print brief and admin approval.
8. Qualify OIDC, AI provider privacy and operational restore before production release.

## 5. Evidence boundary

This document is based on source inspection through GitHub. No local test command, runtime exploit test, staging deployment, penetration test, database migration or production recovery drill was executed in this case-study task. Findings describe inspected code paths and known architectural boundaries; they are not a certification or comprehensive security assessment.
