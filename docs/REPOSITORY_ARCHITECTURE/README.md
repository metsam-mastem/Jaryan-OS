# Repository Architecture and Knowledge Engineering

Repository: metsam-mastem/Jaryan-OS
Audit baseline: 2026-12-28
Baseline commit: 0234cc1ec6ddeffc995e91e15952305893ec5d8b
Status: owner-approved JARYAN identity and target architecture; physical restructuring NOT RUN.

This package defines repository ownership, the owner-approved JARYAN product boundary, clean modular architecture, Git branch governance and federated knowledge-atlas model. The implementation and migration remain evidence-gated. It is additive: no existing paths, stable IDs, branch references, or module content are moved, deleted, renamed, or overwritten.

## Read order
1. [JARYAN Platform](../JARYAN_PLATFORM/README.md) — accepted product identity, system charter and end-to-end production model.
2. CURRENT_STATE.md — measured structural findings and architecture deviations.
3. TARGET_STRUCTURE.md — module boundaries, root path ownership and migration constraints.
4. BRANCH_GOVERNANCE.md — branch inventory, naming model and lifecycle.
5. KNOWLEDGE_ATLAS_ARCHITECTURE.md — domain trees, orthogonal taxonomies and graph federation.
6. repository-topology.yml — machine-readable root path ownership.
7. module-contract.schema.json — minimum module interface and governance metadata.
8. [JARYAN module registry](../../registry/jaryan-modules.json), [product registry](../../registry/jaryan-products.json), [artifact types](../../registry/jaryan-artifact-types.json) and [release profiles](../../registry/jaryan-release-profiles.json).
9. [Current 487-row branch inventory](branch-inventory-current-2026-12-28.json) and [CSV](branch-inventory-current-2026-12-28.csv).
10. [Current branch topology graph](branch-topology-current-2026-12-28.json) and [namespace overview](branch-topology-current-2026-12-28.mmd).
11. Historical branch-inventory-2026-12-28.csv and branch-graph-2026-12-28.mmd.
12. [JARYAN system graph](../../maps/jaryan-system-graph.json), [artifact manifest schema](../../schemas/jaryan-artifact-manifest.schema.json) and [architecture validator](../../tools/validate_jaryan_architecture.py).

## Architectural invariants
- One canonical owner per concept, module, schema, registry and runtime capability.
- Multiple knowledge trees may classify the same record; classification axes remain orthogonal.
- Graph edges express cross-domain relations; folder nesting does not imply dependency.
- Existing canonical records and stable identifiers are preserved.
- External resources, models, datasets and binary packages retain provenance and license metadata.
- Generated indexes and graphs are rebuildable projections, not independent sources of truth.
- A directory is created only when it has a defined owner, schema or file contract, lifecycle and validation path.
- Module internals are private; cross-module access uses versioned interfaces and explicit adapters.
- Repository changes are small, reviewable, reversible and evidence-backed.

## Naming and identity
The owner accepted ADR-JOS-IDENTITY-0001 on 2026-12-28: JARYAN is the ecosystem and engineering/production superfactory; Jaryan OS is the operating environment; EKTA is the canonical engineering knowledge and evidence subsystem; Universal Workbench is the cross-domain experience; Harness Factory and domain factories are production lines. The root README now reflects this decision. The repository slug remains Jaryan-OS. Existing EKTA identifiers and path authorities are preserved. See [JARYAN System Charter](../JARYAN_PLATFORM/SYSTEM_CHARTER.md) and [accepted identity ADR](ADR-JOS-IDENTITY-0001.md).

## Delivery model
Use a modular monolith with bounded contexts first. Separate deployable clients (web, Android, desktop, CLI) remain packages under their own application boundaries. Split runtime services only when measured scale, isolation, security or release needs justify the operational cost.
