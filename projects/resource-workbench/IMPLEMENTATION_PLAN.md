# JRW — Implementation Plan

## Delivery stages

| Stage | Deliverable | Acceptance gate |
|---|---|---|
| S0 | Architecture, schemas, policy and integration map | Schema validation; no duplicate authorities |
| S1 | Mobile-first local explorer; JSON import; project planner; dry-run | Import/validation/duplicate/budget tests; no network writes |
| S2 | SQLite queue, event ledger, worker supervisor, desired/observed state | Restart/recovery/cancel/drain/failure-injection tests |
| S3 | SOURCE GitHub snapshot adapter | Pinned commit, bounded batch, license-review gate, SHA-256 |
| S4 | RAKE generic artifact adapter | Resume, byte caps, checksum, safe extraction, cache reuse |
| S5 | GitHub metadata branch sync and release/revision monitor | Non-destructive commits, PR-only publication, reconciliation |
| S6 | ChatGPT/MCP/API client and UAPGE packaging | Contract tests, scoped permissions, Android/Windows/Linux QA |

## First implementation vertical slice

1. Read existing ESIA, Design Resource Atlas and SOURCE registries without copying their canonical records.
2. Import a JSON batch containing GitHub repositories and generic HTTP resources.
3. Produce a plan-only report: canonical identity, pinned revision, license state, duplicates, expected/unknown size and policy blockers.
4. Require explicit project-scoped approval.
5. Queue jobs and persist state in SQLite.
6. Delegate GitHub snapshots to SOURCE and generic assets to RAKE.
7. Stream progress from worker events; verify SHA-256 and store only artifact references in Git.
8. Commit compact metadata/report changes to a dedicated branch and open a draft PR. Never write bulk archives into the main repository.

## Deployment profiles

- **Android / Termux:** control UI and low-concurrency worker; no root, no flashing, storage permission and battery/network limits respected.
- **Windows/Linux workstation:** preferred persistent worker for large source catalogs, templates and media.
- **GitHub Actions:** scheduled metadata discovery and validation; ephemeral job execution only for bounded CI tasks, never as the durable archive.
- **Optional remote storage:** only through a configured adapter with verified retention and restore.

## Non-goals for first release

- A replacement Git client or GitHub clone.
- Mirroring every repository or all of GitHub.
- Downloading every Figma community file or paid template.
- Scraping authenticated services or bypassing terms, rate limits or access controls.
- Running installers, package scripts, arbitrary code or downloaded agents.
- Replacing the Workstation API, SOURCE registry, RAKE cache or Plugin Orchestration.

## Initial curated intake domains

Software and runtimes; developer tools; AI/ML and model tools; Android/Windows/Linux apps; electronics/EDA/embedded; CAD/CAE/BIM/GIS; robotics/industrial automation; game engines; graphics/3D; UI kits and design systems; web templates; Figma resources; motion/animation/video/audio; documentation and standards; datasets; build toolchains; deployment templates for Vercel, Supabase and similar providers.

Every domain is a discovery category, not an instruction to mirror all items. Admission requires identity, source, license/terms, size, platform, revision and value review.
