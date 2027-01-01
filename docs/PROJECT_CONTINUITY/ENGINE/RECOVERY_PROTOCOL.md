# JPCE Recovery Protocol

**Document ID:** JRY-JPCE-OPS-0001  
**Version:** 0.1.0  
**Status:** OPERATING DESIGN — AUTOMATED RUNTIME NOT IMPLEMENTED

## 1. Authority order

1. Current canonical repository files and accepted commits.
2. Current source code, schemas and exact-revision test/CI evidence.
3. Accepted decision records and scoped authorization records.
4. Open PRs, issues and proposals (not canonical approval).
5. CSE context package and JPCE checkpoint.
6. Conversation summaries and model memory.

A checkpoint is a recovery index, not permission to override current Git state.

## 2. Emergency capture: target under 60 seconds

Use this when a chat, agent, model, device or tool session may disappear.

Required minimum record:
- project ID and canonical repository URL;
- branch and full commit SHA (or UNKNOWN);
- objective and active task;
- last completed milestone;
- next concrete action;
- open blockers and external dependencies;
- evidence references and their exact revision (otherwise NOT_RUN);
- authorization reference and prohibited operations;
- timestamp and capture reason.

Create an immutable checkpoint with:
- `reason: EMERGENCY`;
- `verification.status: NOT_RUN` unless checks actually ran;
- `resumability.status: UNVERIFIED` until live reconciliation;
- `requires_live_refresh: true`.

Never include credentials, tokens, private keys, session cookies, customer data or unlicensed source payloads.

## 3. Verified recovery

1. Clone or open the canonical repository in a new workspace; do not overwrite the only working copy.
2. Run `git status --short`, `git branch --show-current`, `git rev-parse HEAD`, and `git remote -v`.
3. Fetch the remote and compare the active branch head with the checkpoint revision.
4. Read AGENTS.md, README, subsystem onboarding, accepted ADRs, state manifest and the owning module's schemas/tests.
5. Refresh live PR, CI, issue and deployment state; checkpoint references are not live status.
6. Validate all schemas and integrity digests.
7. Mark evidence STALE when its source revision differs, its expiry has passed, or the referenced run/artifact is unavailable.
8. Re-resolve authorization from the authoritative approval source. Never inherit a grant from a checkpoint, prior chat or model response.
9. Build a dependency-aware resume plan. Do not auto-execute consequential actions.
10. Record the recovery result as a new checkpoint and append a recovery event.

## 4. Evidence freshness

Evidence must carry:
- stable evidence ID and kind;
- PASS/FAIL/NOT_RUN/BLOCKED/STALE;
- observed timestamp;
- exact source commit SHA for revision-bound tests;
- reviewable URI to the CI run, report or artifact;
- expiry or freshness policy when applicable.

A PASS on commit A is not a PASS on commit B. A missing URI, missing revision or unavailable run prevents a PASS claim.

## 5. Authorization resolution

The authorization guard must evaluate the intersection of:
- authenticated principal;
- project and repository scope;
- branch and task scope;
- currently valid approval;
- requested capability;
- environment and repository policy.

Default deny. Expired, absent, ambiguous, out-of-scope or revoked authorization returns DENY. Separate approval is required for merge, deployment, live-data migration, payment activation, secret access, deletion and force push.

## 6. Recovery outcomes

| Result | Meaning | Permitted next step |
|---|---|---|
| READY | State and evidence reconciled; authorization independently resolved | Continue only in granted task scope |
| DEGRADED | Recoverable gaps or stale evidence remain | Read-only inspection and gap closure |
| BLOCKED | Critical state/authorization/dependency is missing or conflicting | Stop and request owner decision |
| UNVERIFIED | Emergency capture exists but live checks have not run | Read-only verification only |

## 7. Failure and interruption handling

- Partial write: preserve the last valid checkpoint; write a successor only after validation.
- Branch drift: do not force-reset; compare commits and reconcile.
- Missing tool: use ECCS to discover an eligible adapter, then independently authorize execution.
- Model unavailable: hand off the CSE context package to an enrolled replacement agent.
- Network outage: retain local capture, mark remote facts UNKNOWN/STALE, reconcile after reconnect.
- Corrupt checkpoint: reject it, retain bytes for diagnosis, recover from the previous verified checkpoint.
- Conflicting instructions: repository governance and accepted decisions outrank conversation text.

## 8. Required drill evidence

A recovery drill is PASS only when a fresh environment with no prior chat:
- identifies the canonical project and current revision;
- detects revision drift and stale evidence;
- reconstructs active tasks, blockers and next action;
- rejects absent/expired/out-of-scope authorization;
- completes the documented checks;
- creates a successor checkpoint;
- records exact commands, outputs, environment and resulting SHA.

The current repository change does not itself constitute a completed recovery drill.
