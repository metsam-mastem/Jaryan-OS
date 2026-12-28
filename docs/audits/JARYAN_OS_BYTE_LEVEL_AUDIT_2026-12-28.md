# JARYAN-OS Repository Byte-Level Audit
**Audit date:** 2026-12-28  
**Repository:** metsam-mastem/Jaryan-OS  
**Branch:** main  
**Commit:** f2a1388c13838299dee88e11f3e2626d993a23d0  
**Git tree SHA:** 79d77ca81368d05975622dbfee480aa698273dc5  
**Method:** recursive Git tree inventory plus raw-byte SHA-256 reads of every tracked blob by the JARYAN byte-census workflow.

## 1. Verified result

<badge>PASS</badge> Exact tracked-blob census for the commit above.

| Metric | Verified value |
|---|---:|
| Recursive Git tree entries | 4,532 |
| Tracked blobs | 4,053 |
| Directory/tree entries | 477 |
| Raw tracked blob bytes | 18,799,875 |
| Successful raw-byte reads | 4,053 / 4,053 |
| Read failures | 0 |
| Gitlinks | 2 |
| Symlinks | 0 |
| Git LFS pointer files | 0 |
| Exact SHA-256 duplicate groups | 3 |
| Paths in exact duplicate groups | 6 |
| Tree truncated | No |

Workflow: [52193929783](https://github.com/metsam-mastem/Jaryan-OS/actions/runs/52193929783)  
Artifact: `jaryan-os-byte-census-f2a1388c13838299dee88e11f3e2626d993a23d0`  
Artifact size: 654,028 bytes  
Artifact SHA-256: `06f141f22d5ff682a775941513cf47da291ddbfafcee834a7b8c3decc6bc42e5`

The CSV inventory records Git blob object IDs and declared sizes. These Git object IDs are not raw-file SHA-256 digests. The workflow artifact contains the raw-byte census manifest and duplicate evidence.

## 2. File-type inventory

Counts and byte totals below are derived from the exact recursive Git tree snapshot. The complete path-level inventory is [JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv](JARYAN_OS_TRACKED_FILE_INVENTORY_2026-12-28.csv).

| Extension | Files | Declared bytes |
|---|---:|---:|
| .json | 1,872 | 6,377,235 |
| .md | 1,481 | 7,142,189 |
| .py | 399 | 2,097,292 |
| .yml | 51 | 240,620 |
| .js | 31 | 154,825 |
| .csv | 30 | 859,183 |
| .html | 29 | 251,146 |
| .svg | 26 | 59,082 |
| .kt | 15 | 80,542 |
| .mmd | 11 | 12,116 |
| .css | 11 | 57,361 |
| .sh | 9 | 13,388 |
| .txt | 8 | 14,069 |
| .xml | 7 | 223,885 |
| .plist | 7 | 2,300 |
| .glif | 7 | 2,343 |
| .webmanifest | 6 | 3,038 |
| .mjs | 6 | 22,035 |
| .toml | 6 | 3,640 |
| [no extension] | 6 | 38,411 |
| .jsonl | 5 | 984,111 |
| .yaml | 5 | 12,997 |
| .kts | 3 | 4,155 |
| .gitignore | 3 | 417 |
| .c | 2 | 7,793 |
| .png | 2 | 2,910 |
| .ps1 | 2 | 1,711 |
| .properties | 2 | 657 |
| .bat | 1 | 4,798 |
| .fea | 1 | 193 |
| .gz | 1 | 14,983 |
| .jar | 1 | 49,154 |
| .lockfile | 1 | 49,770 |
| .rs | 1 | 5,733 |
| .scad | 1 | 2,751 |
| .sha256 | 1 | 100 |
| .sql | 1 | 2,153 |
| .gitingestignore | 1 | 574 |
| .gitmodules | 1 | 215 |

## 3. Top-level path distribution

| Path | Files | Path | Files |
|---|---:|---|---:|
| .ekta | 1,614 | docs | 1,083 |
| projects | 426 | tests | 157 |
| encyclopedia | 128 | schemas | 116 |
| runtime | 111 | tools | 105 |
| research | 44 | SOURCE | 39 |
| assets | 22 | registry | 17 |
| (root files) | 16 | architecture | 14 |
| scripts | 14 | templates | 14 |
| data | 13 | apps | 11 |
| examples | 10 | maps | 10 |
| references | 10 | taxonomy | 9 |
| resources | 9 | .github | 6 |
| config | 6 | sources | 6 |
| workflows | 5 | decision-lab | 4 |
| plugins | 4 | benchmarks | 3 |
| execution-lab | 3 | integrations | 3 |
| rust | 3 | upds | 3 |
| .agents | 2 | catalogs | 2 |
| cad | 1 | enablement | 1 |
| governance | 1 | manifests | 1 |

The complete root ownership mapping is maintained in [repository-topology.yml](../REPOSITORY_ARCHITECTURE/repository-topology.yml) and validated by the architecture CI.

## 4. Exact duplicate groups

Three groups contain byte-identical files, six paths total. These are review candidates, not deletion authorization.

| Group | Size | Paths |
|---|---:|---|
| 1 | 179 bytes | projects/fontlab/tests/fixtures/minimal.ufo/groups.plist; projects/fontlab/tests/fixtures/minimal.ufo/kerning.plist |
| 2 | 2,526 bytes | templates/project-control/project-record.yml; upds/pmcs/projects/EKTA-PRJ-PMCS-0001.yml |
| 3 | 0 bytes | tests/poetic_engineering/__init__.py; tools/poetic_engineering/__init__.py |

Machine-readable duplicate graph: [JSON](JARYAN_OS_BYTE_DUPLICATE_GRAPH_2026-12-28.json) · [Mermaid](JARYAN_OS_BYTE_DUPLICATE_GRAPH_2026-12-28.mmd).

## 5. Source-code and media observations

The tracked tree includes Python (399), Kotlin (15), Kotlin scripts (3), JavaScript (31), MJS (6), C (2), Rust (1), HTML (29), CSS (11), SQL (1) and shell scripts (9).

Visual/engineering file observations include 26 SVG, 2 PNG and 1 SCAD file. Extension presence does not establish that assets are current, licensed, editable or buildable.

The two Git submodules are:
- `integrations/3dcap`
- `integrations/gtc`

Their payloads are external to this parent repository tree and require separate recursive audits.

## 6. Verification boundary

This census proves that all 4,053 tracked blobs in the recorded Git tree were read and hashed successfully by the workflow. It does not prove:
- semantic equivalence or duplication beyond exact byte identity;
- absence of secrets, malware or vulnerabilities;
- license clearance or redistribution rights;
- content of the two Gitlink targets;
- contents of unreachable Git history objects;
- buildability or test correctness of every project.

No source paths, project directories or branch refs were deleted or moved as part of this audit.
