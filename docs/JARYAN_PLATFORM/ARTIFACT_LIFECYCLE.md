# JARYAN Artifact Lifecycle and Data Contracts
**Document ID:** JRY-DATA-ART-0001  
**Version:** 1.0.0  
**Status:** Architecture contract

## 1. Purpose and ownership

This contract defines how every durable output is classified, identified, validated, stored, transformed, reused and released. It applies to source snapshots, knowledge records, datasets, graph exports, model packages, software, services, harnesses, engineering files, media, evidence and release bundles.

The artifact manifest is the common envelope; domain-specific schemas remain authoritative for the artifact payload. The manifest does not replace EKTA knowledge schemas, dataset schemas, model cards, SBOM formats or release metadata.

## 2. Artifact classes

| Class | Typical payload | Canonical authority |
|---|---|---|
| SOURCE | Repository pin, webpage capture, file, API response | Source acquisition registry |
| KNOWLEDGE | Concept, method, standard, atlas, engineering record | EKTA / knowledge registry |
| DATASET | Raw, normalized, annotated, benchmark, evaluation set | Dataset registry |
| GRAPH | Typed nodes, edges, graph snapshots and indexes | Graph schema + graph registry |
| MODEL | Weights, tokenizer, adapter, runtime config, evaluation | Model registry |
| SOFTWARE | Source tree, library, CLI, application, service, plugin | Product/module registry |
| HARNESS | Manifest, workflow, capability bindings, evaluation suite | Harness registry |
| ENGINEERING | CAD, EDA, BOM, simulation, firmware, drawings | Domain engineering registry |
| MEDIA | Image, vector, audio, video, animation, 3D scene | Media asset manifest |
| EVIDENCE | Test, trace, benchmark, audit, SBOM, signature | Evidence registry |
| RELEASE | Immutable target-specific distribution bundle | Release registry |

## 3. Lifecycle state machine

`DISCOVERED → QUARANTINED → IDENTIFIED → VALIDATED → NORMALIZED → CLASSIFIED → ACCEPTED → VERSIONED → PUBLISHED`

Alternative terminal or holding states:
- `REJECTED`: invalid, unsafe, unauthorized or unusable input.
- `HELD`: rights, provenance, privacy or owner decision unresolved.
- `SUPERSEDED`: a newer accepted version exists; preserve the old record.
- `REVOKED`: distribution/use is withdrawn under an explicit governance decision.
- `ARCHIVED`: retained for traceability, not active consumption.

Transitions require an actor, timestamp, reason and evidence reference. State changes never erase prior versions or provenance.

## 4. Input envelope

Every intake event records:
- input ID, declared input class, source locator and acquisition timestamp;
- requesting principal, project/workspace scope and intended purpose;
- media type, byte size, encoding and cryptographic digest when bytes exist;
- source revision/pin, origin and chain of custody;
- license/rights status and privacy/safety classification;
- validation profile, quarantine location and acceptance decision.

Untrusted content is data, never executable instruction. Archive extraction, parsers, converters and model loaders run under resource and capability limits.

## 5. Processing contract

Every transformation is a versioned operation with:
- operation ID and implementation/version;
- typed input artifact IDs and typed output artifact IDs;
- configuration digest and dependency/toolchain pins;
- execution principal, policy decision, resource budget and runtime profile;
- start/end time, status, logs/traces and failure classification;
- validation/evaluation results and reproducibility metadata.

A transform may create multiple outputs. Each output must point back to all inputs and the transform that produced it.

## 6. Output manifest requirements

The shared manifest schema is `schemas/jaryan-artifact-manifest.schema.json`. It binds:
- identity: artifact ID, class, type ID, name and semantic version;
- lifecycle: state and timestamps;
- production: producer module/product, operation and source revision;
- lineage: input artifact IDs, source IDs and parent versions;
- storage: canonical URI/path, media type and byte length;
- integrity: algorithm and digest;
- rights: license, attribution and redistribution decision;
- assurance: validation profile, evidence references and result;
- release: target profile, compatibility and distribution channel when applicable.

Payload-specific metadata belongs in a typed extension and must not be added as arbitrary unvalidated top-level fields.

## 7. Storage and directory placement

- `sources/`: acquired upstream materials and pinned source snapshots.
- `data/`: raw/normalized/annotated datasets and manifests.
- `encyclopedia/`, `taxonomy/`, `docs/ATLAS_OF_ATLASES/`: canonical knowledge and atlas content.
- `maps/`: graph source snapshots and generated graph exports.
- `models/`: model metadata and locally managed model assets; large weights require explicit storage policy.
- `projects/`: product-owned source, configuration and project artifacts.
- `build/`: reproducible intermediate build outputs; never canonical source.
- `dist/` or release assets: immutable distribution outputs.
- `evidence/`: validation, test, provenance and assurance records.

Existing directories are not bulk-moved by this contract. A path is canonical only when its owning registry says so.

## 8. Knowledge, dataset and graph promotion

A source does not become canonical knowledge or a training dataset merely because it was downloaded.

Promotion sequence:
1. verify origin, rights, integrity and acquisition scope;
2. parse and normalize into a typed staging representation;
3. validate schema, quality, duplicates and sensitive content;
4. attach provenance and lineage;
5. review semantic correctness and domain ownership;
6. publish a versioned knowledge/dataset/graph record;
7. record the resulting artifact ID and digest in the registry.

Training/evaluation datasets additionally require task definition, split policy, leakage checks, annotation provenance and a usage/license decision.

## 9. Release binding

A release is a manifest-bound set, not just a ZIP or binary. It must identify:
- product/module and release profile;
- source commit and build recipe;
- target platform and compatibility;
- dependency lock and SBOM;
- tests, security/quality checks and known limitations;
- payload digests, signatures where supported, license inventory;
- install, upgrade, rollback and recovery instructions.

A release may target source, runtime, application, service, harness, knowledge, dataset, model, engineering or media layers. The release profile registry defines required evidence for each class.

## 10. Acceptance gates

- no untyped durable artifact;
- no accepted artifact without provenance and integrity metadata when bytes exist;
- no dataset/knowledge promotion without rights and quality review;
- no release without source-to-binary traceability and target-specific verification;
- no silent overwrite: new versions supersede old versions;
- no PASS label without a recorded test/evidence reference.

## 11. Feedback loop

Operational telemetry, defect reports, user corrections and evaluation results enter the same intake contract. They may become new tests, knowledge updates, dataset candidates or product requirements only after review. The learning loop is controlled and traceable, not an unrestricted self-modifying runtime.
