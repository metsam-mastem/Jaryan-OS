# Jaryan-OS Repository Byte and Resource Audit

- Audit date: 2026-12-28
- Repository: https://github.com/metsam-mastem/Jaryan-OS
- Branch inspected: `main`
- Commit: `0234cc1ec6ddeffc995e91e15952305893ec5d8b`
- Git tree SHA: `0234cc1ec6ddeffc995e91e15952305893ec5d8b`
- Method: GitHub recursive Git Trees API, tracked-path metadata, blob object IDs and declared blob sizes.
- Result: metadata inventory complete; raw-byte SHA-256 census NOT RUN in this audit execution.

## Executive result

The repository contains source code, engineering documentation, structured data, resource catalogs, visual assets, CAD data, and binary build-support artifacts. The repository currently presents itself as EKTA in its README and documentation, despite the GitHub repository name `Jaryan-OS`. Treat this as a repository identity/documentation mismatch, not evidence that the tracked content is a standalone conventional operating-system kernel.

| Metric | Observed |
|---|---:|
| Recursive Git tree entries | 4,474 |
| Tracked blobs/files | 3,997 |
| Directory entries | 475 |
| Sum of declared blob sizes | 15,385,882 bytes (14.67 MiB) |
| SVG assets | 26 |
| PNG assets | 2 |
| Total raster images | 2 |
| Media/CAD/package candidates matched by extension | 28 |
| Recursive tree truncated | FALSE |

## File-type inventory

Counts and sizes are from Git tree blob metadata. The Git blob object ID is recorded per file in the CSV inventory; it is not a SHA-256 digest of the raw file content.

| Extension | Files | Declared bytes |
|---|---:|---:|
| `.json` | 1,851 | 3,744,079 |
| `.md` | 1,462 | 7,034,218 |
| `.py` | 397 | 2,074,682 |
| `.yml` | 48 | 225,847 |
| `.js` | 31 | 154,825 |
| `.html` | 29 | 251,146 |
| `.csv` | 27 | 232,153 |
| `.svg` | 26 | 59,082 |
| `.kt` | 15 | 80,542 |
| `.css` | 11 | 57,361 |
| `.sh` | 9 | 13,388 |
| `.txt` | 8 | 14,069 |
| `.xml` | 7 | 223,885 |
| `.plist` | 7 | 2,300 |
| `.glif` | 7 | 2,343 |
| `.webmanifest` | 6 | 3,038 |
| `.mjs` | 6 | 22,035 |
| `.toml` | 6 | 3,640 |
| `.[none]` | 5 | 38,309 |
| `.jsonl` | 5 | 984,111 |
| `.yaml` | 5 | 12,997 |
| `.mmd` | 4 | 3,765 |
| `.gitignore` | 3 | 417 |
| `.kts` | 3 | 4,155 |
| `.c` | 2 | 7,793 |
| `.properties` | 2 | 657 |
| `.png` | 2 | 2,910 |
| `.ps1` | 2 | 1,711 |
| `.gitingestignore` | 1 | 574 |
| `.gitmodules` | 1 | 215 |
| `.scad` | 1 | 2,751 |
| `.sql` | 1 | 2,153 |
| `.lockfile` | 1 | 49,770 |
| `.jar` | 1 | 49,154 |
| `.sha256` | 1 | 100 |
| `.bat` | 1 | 4,798 |
| `.fea` | 1 | 193 |
| `.gz` | 1 | 14,983 |
| `.rs` | 1 | 5,733 |

## Top-level path distribution

| Top-level path | File count |
|---|---:|
| `.ekta` | 1614 |
| `docs` | 1048 |
| `projects` | 426 |
| `tests` | 156 |
| `encyclopedia` | 128 |
| `runtime` | 111 |
| `schemas` | 107 |
| `tools` | 104 |
| `research` | 44 |
| `SOURCE` | 39 |
| `assets` | 22 |
| `architecture` | 14 |
| `scripts` | 14 |
| `templates` | 14 |
| `data` | 13 |
| `registry` | 13 |
| `apps` | 11 |
| `examples` | 10 |
| `references` | 10 |
| `resources` | 9 |
| `taxonomy` | 9 |
| `maps` | 7 |
| `orchestration` | 7 |
| `config` | 6 |
| `sources` | 6 |
| `workflows` | 5 |
| `decision-lab` | 4 |
| `plugins` | 4 |
| `.github` | 3 |
| `benchmarks` | 3 |
| `execution-lab` | 3 |
| `integrations` | 3 |
| `rust` | 3 |
| `upds` | 3 |
| `.agents` | 2 |

