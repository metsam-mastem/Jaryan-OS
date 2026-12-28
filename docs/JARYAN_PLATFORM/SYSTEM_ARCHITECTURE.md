# JARYAN — System Architecture
**Document ID:** JRY-ARCH-0001 · **Version:** 1.0.0 · **Status:** TARGET ARCHITECTURE

## 1. Architecture model

JARYAN is a federated modular monolith at the product level, with explicit bounded contexts and adapter-based execution. It is not a collection of unrelated top-level folders and is not initially a microservice fleet. Modules may be independently packaged and deployed when justified by trust, scaling, platform or lifecycle requirements.

Five architectural planes are defined:

1. **Experience plane:** web, Android, desktop, CLI, graph, spatial and agent interfaces.
2. **Production plane:** intake, research, design, build, execution, test, packaging and release workflows.
3. **Capability plane:** capability manifests, registry, compatibility, adapters, runtime and orchestration.
4. **Knowledge and data plane:** canonical knowledge, datasets, graph, indexes, memory, evidence and provenance.
5. **Control plane:** identity, policy, approvals, audit, resource budgets, observability, lifecycle and release governance.

The planes are logical responsibilities, not mandatory separate deployments.

## 2. Input → processing → output system

```mermaid
flowchart LR
  subgraph INPUT[01 · INPUT]
    I1[Human intent / problem]
    I2[Files / repositories / APIs]
    I3[Research / sources]
    I4[Events / telemetry / devices]
    I5[Datasets / models / assets]
  end
  subgraph INTAKE[02 · INTAKE AND VALIDATION]
    V1[Identity and scope]
    V2[Quarantine and safety]
    V3[Format and schema detection]
    V4[Provenance and rights]
    V5[Normalization and deduplication]
  end
  subgraph PROCESS[03 · PROCESSING]
    P1[Knowledge engineering]
    P2[Data and graph engineering]
    P3[Design and computation]
    P4[Harness / agent / workflow]
    P5[Build / simulation / execution]
    P6[Test / evaluate / verify]
  end
  subgraph OUTPUT[04 · OUTPUT]
    O1[Knowledge and documentation]
    O2[Datasets / graph / indexes]
    O3[Models / evaluations]
    O4[Software / services / applications]
    O5[Harnesses / workflows / agents]
    O6[Engineering / media artifacts]
    O7[Packages / releases / deployments]
  end
  I1-->V1
  I2-->V2
  I3-->V4
  I4-->V3
  I5-->V2
  V1-->V2-->V3-->V4-->V5
  V5-->P1
  V5-->P2
  V5-->P3
  V5-->P4
  P4-->P5
  P1-->P6
  P2-->P6
  P3-->P6
  P5-->P6
  P6-->O1
  P6-->O2
  P6-->O3
  P6-->O4
  P6-->O5
  P6-->O6
  O4-->O7
  O5-->O7
  O6-->O7
  O7-.telemetry / feedback.->P1
```

## 3. Cross-cutting control plane

Every stage is subject to:
- principal identity and project/workspace scope;
- default-deny policy and capability-level authorization;
- explicit approval for sensitive writes, external publication, deployment, payments, secrets, device control and destructive operations;
- resource/time/concurrency budgets and cancellation;
- structured logs, traces, metrics and correlation IDs;
- immutable or append-only evidence events;
- source/license/provenance checks;
- failure handling, retry policy and recovery.

## 4. Core bounded contexts

| Context | Owns | Must not own |
|---|---|---|
| Workspace & Experience | UI, sessions, layouts, project navigation | Execution policy or domain data truth |
| Project & Product Registry | Product identity, lifecycle, requirements and portfolio links | Runtime implementation |
| Capability Registry | Capability identity, manifest, version and compatibility | Runtime secrets or implicit grants |
| Runtime Fabric | Process/WASM/language/model/simulation adapters | Product-specific business rules |
| Workflow Orchestration | DAG/state machine, scheduling, retries, checkpoints | Independent permission authority |
| Agent Runtime | Agent identity, task envelope, planning and delegation | Self-issued privileges |
| Harness Factory | Harness templates, composition, generated harness artifacts and validation | A second runtime, registry or policy authority |
| Knowledge Engineering | Taxonomy references, concepts, atlases, graph semantics | Duplicate canonical EKTA IDs |
| Data Engineering | Dataset lifecycle, schemas, quality, lineage and transforms | Untracked raw data |
| Research & Acquisition | Source discovery, rights review, pinning and acquisition records | License assumptions or silent execution |
| Build & Release | Build recipes, SBOM, signatures, packages, release channels | Claims unsupported by evidence |
| Assurance & Observability | Tests, evaluations, evidence, traces and quality gates | Mutating production without authorization |

## 5. Dependency direction

Default dependency direction:
`Experience → Application Services → Domain Contracts → Shared Schemas`
Adapters implement ports owned by the consuming context. Cross-domain workflows are composed through orchestration contracts. Domain internals must not import another domain's private implementation. Circular dependencies are invalid.

## 6. Deployment profiles

- **LOCAL:** one host, local storage and local execution; network denied by default.
- **OFFLINE:** all required artifacts are pre-acquired and digest-verified; no network dependency at runtime.
- **HYBRID:** local core with explicitly enabled remote model/build/research adapters.
- **DISTRIBUTED:** multiple execution nodes with authenticated identity, trust, scheduling and evidence federation.
- **ENTERPRISE:** centrally governed identity, policy, registry, audit, tenancy and release promotion.

These profiles share contracts; they are not separate products.

## 7. Host operating-system boundary

Jaryan OS v0.x is a user-space operating environment over existing Linux/Windows/Android hosts. The host kernel, drivers, filesystem and process isolation remain external dependencies. A dedicated distribution or kernel track requires a separate feasibility decision, hardware matrix, security model, upgrade/recovery design and release gates.

## 8. Artifact lifecycle and typed outputs

All durable outputs use the shared [Artifact Lifecycle Contract](ARTIFACT_LIFECYCLE.md) and [Artifact Manifest Schema](../../schemas/jaryan-artifact-manifest.schema.json). The artifact-type registry distinguishes knowledge, source, dataset, graph, model, software, harness, engineering, media, evidence and release outputs. Domain payload schemas remain owned by their respective bounded contexts.

## 9. Quality attributes

Modularity, low-resource operation, offline resilience, interoperability, portability, isolation, recoverability, accessibility, Persian RTL/English LTR, deterministic validation, observability, backward-compatible contracts and low operating cost.
