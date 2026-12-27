# Knowledge, Dataset and Graph Engineering
**Document ID:** JRY-KDG-0001 · **Version:** 1.0.0

## 1. Authority model

EKTA owns canonical engineering taxonomy, concept IDs and specialist atlas content already established. JARYAN owns orchestration, runtime evidence, artifact lineage and cross-product integration contracts. Domain datasets remain with their declared domain owner. Generated graph/search/vector indexes are projections, not independent truth.

## 2. Knowledge lifecycle

`DISCOVER → SOURCE REVIEW → EXTRACT → ATOMIZE → CLASSIFY → LINK → EVIDENCE REVIEW → PUBLISH → MAINTAIN`

Each record stores stable ID, canonical title, aliases, definition, scope/exclusions, classification facets, source claims, evidence, typed relations, implementation references, schema version and change history.

## 3. Dataset lifecycle

`REGISTER → PROFILE → RIGHTS REVIEW → VALIDATE → CLEAN → NORMALIZE → ANNOTATE → VERSION → SPLIT → EVALUATE → PUBLISH`

Record dataset owner, purpose, population/grain, schema, collection method, license/consent, privacy class, transformations, quality metrics, split strategy, immutable version and digest. Raw data is immutable; transformations produce new versioned datasets.

## 4. Graph model

Node types include concept, domain, system, module, capability, product, service, agent, harness, workflow, source, dataset, model, artifact, release, requirement, test and evidence.

Relation families include:
- classification: `classified_as`, `broader_than`, `narrower_than`;
- composition: `contains`, `composes`, `part_of`;
- dependency: `depends_on`, `requires`, `implements`, `uses`;
- interface: `exposes`, `consumes`, `compatible_with`;
- provenance: `derived_from`, `sourced_from`, `generated_by`;
- assurance: `verified_by`, `evaluated_by`, `contradicted_by`;
- lifecycle: `supersedes`, `migrated_to`, `released_as`.

These are proposed relation labels for JARYAN graph schemas. Existing EKTA relation IDs remain authoritative inside EKTA-owned graph data; mapping requires a crosswalk.

## 5. Graph validation

- Every node ID is unique and typed.
- Every edge has source, target, predicate, provenance and schema version.
- Endpoints resolve or are explicitly marked external/unresolved.
- Inverse/symmetric semantics are declared rather than inferred.
- Cycles are allowed only for relation families where cycles are meaningful.
- Derived graph snapshots record source revision, generation tool/version and digest.
- Duplicate entities are resolved through alias/equivalence records; never silently collapse records.

## 6. Search and retrieval

Search indexes, embeddings, vector stores and caches are rebuildable. Every retrieved claim must retain a pointer to the canonical record and source evidence. Retrieval score is not evidence quality. Sensitive datasets and private project scopes must be filtered before indexing and retrieval.
