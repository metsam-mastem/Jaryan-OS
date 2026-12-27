# Repository Architecture Migration Plan
**Document ID:** JRY-MIG-0001 · **Version:** 1.0.0

## 1. Migration policy

The current repository is a high-value accumulation of working knowledge, code, product experiments, datasets, source registries and project histories. Its disorder is primarily a classification/ownership/navigation problem, not proof that the content is invalid. Preserve capability and history while making ownership and lifecycle explicit.

## 2. Migration stages

### Stage A — Inventory and identity
- Confirm product charter and identity crosswalk.
- Inventory every root path, file class, module, schema, registry, workflow and release.
- Record branch/PR/head/merge-base and ownership evidence.
- Identify external submodules, LFS objects and workflow artifacts.

### Stage B — Classification and ownership
- Assign every root and module a canonical owner and entity type.
- Identify source-of-truth vs generated projection.
- Record module contracts and dependency directions.
- Detect duplicate registries, schemas, implementations and ambiguous paths.

### Stage C — Logical architecture
- Publish target architecture, product/module taxonomy, I/O contracts, graph schema and release model.
- Add navigational indexes and module manifests.
- Keep physical paths unchanged while links and contracts stabilize.

### Stage D — Controlled physical migration
For each batch: source path list, target path list, original commit, per-file digest, license/provenance, dependency crosswalk, import/path updates, test parity, collision report, rollback instructions and post-migration inventory.

### Stage E — Runtime integration
- Integrate modules through APIs, events, manifests and adapters.
- Enforce policy at execution boundaries.
- Add observability, job state, evidence and resource budgets.
- Preserve local-first/offline operation.

### Stage F — Release and continuous improvement
- Establish release trains and target profiles.
- Build reproducible artifacts and SBOMs.
- Feed verified operation metrics and failures into knowledge, datasets and tests.
- Deprecate only after successor, migration and compatibility are proven.

## 3. Prohibited shortcuts

No bulk folder move, branch deletion, force push, ID rewrite, schema fork, registry duplication, source vendoring without license review, unpinned dependency, secret commit or release claim without evidence.

## 4. Acceptance criteria

All root paths mapped; all modules classified; no unowned canonical registry; schemas validate; graph endpoints resolve; dependency cycles reviewed; branch/PR inventory reconciled; test suites mapped to modules; release records trace to exact source revisions; rollback path exists for every physical migration.
