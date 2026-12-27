# Roadmap and Acceptance Gates

## Delivery strategy

Build a thin vertical slice first. Do not attempt to deliver a complete ERP, universal agent platform and model factory simultaneously.

| Phase | Deliverable | Acceptance evidence |
|---|---|---|
| 0 — Foundation | Charter, architecture, Forge contract, decisions | Docs reviewed; links and scope consistent |
| 1 — Profile contract | JSON Schema + example Harness package | Valid/invalid fixture tests |
| 2 — Forge CLI | Inspect, validate, plan and package commands | Reproducible local tests; no execution by default |
| 3 — Business Command Desk | Local UI, business profile, read-only reports | Usability and source-traceability tests |
| 4 — Local model adapter | Hardware preflight, model endpoint health, routing | Measured latency/resource report on named hardware |
| 5 — Agent and workflow slice | Plan-only specialist agents and approval queue | Policy tests; explicit execution disabled |
| 6 — Controlled execution | One low-risk reversible workflow | Sandbox, approval, audit, rollback and end-to-end tests |
| 7 — Vertical pilots | One shop/studio/service-business profile | Customer discovery and measured pilot outcomes |
| 8 — Multi-tenant/private deployment | Isolation, operations and lifecycle controls | Independent security and restore verification |

## First vertical slice

Target: a small service business or studio with one owner/operator.

Workflow:
`New request → classify → retrieve authorized context → draft response/report → human review → create follow-up task → record outcome`

Initial integration remains read-only or plan-only. Do not send customer communications or mutate external systems in the first slice.

## Definition of done for the foundation

- product boundaries distinguish Harness, Forge, model, agent and business ecosystem;
- existing Jaryan OS owners are reused rather than duplicated;
- maturity and non-implemented features are explicit;
- no unsupported claims of model training, installation or runtime execution;
- all project documents are linked from this index;
- branch and PR preserve review before merge.

## Open questions

- Which local inference runtime and model formats should be supported first?
- Which hardware profiles are the first deployment targets?
- Which first vertical produces the strongest measurable pilot?
- Which business data connectors are required, and under what licenses?
- Which existing runtime contracts should be extended rather than wrapped?
