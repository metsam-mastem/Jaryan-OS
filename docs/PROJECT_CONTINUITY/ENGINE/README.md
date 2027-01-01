# JARYAN Project Continuity Engine (JPCE)

**Document ID:** JRY-JPCE-ARCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED ARCHITECTURE + INITIAL DATA CONTRACTS  
**Owner:** Project Continuity / Control Plane

## 1. Purpose

JPCE makes project execution resumable independently of a chat session, model provider, agent process or replaceable tool. It records revision-bound project state, immutable checkpoints, task-scoped authorization references and evidence provenance.

The repository is the canonical project record. Conversation history and model memory are non-canonical inputs and must never override accepted repository state.

## 2. Existing subsystem integration (no parallel registry)

JPCE extends existing capabilities; it does not replace them:

| Existing authority | JPCE responsibility |
|---|---|
| `docs/PROJECT_CONTINUITY/` | Durable project context, onboarding and recovery procedure |
| CSE Context Package schema | Portable, revision-bound context delivered to an agent |
| UCM Event Record schema | Typed temporal event envelope and event provenance |
| JARYAN Artifact Manifest | Artifact identity, lineage, digest and assurance |
| Capability Continuity (ECCS) | Compatible adapter discovery and deterministic fallback |
| Plugin Orchestration | Capability identity, task graph and execution routing |
| Governance / approval controls | Human authority and consequential-action approval |

Do not create a second plugin registry, context memory registry, event taxonomy or artifact manifest.

## 3. Logical components

1. **Context Compiler:** converts approved task/project records into a bounded CSE context package.
2. **State Manager:** reads and validates the current revision-bound project state.
3. **Checkpoint Manager:** creates immutable snapshots with SHA-256 references.
4. **Event Journal Adapter:** records lifecycle events using UCM event records; append-only semantics are required.
5. **Evidence Validator:** checks that evidence belongs to the exact source revision and is not stale.
6. **Authorization Guard:** resolves a separately governed, task-scoped authorization record. State snapshots never grant permissions.
7. **Recovery Engine:** compares the checkpoint with live Git, CI, PR and artifact state, then produces a recovery report.
8. **Agent Handoff Adapter:** exports a model/provider-neutral task envelope and records the receiving agent.

## 4. Data contracts introduced in this slice

- `schemas/jaryan-project-continuity-state.schema.json`: current project/task/decision/blocker/evidence state.
- `schemas/jaryan-project-continuity-checkpoint.schema.json`: immutable checkpoint and verification/resumability status.
- `schemas/jaryan-project-continuity-authorization.schema.json`: scoped authorization record with expiry and prohibited operations.

The CSE and UCM contracts remain the authorities for portable context and temporal events respectively.

## 5. Core invariants

- Every state snapshot binds to a full 40-character Git revision.
- Every PASS evidence item binds to an exact commit and a reviewable URI.
- Evidence for a different revision is stale until re-run or explicitly reconciled.
- Checkpoints are immutable; corrections create a successor checkpoint.
- Authorization is separate from project state, task status, chat memory and model output.
- Missing, expired or ambiguous authorization means DENY.
- A successful adapter fallback decision is not execution permission.
- No retry may bypass provider rate limits, permission denials, approval gates or safety policy.
- Recovery never executes a task merely because it appears OPEN or IN_PROGRESS.
- No destructive restore; restore to a new workspace or branch and compare before promotion.

## 6. Recovery lifecycle

`CAPTURE → VALIDATE_SCHEMA → VERIFY_REVISION → REFRESH_EXTERNAL_STATE → RECONCILE_EVIDENCE → RESOLVE_AUTHORIZATION → BUILD_RESUME_PLAN → HUMAN/AGENT_CONTINUE`

A checkpoint with incomplete checks may still be retained, but its resumability must be `DEGRADED`, `BLOCKED` or `UNVERIFIED`; never promote it to READY by assumption.

## 7. Emergency capture mode

The emergency path is designed for time pressure, not for skipping controls.

**Emergency Checkpoint (fast capture):**
1. Record project ID, repository URL, branch and current commit SHA.
2. Record objective, active task, next action and known blockers.
3. Record known evidence references with their exact revision, or mark them NOT_RUN/UNKNOWN.
4. Record the authorization reference and explicitly list forbidden actions.
5. Write an immutable checkpoint with reason `EMERGENCY`.
6. Set verification to `NOT_RUN` and resumability to `UNVERIFIED` until live checks finish.

**Promotion to Verified Checkpoint:**
- fetch the remote branch and compare its head;
- inspect working tree and uncommitted changes;
- validate state/checkpoint/authorization schemas;
- refresh CI, PR and external artifact status;
- verify evidence revision binding and expiry;
- verify backup/restore only when a real independent backup exists;
- write a successor checkpoint with the actual results.

Emergency mode reduces capture latency; it does not convert unknowns into PASS or grant write/merge/deploy rights.

## 8. Delivery boundary

This initial slice adds architecture and machine-readable contracts. Runtime persistence, event append service, checkpoint CLI, live Git/CI adapters, automatic agent switching, clean-clone drill and independent backup restore remain NOT IMPLEMENTED / NOT RUN until delivered and evidenced.

## 9. Acceptance criteria

- Schemas reject missing identity, revision, scope and authorization references.
- PASS evidence without exact commit and URI is rejected.
- Task IDs are unique and dependencies resolve.
- Completed tasks reference evidence.
- Checkpoint digest format and source revision are valid.
- An expired or missing authorization is denied by the runtime (future implementation gate).
- Recovery reports stale evidence and revision drift rather than silently accepting it.
- A clean-clone agent can reconstruct the next action without the previous chat.
