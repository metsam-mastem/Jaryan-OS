# JRW — Data Model

## Canonical entities

### ResourceRecord
A typed pointer to an upstream resource. It is not a copy of the upstream source.

Required identity fields: `id`, `resource_type`, `canonical_url`, `title`, `source_authority`, `evidence_state`, `license_state`, `acquisition_state`.

Optional technical fields: repository owner/name, immutable revision, default branch, release/tag, platform, package coordinates, asset format, expected size, expected SHA-256, upstream license identifier and source evidence references.

### AcquisitionProject
A user-defined batch of resource records with an ordered or dependency-aware acquisition plan, aggregate budget, approvals, state and report references.

### AcquisitionJob
One idempotent execution request for one resource and one adapter version. It records attempt number, lease, state, byte counters, checksums, timestamps and terminal result.

### Worker
A persistent executor with host/platform identity, capabilities, quota, heartbeat, desired state and observed state. Secrets and access tokens are never part of the worker record.

### ArtifactReference
A content-addressed reference to a locally or remotely stored object: backend, object key, byte size, SHA-256, media type, source revision and verification state.

### EvidenceReference
A pointer to an existing SOURCE/ESIA/Design Atlas evidence item or an exact upstream URL/revision. JRW must not create competing evidence identities.

## Resource types

`github_repository`, `release_asset`, `package`, `ui_template`, `design_file`, `motion_asset`, `graphics_asset`, `documentation`, `dataset`, `model_artifact`, `toolchain`, `hosted_service_reference`, `other`.

A hosted service such as Vercel, Supabase, Lovable, Google AI Studio or Google Flow is not automatically a downloadable source artifact. Store product/API/template references separately from user-owned exports and upstream open-source repositories.

## License and rights states

`UNKNOWN`, `NOASSERTION`, `LICENSE_FOUND_UNREVIEWED`, `REVIEW_REQUIRED`, `LOCAL_ACQUISITION_APPROVED`, `REDISTRIBUTION_APPROVED`, `REJECTED`.

Local archival permission and redistribution permission are separate. A public GitHub repository is not proof of an open-source license. Figma Community files and paid templates require item-specific terms and attribution. User-created Google Flow exports are user assets, not source code.

## Identity and deduplication

Use canonical upstream identity plus immutable revision for source snapshots. Use SHA-256 for byte-level deduplication. Never merge two resources merely because their names are similar. Preserve original IDs and source URLs when aliases are reconciled.

## Persistence authority

- Git: curated manifests, project definitions, policy decisions and compact signed/checksummed reports.
- Existing registries: canonical resource identity and classification.
- SQLite: mutable queue, worker leases, progress events and local operational state.
- Object store: downloaded bytes.
- All SQLite indexes and projections must be rebuildable from Git manifests and event/report exports where practical.