## Repository structure

```text
Jaryan-OS/
├── .agents/ .ekta/ .github/
├── SOURCE/                 # resource acquisition/catalog and source policy
├── apps/                   # application surfaces
├── architecture/           # architecture specifications
├── assets/                 # SVG/PNG and design assets
├── data/ catalogs/ registry/ taxonomy/
├── docs/ encyclopedia/     # knowledge and technical documentation
├── projects/               # project implementations and specifications
├── resources/ sources/     # resource manifests and source records
├── runtime/ rust/          # runtime and native code
├── scripts/ tools/ tests/  # automation, utilities and verification
└── workflows/              # workflow definitions
```

Exact path-level inventory: [JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv](JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv)

## Source-code evidence

The tracked tree includes:
- Python: 397 files
- Kotlin: 15 files; Kotlin script: 3
- JavaScript: 31; MJS: 6
- C: 2; Rust: 1
- HTML: 29; CSS: 11
- SQL: 1; Shell: 9

Examples include `projects/emew-android-workstation/` (native Android/Kotlin project), `runtime/`, `tools/`, `scripts/` and `tests/`. Presence of source files does not establish that every project builds or passes tests.

## Resource and external-source registry

The inspected `SOURCE/registry/catalog.json` declares 139 source candidates. `SOURCE/registry/resource-registry.snapshot.json` reports 199 records, 170 unique URLs, 8 duplicate-URL groups, and 187 records with unreviewed license status. The same snapshot describes six acquired archives in workflow artifacts/releases, but their payloads are not part of this tracked Git tree. Its acquisition records explicitly show extraction and execution as NOT PERFORMED. Do not equate catalog entries with downloaded, installed, or verified resources.

The root `.gitmodules` declares two external submodules:
- `integrations/gtc` → https://github.com/metsam-mastem/GTC.git
- `integrations/3dcap` → https://github.com/metsam-mastem/3DCAP.git

Their payload bytes are external to this parent repository tree and require separate recursive audits.

## Visual gallery and CAD

The tracked tree contains 26 SVG and 2 PNG assets. No tracked JPG/JPEG, GIF, WebP, video, audio, GLB/GLTF, OBJ, STL, FBX or BLEND files were found by extension in this snapshot. One SCAD file is present. SVG and PNG paths are listed in the machine-readable graph export and inventory; a curated gallery index can be generated from those paths.

## Byte-level verification boundary

This execution inspected every entry in the recursive Git tree and recorded path, mode, type, Git object ID and declared blob size. It did **not** fetch every blob payload and compute raw-byte SHA-256. Therefore:
- Tree enumeration: PASS (4474 entries, not truncated).
- Path/size/Git object metadata census: PASS (3997 tracked blobs).
- Raw-byte SHA-256 read of every blob: NOT RUN.
- Exact duplicate content groups based on SHA-256: NOT RUN.
- LFS pointer content scan: NOT RUN.
- Secret/history/unreachable-object scan: NOT RUN.
- Submodule payload census: NOT RUN.
- Build/test execution across all projects: NOT RUN.

The repository already contains `tools/audit_repository_bytes.py` and `docs/audits/EKTA_BYTE_LEVEL_AUDIT_METHOD_2026-12-20.md`, which define the raw-byte census protocol. The older audit register records a successful 1,950-blob census for a different checkout; that historical result must not be projected onto this newer 3,997-blob tree. The next verification step is to run the existing script at this exact commit in a clean checkout and retain the generated manifest, summary and duplicate report as CI artifacts.

## Machine-readable graph

