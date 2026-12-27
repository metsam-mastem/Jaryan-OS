# Target Repository Structure and Module Ownership

Architecture status: PROPOSED — additive target, migration staged.

## 1. Target hierarchy

repository/
├── .github/                 CI, issue/PR templates, repository automation
├── apps/                    User-facing clients and workspaces
│   ├── web/
│   ├── android/
│   ├── desktop/
│   └── cli/
├── platform/                Cross-cutting runtime capabilities (future)
│   ├── identity/
│   ├── policy/
│   ├── module-registry/
│   ├── event-contracts/
│   ├── storage/
│   ├── observability/
│   └── orchestration/
├── domains/                 Bounded contexts (future migration targets)
│   ├── knowledge/
│   ├── ai-systems/
│   ├── software-engineering/
│   ├── electronics/
│   ├── mechanical-manufacturing/
│   ├── aerospace/
│   ├── computational-science/
│   ├── design-media/
│   └── commerce-operations/
├── packages/                Shared SDKs, schemas, UI and test utilities
├── integrations/            External services and upstream adapters
├── infrastructure/          Local runtime, packaging, CI and deployment
├── knowledge/               Canonical knowledge projections and navigation
├── projects/                Product implementations and applied systems
├── tools/                    Auditors, validators, importers and generators
├── tests/                    Unit, contract, integration and acceptance tests
├── docs/                     Architecture, operations, research and user docs
└── manifests/                Reproducible module/resource/release manifests

This is a target grouping, not a move plan. Existing canonical roots remain in place. New roots such as platform/, domains/, packages/ and infrastructure/ must not be created until a real migration batch is approved and path ownership is unambiguous.

## 2. Current-to-target mapping

| Current path family | Canonical responsibility | Target grouping | Action |
|---|---|---|---|
| apps/ | User-facing applications | apps | Keep |
| runtime/, rust/ | Runtime implementations | platform / packages | Keep; map module contracts first |
| projects/ | Applied product/system implementations | domains or projects | Keep; classify per bounded context |
| architecture/, schemas/, config/, manifests/ | Architecture and machine contracts | platform / infrastructure | Keep; establish schema authority |
| taxonomy/, encyclopedia/ | Canonical knowledge identity and content | knowledge | Keep canonical |
| maps/, registry/, catalogs/ | Navigation and indexes | knowledge projections | Keep; define each registry owner |
| data/, sources/, SOURCE/, resources/, references/, research/ | Source, data, resource and provenance lifecycle | knowledge / integrations | Keep; avoid overlapping acquisition catalogs |
| docs/, governance/, enablement/, templates/ | Human-readable policy, operation and documentation | docs / governance | Keep; cross-link canonical decisions |
| decision-lab/, execution-lab/, workflows/, orchestration/ | Decisions, procedures and workflow composition | platform / governance | Keep; distinguish policy from runtime |
| plugins/, integrations/ | Extension points and external adapters | integrations | Keep; adapter contracts |
| tools/, scripts/, tests/, benchmarks/ | Developer tooling and verification | tools / tests | Keep; separate production code from maintenance tools |
| assets/, cad/, examples/, upds/ | Visual, engineering and distribution artifacts | projects / infrastructure | Keep; classify by artifact lifecycle |

## 3. Module boundary requirements

Every bounded context must have:
1. immutable module_id, display name, owner and semantic version;
2. purpose, explicit exclusions and capability list;
3. canonical source paths and data ownership;
4. public API, event and schema contracts;
5. dependency allowlist and prohibited dependency direction;
6. configuration, secret and permission requirements;
7. unit, contract, integration and acceptance tests;
8. license/provenance and third-party notice inventory;
9. operational, backup and recovery procedures;
10. lifecycle status with revision-specific evidence.

## 4. Dependency direction

Allowed default: apps → application services → domain interfaces → shared contracts.

Adapters implement ports owned by the consuming domain. Domain internals must not import another domain's private implementation. Cross-domain workflows are composed by an application or orchestration layer. Circular dependencies are rejected by automated validation.

## 5. Clean-code and repository rules

- One canonical implementation per capability; alternatives are recorded with status and comparison evidence.
- One canonical schema per record family; generated client types are derived.
- No duplicate registry created to solve a navigation problem.
- No generic misc/, common/ or utils/ dumping grounds without explicit ownership.
- Prefer ecosystem-native layout for Kotlin/Gradle, Python, Rust and web applications.
- Keep generated outputs, caches, virtual environments, build directories, private datasets and credentials out of tracked source unless a reviewed release artifact policy requires them.
- Use explicit filenames, stable IDs and lowercase kebab-case for new non-language-specific docs and assets.
- Preserve established casing where ecosystem tooling requires it.
- Every script has one primary responsibility, predictable arguments, exit codes and tests.
- Avoid deep folder nesting that merely mirrors prose headings; folder depth should reflect actual ownership boundaries.

## 6. Migration gates

No bulk move. Each migration batch must include a source-to-target path manifest, original commit, SHA-256, rights/license decision, dependency graph, collision report, test parity and rollback procedure. The batch is accepted only after source and destination inventories reconcile and no unapproved deletion/overwrite occurs.
