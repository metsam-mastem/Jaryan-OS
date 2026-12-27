# ADR-JOS-IDENTITY-0001 — JARYAN Ecosystem and EKTA Subsystem Identity

- Status: **ACCEPTED — owner decision 2026-12-28**
- Decision authority: repository/product owner
- Scope: ecosystem, product, operating environment, knowledge subsystem, factory system and repository identity

## Context

The GitHub repository slug is `metsam-mastem/Jaryan-OS`. The previous root README presented EKTA as the sole product identity, while the repository contains JARYAN OS foundations, Universal Workbench, agent/workflow orchestration, source acquisition, AI platform/foundry work, product factories and broad engineering knowledge assets. This caused the repository to appear to be a mixed or misclassified EKTA repository.

The owner clarified that the accumulation is intentional: the assets are useful, but they lack a single architecture that declares their identity, responsibility, interfaces, lifecycle and place in the production system.

## Decision

Adopt the following identity hierarchy:

1. **JARYAN (جریان):** the overall ecosystem and Engineering & Production Superfactory.
2. **Jaryan OS:** the user-space operating environment and shared capability/runtime fabric that hosts workspaces, services, agents, workflows and production systems.
3. **EKTA:** the engineering knowledge and evidence subsystem. Existing EKTA taxonomy, stable identifiers, canonical records and specialist atlas authorities remain authoritative for their established scopes.
4. **Universal Workbench:** the cross-domain experience and composition environment.
5. **Harness Factory:** the governed production line for task, tool, agent, workflow, domain and product harnesses.
6. **Domain/Product Factories:** specialist production systems for software, AI, hardware, manufacturing, media, research and other domains.
7. **Products, services, applications, modules and artifacts:** individually typed and registered outputs with explicit ownership and release lifecycle.

The repository slug remains `Jaryan-OS`. The repository root README now identifies JARYAN as the ecosystem/product identity. Existing EKTA documents retain their names and authority within the EKTA subsystem.

## System thesis

JARYAN converts intent, knowledge, sources, data and engineering resources into validated, reusable and distributable outputs through a traceable flow:

`INTAKE → VALIDATE → CLASSIFY → DESIGN → COMPOSE → EXECUTE → VERIFY → PACKAGE → RELEASE → LEARN`

Its architecture is a federated modular monolith with five logical planes: experience, production, capability, knowledge/data and control. Local-first execution is the default; hybrid and distributed adapters are optional and policy-gated.

## Consequences

- Root identity, navigation and new architecture documents use JARYAN.
- EKTA canonical IDs, taxonomy and content are preserved; no mass rename or taxonomy fork.
- Existing projects are reclassified through a machine-readable module registry and path ownership map.
- Runtime, agent, plugin, workflow, harness and factory responsibilities remain separate bounded contexts.
- Product/service/software/knowledge/dataset/model/graph/harness/engineering/media/release artifacts receive explicit type and lifecycle classifications.
- Releases identify product/module, artifact class, target platform, layer, channel, compatibility and evidence.
- Physical folder moves are staged; no mass path move occurs in this identity decision.
- Legacy EKTA root README is preserved at `docs/REPOSITORY_ARCHITECTURE/LEGACY_EKTA_ROOT_README_2026-12-28.md`.

## Alternatives rejected

- EKTA as the sole ecosystem identity: rejected because it does not describe the broader operating environment and production-factory scope.
- JARYAN OS as a new custom kernel immediately: rejected; the current product begins as a user-space operating environment over existing host operating systems.
- Merge all modules into one application/runtime: rejected due to ownership, deployment, security and lifecycle boundaries.
- Rename all existing EKTA paths and IDs: rejected due to unnecessary breakage and loss of stable references.

## Migration and verification

Follow [JARYAN Repository Migration Plan](../JARYAN_PLATFORM/REPOSITORY_MIGRATION_PLAN.md). Every physical migration requires a path manifest, source revision, per-file digest, license/provenance, dependency crosswalk, test parity and rollback procedure.

Acceptance evidence is tracked in the JARYAN module registry, repository topology, system graph, CI results and release records. This ADR accepts the identity and architecture direction; it does not claim that every target module or production line is implemented or validated.
