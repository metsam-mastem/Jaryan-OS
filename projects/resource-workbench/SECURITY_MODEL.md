# JRW — Security Model

## Trust boundaries

1. User-supplied manifests and URLs are untrusted.
2. Upstream READMEs, package metadata, template descriptions and downloaded archives are untrusted data.
3. Worker process is privileged relative to the web UI and must accept only typed, validated job records.
4. GitHub credentials and object-store credentials are secrets; they never enter Git, logs, manifests or browser storage.
5. Downloaded source is data only. It is never executed as part of acquisition or indexing.

## Mandatory controls

- Loopback-only default bind; remote access requires a separately reviewed authenticated deployment profile.
- GitHub least-privilege token/App permissions; read-only for discovery, contents-write only for the metadata branch when explicitly configured.
- Domain allowlist and HTTP(S)-only URLs; block local/private/link-local/metadata IP ranges and DNS rebinding at the worker network boundary.
- Redirect revalidation, response byte caps, timeouts, retry budgets and bounded concurrency.
- Immutable Git commit/release pinning where possible.
- SHA-256 verification; archive validation and safe extraction only into new isolated destinations.
- Path traversal, symlink, hardlink, device-file, archive-bomb and decompression-ratio defenses.
- Per-project and global storage/network budgets.
- Explicit license review and local-acquisition approval; redistribution disabled by default.
- No arbitrary command execution, package installation, build, test, or script invocation in the downloader.
- Append-only audit events, redacted logs, worker leases and stale-job recovery.
- Stop operation drains active transfers and preserves resumable state; it does not delete files.
- Non-destructive updates, backups and rollback for metadata migrations.

## Autonomous operation boundary

Autonomy may discover, normalize, deduplicate, estimate, plan, queue already-approved resources, download approved bytes, verify checksums, retry transient network failures and produce reports.

Autonomy may not approve licenses, redistribute third-party content, execute downloaded code, install software, publish assets, change GitHub branch protection, merge PRs, spend money or expose the local worker to the public internet without a separate explicit authorization.

## Known integration constraints

- Existing SOURCE/RAKE already implements resumable HTTP acquisition, content-addressed SHA-256 storage and safe extraction.
- Existing SOURCE GitHub fetcher resolves repository metadata and pinned commits, bounds repository counts/bytes, downloads snapshots and validates archives.
- JRW must call these engines through narrow adapters and preserve their approval and size controls. Do not fork or reimplement their transfer algorithms.
