# Multi-Domain Knowledge Atlas Architecture

Status: PROPOSED architecture model; existing EKTA taxonomy and Atlas of Atlases remain authoritative until reviewed.

## 1. Design principle

Use a federated collection of domain knowledge trees connected by a typed graph. A tree provides navigable hierarchy within one classification axis. A graph expresses many-to-many relationships across domains, systems, concepts, methods, sources, artifacts and implementations. Do not force all knowledge into one giant parent-child hierarchy.

## 2. Independent classification axes

| Axis | Question answered | Example |
|---|---|---|
| Knowledge domain | Which discipline owns the concept? | Electronics, aerospace, computer science |
| Subdomain | Which specialist field? | Avionics, embedded systems, computer vision |
| Abstraction layer | At what technical level? | Physical, component, subsystem, system, platform, application |
| Lifecycle phase | Which engineering activity? | Research, requirements, design, analysis, simulation, build, test, operation, maintenance |
| Knowledge type | What kind of record? | Concept, method, standard, architecture, algorithm, material, tool |
| Artifact type | What deliverable is represented? | Source code, CAD, dataset, model, image, binary, report |
| Evidence state | How strongly is it supported? | Proposed, researched, verified, implemented, validated |
| Provenance | Where did it originate? | Primary source, upstream repository, measurement, experiment, authored record |

These axes must not be collapsed into one hierarchy. Preserve existing EKTA taxonomy IDs and controlled vocabularies; add crosswalks through reviewed schema changes.

## 3. Initial domain tree federation

Knowledge Atlas
├── Formal and Computational Sciences
│   ├── Mathematics
│   │   ├── Algebra / Analysis / Geometry / Topology
│   │   ├── Probability / Statistics / Optimization
│   │   └── Numerical and Symbolic Computation
│   ├── Computer Science
│   │   ├── Algorithms / Data Structures / Complexity
│   │   ├── Programming Languages / Compilers
│   │   ├── Operating Systems / Distributed Systems
│   │   ├── Databases / Search / Knowledge Graphs
│   │   └── Security / Networking / Formal Methods
│   └── Physics and Materials Science
├── Engineering Sciences
│   ├── Electrical and Electronics
│   │   ├── Analog / Digital / Power / RF
│   │   ├── PCB / Semiconductor / Embedded / Firmware
│   │   └── Instrumentation / Control / Signal Processing
│   ├── Mechanical and Manufacturing
│   │   ├── Mechanics / Thermofluids / Materials
│   │   ├── CAD / CAE / CAM / Metrology
│   │   └── Additive / Subtractive / Process Engineering
│   ├── Aerospace and Avionics
│   │   ├── Airframes / Propulsion / Flight Mechanics
│   │   ├── Avionics / Navigation / Communications
│   │   └── Guidance / Control / Verification
│   ├── Robotics and Mechatronics
│   └── Civil, Energy and Environmental Systems
├── Software and AI Systems
│   ├── Software Architecture and Product Engineering
│   ├── AI / ML / Inference / Multimodal
│   ├── Agents / Orchestration / Tool Interfaces
│   ├── Data Engineering / RAG / Memory
│   └── Reliability / Security / Evaluation
├── Design and Media Engineering
│   ├── Graphics / Typography / Color / Imaging
│   ├── Audio / DSP / Music Technology
│   ├── Animation / Video / 3D / Simulation
│   └── Printing / Packaging / Production
└── Product and Operations Systems
    ├── Product Development / Industrialization
    ├── Commerce / Finance / Supply Chain
    ├── Education / Documentation / Knowledge Transfer
    └── Standards / Quality / Safety / Compliance

This is an initial navigation proposal, not a claim of exhaustive coverage. Specialist atlases own deep content. Atlas of Atlases stores identity, scope, maturity, crosswalks and relations rather than copying all content.

## 4. Canonical record model

Each knowledge record should carry:
- stable record ID and record type;
- canonical title and aliases;
- domain and subdomain identifiers;
- applicable abstraction layers and lifecycle phases;
- summary, definition, scope and exclusions;
- source/provenance references;
- evidence claims and confidence rationale;
- typed relations to concepts, systems, methods, standards and artifacts;
- implementation references and exact source revisions;
- status per maturity dimension;
- schema version and change history.

## 5. Typed graph relation families

- Taxonomic: broader-than, narrower-than, classified-as.
- Semantic: related-to, contrasts-with, equivalent-to, alias-of.
- Engineering: depends-on, implements, realizes, composes, interfaces-with.
- Evidence: supported-by, measured-by, derived-from, contradicted-by.
- Lifecycle: supersedes, migrated-to, validated-by, deployed-as.
- Resource: uses-library, uses-dataset, uses-model, produces-artifact.

Use only predicates already present in canonical EKTA relation registries unless a schema/registry change is reviewed. The labels above are conceptual examples, not permission to insert new predicate IDs.

## 6. Atlas module maturity

Track separately:
- content maturity;
- source/evidence maturity;
- schema/registry maturity;
- graph integration maturity;
- search/index maturity;
- runtime maturity;
- implementation/test maturity;
- operational maturity.

A documented atlas is not automatically implemented. A graph edge is not automatically verified. A source URL is not proof of acquisition or license rights.

## 7. Quality and duplication controls

Before creating a new atlas or concept:
1. search canonical registries and existing records;
2. compare scope and ownership, not just titles;
3. check aliases and stable IDs;
4. classify overlap as reuse, extension, adapter, federation or genuine new bounded context;
5. record crosswalks and provenance;
6. validate schema and graph integrity;
7. test navigation and generated projections.

## 8. Implementation sequence

1. Reconcile current root paths and registry ownership.
2. Validate existing taxonomy and Atlas of Atlases schemas.
3. Build a deterministic domain-to-atlas crosswalk.
4. Build source, artifact and implementation relation maps.
5. Extend search only after file-classification, privacy and parsing rules.
6. Extend graph nodes/edges only from typed schemas and validated sources.
7. Add domain explorers and cross-domain traversal.
8. Measure coverage, unresolved relations, duplication and retrieval quality.
