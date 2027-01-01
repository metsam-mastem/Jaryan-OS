# JRW — Acceptance Tests

Status of all tests in this document: **NOT RUN**. They become executable gates with the corresponding implementation stage.

## Intake and planning
- Valid JSON batch imports with stable IDs.
- Invalid schema, oversized body, malformed URL, duplicate ID and unsupported source type are rejected.
- GitHub URL variants normalize to one canonical repository identity.
- Missing immutable revision is surfaced as a planning warning, not silently treated as pinned.
- Unknown size remains unknown; project progress is not fabricated.
- Duplicate bytes are identified by SHA-256 after acquisition; same-name resources are not merged.

## Rights and policy
- Public repository with no license metadata becomes NOASSERTION / REVIEW_REQUIRED.
- Local acquisition approval does not imply redistribution approval.
- Paid Figma/template resources are blocked unless item-specific terms authorize the intended use.
- Hosted service references are catalogued without attempting to download service internals.
- Approval is scoped to project, resource set, policy version and purpose.

## Worker and queue
- Start/stop is idempotent.
- STOPPED means no new jobs accepted; active transfer drains or checkpoints.
- Worker crash recovers expired leases without duplicating completed artifacts.
- Cancel prevents future retries and preserves already verified blobs.
- Retry budget, concurrency and storage quota are enforced.
- Two workers cannot claim the same active lease.

## Acquisition and integrity
- GitHub adapter pins exact commit and enforces per-repository/total byte budgets.
- RAKE adapter uses resumable transfers and SHA-256 content addressing.
- Checksum mismatch produces FAIL and quarantines the artifact.
- Redirect to private/link-local/metadata address is blocked.
- Archive traversal, symlink, hardlink, special-file and archive-bomb fixtures are rejected.
- No downloaded code is executed during acquisition.

## UI/API
- Mobile viewport supports project import, queue controls and worker state without horizontal overflow.
- Persian RTL and English LTR fields remain readable.
- Light/dark theme preserves contrast and focus visibility.
- API rejects cross-origin mutations and arbitrary process execution.
- UI state matches persisted API state after refresh/restart.

## Integration and delivery
- Existing ESIA, Design Resource Atlas, SOURCE/RAKE and Workstation files remain unchanged.
- New paths are additive and isolated.
- Metadata sync uses a feature branch and draft PR; main is never written by the worker.
- Exact-head CI is green before a release claim.
- Android Termux, Windows and Linux are tested independently; unsupported capabilities report BLOCKED.
