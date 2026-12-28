# JARYAN — Engineering and Production Superfactory

**فارسی:** جریان (JARYAN) — ابرکارخانه مهندسی، دانش، نرم‌افزار و تولید دیجیتال  
**English:** JARYAN — Engineering & Production Superfactory  
**Repository:** `metsam-mastem/Jaryan-OS`  
**Charter:** [System Charter](SYSTEM_CHARTER.md) · **Architecture:** [System Architecture](SYSTEM_ARCHITECTURE.md)

JARYAN is a modular, evidence-driven environment for turning intent, knowledge, sources, data and engineering resources into validated products and reusable capabilities. It combines a universal workbench, operating/runtime fabric, intelligent harness factory, agent/workflow orchestration, knowledge and data engineering, domain production lines and release engineering.

## Product identity

JARYAN is the ecosystem and product identity. Jaryan OS is the operating environment and capability fabric. EKTA is the engineering knowledge and evidence subsystem. Factories are repeatable production systems that compose modules through explicit contracts.

## Navigation

| Area | Definition | Main references |
|---|---|---|
| Product identity | Mission, scope, principles and boundaries | [Charter](SYSTEM_CHARTER.md), [Identity ADR](../REPOSITORY_ARCHITECTURE/ADR-JOS-IDENTITY-0001.md) |
| System architecture | Planes, bounded contexts and deployment profiles | [Architecture](SYSTEM_ARCHITECTURE.md) |
| Input/processing/output | Intake contracts and processing pipelines | [I/O Model](INPUT_PROCESSING_OUTPUT_MODEL.md) |
| Classification | Product, service, software, knowledge and artifact types | [Taxonomy](CAPABILITY_AND_ARTIFACT_TAXONOMY.md) |
| Knowledge engineering | Knowledge trees, datasets, graph and lineage | [Knowledge/Data/Graph](KNOWLEDGE_DATA_GRAPH_ENGINEERING.md) |
| Harness Factory | Task/tool/agent/workflow/domain/product harnesses | [Harness Factory](HARNESS_FACTORY_ARCHITECTURE.md) |
| Release engineering | Release types, targets, evidence and channels | [Release Model](RELEASE_ENGINEERING.md) |
| Repository evolution | Safe structural migration and clean code | [Migration Plan](REPOSITORY_MIGRATION_PLAN.md) |
| Delivery sequencing | Phases and acceptance gates | [Roadmap](ROADMAP.md) |
| Artifact lifecycle | Typed manifest, lineage, promotion and immutable output rules | [Artifact Lifecycle](ARTIFACT_LIFECYCLE.md), [Manifest Schema](../../schemas/jaryan-artifact-manifest.schema.json) |\n| Machine-readable model | Module and artifact registries | [Module Registry](../../registry/jaryan-modules.json), [Product Registry](../../registry/jaryan-products.json), [Artifact Taxonomy](../../registry/jaryan-artifact-types.json), [Release Profiles](../../registry/jaryan-release-profiles.json), [Graph](../../maps/jaryan-system-graph.json), [Validator](../../tools/validate_jaryan_architecture.py) |

## End-to-end flow

`INTAKE → VALIDATE → CLASSIFY → DESIGN → COMPOSE → EXECUTE → VERIFY → PACKAGE → RELEASE → LEARN`

Every stage has an owner, schema, policy boundary, evidence output and lifecycle state.

## Existing work reused

- JARYAN OS foundation: `projects/jaryan-os/`
- JARYAN Workstation: `projects/jaryan-workstation/`
- Universal Workbench: `docs/UNIVERSAL_WORKBENCH/`
- EKTA knowledge and evidence: `encyclopedia/`, `taxonomy/`, `registry/`, `docs/ATLAS_OF_ATLASES/`
- Agent and plugin orchestration: `docs/AGENT_ECOSYSTEM/`, `docs/PLUGIN_ORCHESTRATION/`, `orchestration/`
- AI Platform and AI Foundry: `docs/AI_PLATFORM_RUNTIME/`, `docs/AI_FOUNDRY/`
- Product and invention factories: `docs/INVENTION_FACTORY/`, `docs/ROBOTICS_MANUFACTURING_FACTORY/`
- Source/resource acquisition: `SOURCE/`, `sources/`, `resources/`, `references/`

Existing module ownership and status remain authoritative. This architecture is a classification and integration layer, not a declaration that all referenced components are complete.