- Full graph: [JARYAN_OS_REPOSITORY_GRAPH_2026-12-28.json](JARYAN_OS_REPOSITORY_GRAPH_2026-12-28.json) — 4475 nodes and 4474 containment edges.
- Overview graph: [JARYAN_OS_REPOSITORY_GRAPH_2026-12-28.mmd](JARYAN_OS_REPOSITORY_GRAPH_2026-12-28.mmd)
- File inventory: [JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv](JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv)

## Evidence and reproducibility

- Repository API: https://api.github.com/repos/metsam-mastem/Jaryan-OS
- Recursive tree: https://api.github.com/repos/metsam-mastem/Jaryan-OS/git/trees/0234cc1ec6ddeffc995e91e15952305893ec5d8b?recursive=1
- README: https://github.com/metsam-mastem/Jaryan-OS/blob/main/README.md
- Resource catalog: https://github.com/metsam-mastem/Jaryan-OS/blob/main/SOURCE/registry/catalog.json
- Resource snapshot: https://github.com/metsam-mastem/Jaryan-OS/blob/main/SOURCE/registry/resource-registry.snapshot.json
- Audit method: https://github.com/metsam-mastem/Jaryan-OS/blob/main/docs/audits/EKTA_BYTE_LEVEL_AUDIT_METHOD_2026-12-20.md
- Byte census script: https://github.com/metsam-mastem/Jaryan-OS/blob/main/tools/audit_repository_bytes.py

No tracked files were deleted or overwritten by this audit package. This report is an evidence-bounded snapshot, not a claim that every source dependency, external archive or historical Git object has been inspected.


## Raw-byte SHA-256 census — CI evidence

**Result: PASS for the exact audited PR merge snapshot.**

- Workflow run: 52187918563
- Run URL: https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52187918563
- Workflow job: tracked-byte-census (job 161380550953)
- Checked-out commit: a0520c78e24aed6a0797c7a2e29fcd1976bde06c
- Git tree SHA: dcfceed65fedd6f3abc536352a16dbb7dd012d02
- Tree entries including directories: 4,479
- Tracked blobs read: 4,002
- Successful raw-byte reads: 4,002
- Read failures: 0
- Total tracked blob bytes: 17,980,824
- Gitlinks: 2
- Symlinks: 0
- Git LFS pointers detected: 0
- Exact duplicate groups: 3 (6 path occurrences)
- Uploaded artifact: jaryan-os-byte-census-a0520c78e24aed6a0797c7a2e29fcd1976bde06c
- Artifact SHA-256: f9b21be321cd72fa0575ee6c28ccc1e8abf63f142d4f0c806bc65807b6c55845
- Artifact size: 645,694 bytes; retention through 2027-03-27.

### Exact duplicate groups

| SHA-256 | Size | Paths |
|---|---:|---|
| 55a9c3dbd2e3925788619684eace456de8fcbdd4e0afb681237cdcff36d6bda9 | 179 B | projects/fontlab/tests/fixtures/minimal.ufo/groups.plist; projects/fontlab/tests/fixtures/minimal.ufo/kerning.plist |
| d200a87d50db9c06f97348288838eceba16e628ab6877f55be2154694874d6db | 2,526 B | templates/project-control/project-record.yml; upds/pmcs/projects/EKTA-PRJ-PMCS-0001.yml |
| e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 | 0 B | tests/poetic_engineering/__init__.py; tools/poetic_engineering/__init__.py |

These are exact-byte equality groups, not proof of semantic redundancy. The two PMCS YAML files deserve an ownership/canonical-path review; the UFO fixture files and empty Python package markers may be intentionally identical. No duplicate was deleted or rewritten.

### Important scope qualification

The successful census was executed against the PR 489 synthetic merge commit (the GitHub pull/489/merge ref), not the unchanged main commit. It includes the proposed audit package. The default-branch baseline at commit 0234cc1ec6ddeffc995e91e15952305893ec5d8b has 3,997 blobs and 15,385,882 bytes by tree metadata, but its own raw-byte SHA-256 census is still NOT RUN. The two submodule payloads, external LFS payloads, unreachable Git history objects and semantic duplicates remain outside scope.

The workflow was subsequently adjusted to pin pull-request scans to the exact base SHA. That adjustment is present in the updated PR branch; a second run for the base SHA has not yet been observed.
