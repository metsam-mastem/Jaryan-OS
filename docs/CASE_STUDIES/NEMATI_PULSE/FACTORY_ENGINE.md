# PULSE Factory Engine — Phase 2

## Purpose
Turn a simulated route into a transparent planning snapshot: material requirements, dependency order, capability evidence and explicit blockers. This is a planning primitive, not an MES/ERP and not a production scheduler.

## Bounded capabilities
- Calculate theoretical BOM demand from approved per-unit quantities and an explicit allowance.
- Topologically order operations and detect missing dependencies/cycles.
- Match an operation to candidate work centers only when capability evidence is present.
- Distinguish capability evidence from current availability confirmation.
- Produce a readiness snapshot with unknowns and blockers.

## Explicit non-capabilities
- No stock lookup, reservation, purchasing or supplier confirmation.
- No machine assignment, staffing, finite-capacity scheduling or due-date promise.
- No cycle-time, cost, waste-rate or throughput estimation.
- No production release or equipment control.

## Input contracts
BOM line: `material_id`, `unit`, positive `per_unit`, optional `allowance_pct` (0–100). The allowance is a planning input, not a measured waste factor.

Operation: stable `id`, `capability`, optional `depends_on[]`.

Work center: stable `id`, `capabilities[]`, `capability_state`, `capability_evidence`, and `availability_state`. Only `VERIFIED` with evidence can pass the capability gate; only `AVAILABLE_CONFIRMED` can appear as an available candidate. Candidate status is not an assignment.

## Readiness semantics
- `UNVERIFIED`: no evidenced capability match.
- `AVAILABILITY_UNKNOWN`: capability evidence exists but availability is not confirmed.
- `CANDIDATES_AVAILABLE`: candidate work centers have verified capability and confirmed availability; a planner must still authorize assignment.
- `BLOCKED_OR_UNVERIFIED`: one or more material/resource unknowns remain.
- `CANDIDATES_READY_FOR_REVIEW`: no blockers in the supplied planning snapshot; not a production release.

## Safety invariants
1. Unknown stock is never treated as available.
2. A listed machine capability is not treated as verified capability.
3. Capability is not availability.
4. Availability is not assignment.
5. Assignment is not production authorization.
6. Planning quantities are not purchasing quantities until policy, pack sizes and supplier terms are verified.

## Verification
Unit tests cover BOM arithmetic, invalid inputs, dependency ordering/cycle detection, capability evidence, availability and blocker generation. Business rules still require review by a qualified manufacturing planner before operational use.
