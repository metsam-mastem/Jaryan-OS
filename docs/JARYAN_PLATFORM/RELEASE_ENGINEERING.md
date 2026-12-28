# Release Engineering and Distribution Model
**Document ID:** JRY-REL-0001 · **Version:** 1.0.0

## 1. Release unit\n\nEvery release payload is bound to the shared [Artifact Manifest Schema](../../schemas/jaryan-artifact-manifest.schema.json). Release class requirements are defined by [Release Profiles](../../registry/jaryan-release-profiles.json), and lifecycle/promotion semantics by [Artifact Lifecycle](ARTIFACT_LIFECYCLE.md).

A release is an immutable, versioned set of artifacts for a declared product/module, target platform, execution layer and distribution channel. A Git tag alone is not a complete release record.

## 2. Release dimensions

- Product/module identity and semantic version.
- Release class: source, library, CLI, service, application, runtime, harness, workflow, atlas, dataset, model, engineering package or media package.
- Target: Linux, Windows, Android, Web/PWA, WASM, OCI/container, hardware/firmware or platform-neutral.
- Layer: kernel/host integration (deferred), runtime, platform service, app/client, data/knowledge, model, harness or workflow.
- Channel: experimental, nightly, alpha, beta, release-candidate, stable, LTS or internal.
- Compatibility: host OS, CPU architecture, ABI, runtime, API/schema versions and dependencies.
- Distribution: GitHub Release, package registry, OCI registry, app store, direct archive, local/offline bundle or deployment endpoint.

## 3. Release pipeline

`SPECIFY → BUILD → TEST → SCAN → SBOM → SIGN → PACKAGE → VERIFY → STAGE → APPROVE → PUBLISH → DEPLOY → MONITOR → ROLLBACK/RETIRE`

No publish/deploy action occurs without the required approval and release policy.

## 4. Required release evidence

Source commit and tag; build recipe and toolchain versions; dependency lock; artifact manifest; SHA-256; SBOM; license/notice inventory; unit/contract/integration/acceptance results; security scan; compatibility matrix; provenance/attestation; changelog; installation/upgrade/rollback instructions; known limitations.

## 5. Release channels

| Channel | Meaning | Promotion gate |
|---|---|---|
| EXPERIMENTAL | exploratory output | origin and safety classification |
| NIGHTLY | automated development snapshot | build and smoke checks |
| ALPHA | early functional integration | module tests and known-issue record |
| BETA | feature-complete candidate | acceptance, compatibility and security review |
| RC | release candidate | reproducible build and release evidence |
| STABLE | supported production release | approval, signatures, SBOM and rollback |
| LTS | maintained stable line | support policy and maintenance capacity |

## 6. Target-specific package classes

- Android: APK/AAB, signing metadata, ABI/API matrix, permissions and install/upgrade tests.
- Windows: MSIX/EXE/portable ZIP, architecture, signing, install/uninstall and rollback tests.
- Web/PWA: static bundle, manifest, service worker, offline behavior and deployment metadata.
- Linux: AppImage/deb/rpm/tarball or OCI image, system dependencies and service units.
- Runtime/harness: versioned package, capability manifest, policy profile and compatibility matrix.
- Knowledge/data: versioned archive, schemas, lineage, license, digest and import validation.
- Model: immutable upstream revision, weight hashes, tokenizer/config, license and hardware profile.

## 7. Separation of release maturity

A project may have a documented release plan without a build pipeline; a pipeline may build artifacts without a stable release; a published package may not be production-supported. Record these independently.
