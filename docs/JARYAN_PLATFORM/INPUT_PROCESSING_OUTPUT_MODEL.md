# Input, Processing and Output Contracts
**Document ID:** JRY-IO-0001 · **Version:** 1.0.0

## 1. Input classes

| Input type | Examples | Required intake metadata |
|---|---|---|
| Intent | request, problem, requirement, objective | actor, scope, timestamp, acceptance criteria |
| Source | URL, repository, paper, standard, API | origin, revision/date, license/rights, access method |
| File/artifact | code, document, CAD, image, audio, video, archive | media type, size, digest, origin, classification |
| Dataset | tabular, text, time-series, image corpus | schema, grain, collection method, consent/license, quality |
| Model | weights, adapter, prompt package | upstream ID, immutable revision, license, runtime, digest |
| Event/telemetry | runtime event, device reading, trace | producer, event schema, sequence/time, trust level |
| Capability request | tool, API, agent, workflow invocation | principal, capability ID/version, input schema, requested scopes |

## 2. Intake state machine

`RECEIVED → IDENTIFIED → QUARANTINED → INSPECTED → RIGHTS_REVIEWED → VALIDATED → NORMALIZED → ACCEPTED`

Terminal states: `REJECTED`, `BLOCKED`, `NEEDS_REVIEW`. No source is silently promoted from discovered to acquired, installed or trusted.

## 3. Validation gates

1. Identity, project scope and actor.
2. File type detection by content as well as extension.
3. Malware/archive/path traversal and decompression-bomb screening where applicable.
4. Schema and encoding validation.
5. License, consent, privacy and redistribution rights.
6. Provenance, immutable revision and digest.
7. Duplicate and near-duplicate analysis with method stated.
8. Data quality, completeness and sensitive-data classification.
9. Approval for execution or publication.

## 4. Processing classes

- **Knowledge processing:** extract → atomize → classify → relate → cite → review → publish.
- **Dataset processing:** profile → validate → clean → normalize → annotate → split → version → evaluate.
- **Graph processing:** identify entities → resolve IDs → type relations → validate endpoints → calculate projections → version snapshot.
- **Software processing:** specify → design → implement → lint → test → package → scan → sign → release.
- **Harness processing:** define task envelope → select template → bind capabilities → set policy → generate → validate → evaluate → package.
- **Engineering processing:** requirements → models/design → simulation/analysis → build/fabricate → inspect → verify → release.
- **Media processing:** ingest → inspect → transform/generate → quality-control → encode/package → publish.

## 5. Output envelope

Every output record must include:
- `artifact_id`, `artifact_type`, `schema_version`;
- `producer_module_id`, `producer_version`, `run_id`;
- input artifact IDs and source revisions;
- output location/URI and media type;
- byte size and SHA-256 where bytes are available;
- license/rights and distribution classification;
- validation/evaluation references;
- created time, status and lifecycle;
- reproducibility metadata and dependency lock.

The common output envelope is implemented by [JARYAN Artifact Manifest Schema](../../schemas/jaryan-artifact-manifest.schema.json); lifecycle transitions and promotion gates are defined in [Artifact Lifecycle](ARTIFACT_LIFECYCLE.md).\n\n## 6. Failure semantics

Errors are typed: `INPUT_INVALID`, `SCHEMA_INVALID`, `RIGHTS_UNCLEAR`, `POLICY_DENIED`, `RESOURCE_LIMIT`, `DEPENDENCY_UNAVAILABLE`, `EXECUTION_FAILED`, `OUTPUT_INVALID`, `EVIDENCE_MISSING`, `INTEGRITY_MISMATCH`. Retry only when the error is classified as retryable. Preserve partial outputs and failure evidence; never report success on timeout or missing verification.
