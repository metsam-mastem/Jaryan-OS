# JARYAN Architecture and Delivery Roadmap
**Document ID:** JRY-ROADMAP-0001 · **Version:** 1.0.0

| Phase | Objective | Deliverables | Exit criteria |
|---|---|---|---|
| 0 Identity and architecture | Establish product identity and system model | Charter, ADR, architecture, I/O and taxonomy | Owner-approved identity; crosswalks; all current roots classified |
| 1 Repository governance | Make Git structure auditable | branch inventory, PR map, ownership, CODEOWNERS/ruleset proposal | branch dispositions evidence-backed; main governance verified |
| 2 Module contracts | Define ownership and interfaces | module registry, schemas, manifests, dependency graph | schema validation and no unresolved ownership conflicts |
| 3 Intake and knowledge pipeline | Standardize source/file/data ingestion | intake schemas, provenance, quality and graph pipelines | reproducible ingestion with source-to-output traceability |
| 4 Runtime/capability vertical slice | Connect workspace to governed execution | capability registry, adapter, policy, job/evidence | bounded local task passes end-to-end |
| 5 Harness Factory | Generate and evaluate reusable harnesses | harness templates, compiler, sandbox, evaluation | generated harness cannot exceed policy and passes conformance suite |
| 6 Product factories | Compose domain production lines | software, AI/model, media, hardware, research factories | at least one reproducible vertical slice per prioritized line |
| 7 Release engineering | Package and distribute outputs | build profiles, SBOM, signatures, channels, rollback | reproducible release artifact and verified install/update |
| 8 Federation and scale | Add distributed execution | node identity, sync, queues, remote workers | trust, offline fallback, conflict and recovery tests |
| 9 OS distribution research | Evaluate dedicated OS/distribution track | host integration and distro feasibility dossier | justified architecture decision, hardware/security/maintenance evidence |

## Priority vertical slice

`Problem → Intake → Source/Evidence → Design → Harness/Workflow → Local Execution → Tests → Artifact → Release Record → Feedback`

Prioritize one end-to-end working line over many disconnected dashboards or speculative modules. Keep all unverified capabilities explicitly marked.
