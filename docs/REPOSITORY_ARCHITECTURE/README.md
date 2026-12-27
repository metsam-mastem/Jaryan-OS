# Repository Architecture and Knowledge Engineering

Repository: metsam-mastem/Jaryan-OS
Audit baseline: 2026-12-28
Baseline commit: 0234cc1ec6ddeffc995e91e15952305893ec5d8b
Status: architecture assessment and additive target model; physical restructuring NOT RUN.

This package defines the current repository map, proposed clean modular architecture, Git branch governance, and a federated multi-domain knowledge-atlas model. It is additive: no existing paths, stable IDs, branch references, or module content are moved, deleted, renamed, or overwritten.

## Read order
1. CURRENT_STATE.md — measured structural findings and identity mismatches.
2. TARGET_STRUCTURE.md — module boundaries, root path ownership and migration constraints.
3. BRANCH_GOVERNANCE.md — branch inventory, naming model and lifecycle.
4. KNOWLEDGE_ATLAS_ARCHITECTURE.md — domain trees, orthogonal taxonomies and graph federation.
5. repository-topology.yml — machine-readable root path ownership.
6. module-contract.schema.json — minimum module interface and governance metadata.
7. branch-inventory-2026-12-28.csv and branch-graph-2026-12-28.mmd.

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

## Naming and identity boundary
The GitHub repository slug is Jaryan-OS, while the current root README identifies the internal product as EKTA — Engineering Knowledge & Techniques Atlas — and the consolidation ADR names metsam-mastem/EKTA as canonical target. This is a material identity inconsistency. This architecture records it; it does not silently rename the repository, rewrite project identity, or supersede the accepted consolidation ADR. A separate identity ADR must decide whether Jaryan OS is the platform/product name, a runtime distribution, or a repository alias, and define EKTA's relationship to it.

## Delivery model
Use a modular monolith with bounded contexts first. Separate deployable clients (web, Android, desktop, CLI) remain packages under their own application boundaries. Split runtime services only when measured scale, isolation, security or release needs justify the operational cost.
