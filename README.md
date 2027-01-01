# JARYAN — Engineering & Production Superfactory
## جریان — ابرکارخانه مهندسی، دانش، نرم‌افزار و تولید دیجیتال

**Repository:** `metsam-mastem/Jaryan-OS`  
**Product identity:** JARYAN  
**Operating environment:** Jaryan OS  
**Knowledge subsystem:** EKTA — Engineering Knowledge & Techniques Atlas  
**Architecture baseline:** 2026-12-28

JARYAN is a modular, evidence-driven environment for transforming intent, knowledge, sources, data and engineering resources into validated, reusable and distributable outputs. It combines a universal workbench, operating/runtime fabric, capability and workflow orchestration, intelligent harness factory, knowledge and data engineering, domain production lines and release engineering.

> **Discover → Intake → Validate → Classify → Design → Compose → Execute → Verify → Package → Release → Learn**

## Start here

- [JARYAN Platform Architecture](docs/JARYAN_PLATFORM/README.md)
- [System Charter and Product Identity](docs/JARYAN_PLATFORM/SYSTEM_CHARTER.md)
- [System Architecture](docs/JARYAN_PLATFORM/SYSTEM_ARCHITECTURE.md)
- [Outcome-First Experience Architecture](docs/JARYAN_PLATFORM/OUTCOME_FIRST_EXPERIENCE_ARCHITECTURE.md)
- [Input / Processing / Output Model](docs/JARYAN_PLATFORM/INPUT_PROCESSING_OUTPUT_MODEL.md)
- [Capability and Artifact Taxonomy](docs/JARYAN_PLATFORM/CAPABILITY_AND_ARTIFACT_TAXONOMY.md)
- [Knowledge, Dataset and Graph Engineering](docs/JARYAN_PLATFORM/KNOWLEDGE_DATA_GRAPH_ENGINEERING.md)
- [Harness Factory Architecture](docs/JARYAN_PLATFORM/HARNESS_FACTORY_ARCHITECTURE.md)
- [Release Engineering](docs/JARYAN_PLATFORM/RELEASE_ENGINEERING.md)
- [Repository Migration Plan](docs/JARYAN_PLATFORM/REPOSITORY_MIGRATION_PLAN.md)
- [Delivery Roadmap](docs/JARYAN_PLATFORM/ROADMAP.md)

## Ecosystem boundaries

| Name | Architectural role |
|---|---|
| **JARYAN** | Overall ecosystem, product portfolio and engineering/production superfactory |
| **Jaryan OS** | User-space operating environment, workspace and capability/runtime fabric |
| **EKTA** | Canonical engineering knowledge, taxonomy, evidence and atlas subsystem |
| **Universal Workbench** | Cross-domain user workspace and composition surface |
| **Harness Factory** | Governed generation and validation of task, tool, agent, workflow, domain and product harnesses |
| **Domain Factories** | Specialist production systems for AI, software, hardware, manufacturing, media and other domains |

EKTA's existing stable IDs, taxonomy and specialist knowledge authorities are preserved. JARYAN integrates them through explicit contracts; it does not duplicate their canonical registries.

## Architecture and machine-readable registries

- [Repository architecture assessment](docs/REPOSITORY_ARCHITECTURE/README.md)
- [Current-state assessment](docs/REPOSITORY_ARCHITECTURE/CURRENT_STATE.md)
- [Root path ownership topology](docs/REPOSITORY_ARCHITECTURE/repository-topology.yml)
- [Module contract schema](docs/REPOSITORY_ARCHITECTURE/module-contract.schema.json)
- [JARYAN module registry](registry/jaryan-modules.json)
- [Artifact type registry](registry/jaryan-artifact-types.json)
- [Release profile registry](registry/jaryan-release-profiles.json)
- [Typed system graph — JSON](maps/jaryan-system-graph.json)
- [Typed system graph — Mermaid](maps/jaryan-system-graph.mmd)

## Existing implementation and specialist work

- [JARYAN OS foundation](projects/jaryan-os/README.md)
- [JARYAN Workstation](projects/jaryan-workstation/README.md)
- [Universal Workbench](docs/UNIVERSAL_WORKBENCH/README.md)
- [Agent Ecosystem](docs/AGENT_ECOSYSTEM/README.md)
- [Plugin Orchestration](docs/PLUGIN_ORCHESTRATION/README.md)
- [AI Platform Runtime](docs/AI_PLATFORM_RUNTIME/README.md)
- [AI Foundry](docs/AI_FOUNDRY/README.md)
- [Invention Factory](docs/INVENTION_FACTORY/README.md)
- [Robotics Manufacturing Factory](docs/ROBOTICS_MANUFACTURING_FACTORY/README.md)
- [Media & Motion Foundry](docs/MEDIA_MOTION_FOUNDRY/README.md)
- [Source acquisition registry](SOURCE/README.md)

These projects have different maturity levels. A documentation foundation, source catalog, code implementation, passing test, validated product and released artifact are distinct states. Consult each owning module's status and revision-bound evidence.

## Engineering principles

- Modular monolith first; split deployment only for demonstrated scaling, security or lifecycle needs.
- Local-first and offline-capable core; remote adapters are optional and explicitly enabled.
- Default-deny capability execution; least privilege and human approval for consequential operations.
- One canonical owner per module, schema, registry and capability.
- Typed inputs, outputs, events, artifacts and graph relations.
- Preserve provenance, license, immutable revision and SHA-256 where bytes are available.
- Generated graphs, indexes and caches are rebuildable projections.
- No destructive repository migration without path manifests, digest reconciliation, tests and rollback.
- No PASS, release or production claim without exact evidence.

## Repository identity

The repository/product identity decision is recorded in [ADR-JOS-IDENTITY-0001](docs/REPOSITORY_ARCHITECTURE/ADR-JOS-IDENTITY-0001.md). Historical EKTA root navigation is preserved in [Legacy README snapshot](docs/REPOSITORY_ARCHITECTURE/LEGACY_EKTA_ROOT_README_2026-12-28.md).

## License and third-party material

Repository code and content remain governed by their applicable license files and module-level notices. Third-party sources, models, datasets and binaries retain their upstream rights and licenses; inclusion in a catalog does not grant redistribution rights.
