# Project Continuity

This directory contains durable project context intended to make JARYAN projects resumable without a specific chat, model memory or temporary agent session. Historical EKTA records and their identifiers remain preserved.

- [Conversation context archive](CHAT_SESSION_ARCHIVE_2026-11-24.md) — historical decisions, project facts, work history and open tasks.
- [Agent onboarding](AGENT_ONBOARDING.md) — contributor inspection, implementation, testing and handoff procedure.
- [Recovery runbook](RECOVERY_RUNBOOK.md) — clean clone, restore and chat-deletion procedure.
- [Continuity manifest](CONTINUITY_MANIFEST.yml) — historical machine-readable entry points and verification state.
- [Orchestration plan](ORCHESTRATION_PLAN.md) — dependency-aware work packages and delivery gates.
- [PAPERFORGE context handoff](../PAPERFORGE_ATLAS/CONTEXT_HANDOFF_2026-12-10.md) — specialist-domain architecture, scope and maturity limits.
- [JARYAN Project Continuity Engine](ENGINE/README.md) — revision-bound state, immutable checkpoints, scoped authorization and model-neutral recovery.
- [JPCE Recovery Protocol](ENGINE/RECOVERY_PROTOCOL.md) — emergency capture, verified recovery, evidence freshness and safe resume.
- [JPCE Failure-Injection Matrix](ENGINE/FAILURE_INJECTION_MATRIX.md) — measurable recovery and authorization failure tests.

The repository and accepted Git history remain canonical. Always refresh live branch, PR, CI and external artifact status before resuming. Historical manifests and archives are snapshots, not live status.

## Automated integrity checks

Run:
- `python tools/validate_continuity.py` for the historical continuity package structure.
- `python tools/validate_project_continuity.py` for JPCE schemas, examples and cross-record invariants.

The JPCE validator checks data contracts; it does not prove a clean-clone recovery, external backup restore or production runtime.

## Existing authorities and integration

JPCE extends, and does not replace:
- CSE Context Package for portable, revision-bound agent context;
- UCM Event Record for temporal event envelopes;
- JARYAN Artifact Manifest for artifact identity, lineage and integrity;
- Capability Continuity (ECCS) for deterministic adapter fallback;
- Plugin Orchestration for capability and workflow identity.

No parallel context registry, event taxonomy, artifact manifest or plugin registry is introduced.

## Human–AI collaboration

See [Human–AI Collaboration Engineering](../HUMAN_AI_COLLABORATION/README.md) for the collaboration protocol and memory/context governance. Chat history and account memory are supplemental; they are not complete project archives.
