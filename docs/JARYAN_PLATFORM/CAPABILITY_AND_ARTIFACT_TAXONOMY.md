# Capability, Product and Artifact Classification
**Document ID:** JRY-TAX-0001 · **Version:** 1.0.0

## 1. Entity classes — do not conflate

| Entity | Definition | Typical repository location |
|---|---|---|
| Ecosystem | Overall coordinated product and governance scope | root charter and architecture |
| Platform | Shared capabilities used by multiple products | runtime, orchestration, shared schemas |
| Operating environment | User-facing and execution environment | apps, runtime, projects/jaryan-os |
| Application | User-facing packaged software | apps/, projects/ |
| Service | Independently invocable network/local service | runtime service module or projects/<service> |
| Library / SDK | Reusable code without standalone user workflow | packages or language-native module |
| Tool / CLI | Bounded developer/operator utility | tools/, scripts/ or owned project |
| Agent | Identity-bound planner/worker using authorized capabilities | orchestration/agents.yml and agent runtime |
| Harness | Governed execution wrapper that binds task, tools, policy, context and evaluation | harness factory manifests/artifacts |
| Workflow | Versioned graph of steps, control nodes and typed artifacts | workflows/ and orchestration/ |
| Knowledge atlas | Curated domain knowledge with schema, taxonomy, sources and graph links | docs/, encyclopedia/, registry/ |
| Dataset | Versioned collection of data instances with schema and lineage | data/ plus manifests |
| Model | Versioned inference/compute artifact | AI Foundry/model registry and external store |
| Integration / adapter | Boundary to an external system or runtime | integrations/, plugins/ |
| Factory | Repeatable pipeline that creates or transforms products/artifacts | docs/<factory>/, tools and runtime owners |
| Release | Immutable distribution record for a target and version | GitHub Releases, manifests, build artifacts |

## 2. Product maturity

`IDEA → DISCOVERY → SPECIFIED → DESIGNED → IMPLEMENTED → TESTED → VALIDATED → RELEASED → OPERATED → DEPRECATED`

Each state transition requires evidence. A proposal is not an implementation; an implementation is not a validated product; a release candidate is not a release.

## 3. Artifact families

| Family | Examples | Typical formats |
|---|---|---|
| Knowledge | concept, method, standard, architecture, atlas | MD, YAML, JSON |
| Source/provenance | source record, license review, upstream pin | JSON, CSV, YAML |
| Dataset | raw, normalized, annotated, train/validation/test, benchmark | CSV, JSONL, Parquet, image/audio corpora |
| Graph | node/edge records, graph snapshot, traversal index | JSON, JSONL, GraphML, RDF |
| Model | weights, tokenizer, adapter, evaluation result | safetensors, ONNX, GGUF, JSON |
| Software | source, library, CLI, app, service, plugin, agent | source tree, wheel, JAR, APK, EXE, WASM |
| Harness/workflow | harness manifest, workflow DAG, policy bindings, evaluation pack | YAML, JSON, source package |
| Engineering | CAD, EDA, BOM, simulation, firmware, drawings | STEP, STL, FCStd, KiCad, CSV, ELF/BIN |
| Media | image, vector, audio, video, animation, 3D scene | PNG, SVG, WAV, FLAC, MP4, GLB |
| Evidence | test report, trace, benchmark, SBOM, signature, audit | JUnit XML, JSON, SARIF, SPDX, CycloneDX |
| Release | install bundle, container, portable archive, OTA package | ZIP, TAR, OCI, APK, EXE, PWA |

## 4. Classification dimensions

Each entity may have independent facets: domain, subdomain, system layer, lifecycle, entity type, artifact type, execution locality, deployment target, evidence state, trust level, license, owner and maturity. These dimensions are orthogonal; do not encode all of them in directory nesting.

## 5. Stable naming

- IDs: immutable, lowercase namespace + bounded context + sequence where appropriate.
- Paths: lowercase kebab-case for new generic paths; preserve language/tool-required casing.
- Versions: SemVer for independently versioned contracts/modules; date-stamped snapshots for inventories.
- Branches: one approved namespace vocabulary; no new `feature/` aliases where `feat/` is canonical.
\n\n## 4. Canonical artifact envelope\n\nEvery durable artifact uses the shared [JARYAN Artifact Manifest Schema](../../schemas/jaryan-artifact-manifest.schema.json) and lifecycle rules in [Artifact Lifecycle](ARTIFACT_LIFECYCLE.md). Artifact-family registries and payload-specific schemas remain authoritative for their own fields.\n