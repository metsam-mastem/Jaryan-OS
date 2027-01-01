# Outcome-First Experience Architecture

**Document ID:** JRY-EIA-0001  
**Version:** 0.1.0  
**Status:** INTEGRATION BASELINE — 2027-01-01  
**Owner:** JRY-MOD-000001 — Workspace and Experience  
**Implementation pilot:** `projects/jaryan-workstation/`

## 1. Purpose

Define a user-facing interaction model in which people request understandable outcomes without needing to understand tools, capabilities, agents, APIs, pipelines or workflows. The system resolves the request into governed internal work while preserving direct access for expert operators.

The architecture is an integration of existing JARYAN/EKTA authorities, not a second workflow engine, agent runtime, product registry or canonical knowledge system.

## 2. Core product principle

**Users select or describe the result; the platform selects and governs the method.**

A novice user sees outcome offers, examples and plain-language prompts. A specialist can bypass the guided path and open a workspace, capability or domain tool directly. Both paths use the same underlying identity, context, policy, task, execution and evidence contracts.

A workflow is an internal execution composition by default. It is not the default item in a novice-facing service menu. Workflow visibility is progressive: show plain-language progress first, technical DAG details only when useful or requested.

## 3. Entity boundaries

| Entity | Meaning | Canonical responsibility |
|---|---|---|
| Outcome | User-visible result category and acceptance intent | Outcome catalog |
| Product | Independently scoped product identity and lifecycle | JARYAN product registry |
| Service offer | A commercially packaged service with scope, price and availability | Owning domain service catalog |
| Intent request | User's statement of desired result and context | Request intake |
| Capability | Bounded operation with typed inputs, outputs and permissions | Capability registry |
| Workflow | Versioned dependency graph coordinating capabilities and gates | Plugin Orchestration |
| Task | Assigned unit of work with owner, inputs, outputs and state | Project/task authority |
| Execution | One actual run of a task or workflow | Runtime fabric |
| Artifact | Versioned output with provenance and integrity metadata | Owning artifact subsystem |
| Delivery | Handoff of verified artifacts to the requester | Domain delivery adapter |

These entities must not be collapsed into one generic "job" record. An outcome is not a workflow; a capability is not a product; a planned execution is not evidence that execution occurred.

## 4. Existing authority integration

| Concern | Existing authority | EIA integration rule |
|---|---|---|
| User experience and workspaces | UWIA / Workspace and Experience | Reuse shell, workspace and context contracts |
| Outcome-first interaction and adaptation | UCAP | Adopt its outcome-first, progressive-disclosure and accessibility requirements; do not fork its planner |
| Human-to-harness interaction | H2H | Reuse intent-to-harness pattern and work allocation boundaries |
| Product identities | `registry/jaryan-products.json` | Reference product IDs; do not create duplicate product identities |
| Domain offers | Domain-owned catalogs, including CODE | Reuse domain offers and commercial rules; no central copy of mutable price/availability |
| Capability resolution and workflow planning | Capability Registry / Plugin Orchestration | Keep workflow DAG authority here |
| Agent identity and delegation | Agent Ecosystem | Agents act only through scoped capabilities |
| Authorization and approval | Control plane / policy authorities | UI visibility never grants permission |
| Runtime execution | Runtime Fabric and specialist adapters | EIA never executes commands or calls tools directly |
| Evidence and artifact lifecycle | Evidence Assurance / artifact contracts | Preserve revision, provenance, digest and terminal evidence |

### 4.1 Important discovery

The repository already contains a proposed architecture that states the same central interaction principle: `docs/UNIVERSAL_AI_ACCESSIBILITY/ARCHITECTURE.md` defines outcome-first interaction and progressive disclosure. Its vertical slice, `docs/UNIVERSAL_AI_ACCESSIBILITY/VERTICAL_SLICE.md`, specifies a first-time creator who can request an animation without knowing codecs or production terminology.

This EIA document therefore integrates that existing direction into the JARYAN product architecture and executable Workstation pilot. It does not claim that the UCAP proposal is already deployed.

## 5. Interaction modes

### 5.1 Simple mode

- Show a small catalog of understandable outcomes.
- Accept natural-language text or speech when a speech adapter exists.
- Ask only blocking questions.
- Explain deliverables, constraints, cost and external data transfer in plain language.
- Present progress and results without exposing implementation vocabulary.
- Never imply that a captured request has been planned, executed or completed.

### 5.2 Guided mode

- Convert a request into a short editable brief.
- Reuse known project and user-provided context with provenance.
- Ask for missing required inputs only.
- Preview the expected deliverable and acceptance criteria.
- Offer an execution plan and approval summary before consequential work.

### 5.3 Expert mode

- Direct access to workspaces, capabilities, tools, workflow definitions, logs and evidence.
- Preserve direct entry points and deep links.
- Show technical detail, adapter compatibility, policy decisions and execution traces.
- Do not require the user to traverse the outcome catalog first.

Modes are interaction preferences, not authorization roles. A user can switch modes per task.

## 6. Entry points and navigation

The system supports multiple entry points into the same capability graph:

1. Outcome catalog selection.
2. Free-form intent request.
3. Project/workspace context.
4. Direct capability or specialist workspace.
5. Search and command palette.
6. Existing task, artifact or notification.
7. Authorized API or agent request.

Global navigation should prioritize Home, Outcomes/Requests, Projects/Workspaces and Search. Expert tools remain reachable through an Advanced Workbench area. Administration is a separate restricted surface.

### 6.1 Dashboard views

| View | Primary information |
|---|---|
| Personal | Current requests, tasks, recent results and next actions |
| Project | Deliverables, assets, decisions, dependencies and project health |
| Operations | Queues, executions, blocked work, failures and service capacity |
| Management | Outcome throughput, delivery quality, cost and utilization |
| Administration | Principals, scopes, policies, adapters, health and audit |
| Agent operations | Agent tasks, delegated capabilities, approvals and evaluations |

These are role/context-specific views over shared data, not separate dashboard products.

## 7. Intent request contract and lifecycle

A captured request records:
- stable request ID and schema version;
- original user intent;
- optional outcome ID;
- optional workspace/project context;
- actor and timestamp when identity integration is available;
- status and execution state;
- provenance and subsequent plan/execution/evidence references as those integrations are implemented.

Target lifecycle:

`CAPTURED → NORMALIZED → CLARIFICATION_REQUIRED | PLANNED → POLICY_CHECKED → APPROVAL_REQUIRED | QUEUED → RUNNING → PREVIEW_READY → VERIFYING → COMPLETED | FAILED | CANCELLED | BLOCKED`

The first Workstation pilot implements only `CAPTURED` and `NOT_STARTED`. It stores and lists the request locally. It does not invoke an LLM, resolve capabilities, generate artifacts or execute workflows.

## 8. Outcome catalog rules

- The catalog is a user-facing projection of product and domain service offers, not a replacement for their canonical registries.
- Each entry declares an outcome ID, plain-language title, description, deliverable expectations, input hints and availability state.
- Price, service-level commitments and execution availability are shown only when supplied by the owning service authority.
- A catalog entry marked `REQUEST_INTAKE_ONLY` is not a promise of automated fulfillment.
- Products may expose several outcome offers; one offer may compose multiple capabilities and workflows.
- Domain-specific catalogs remain owned by their domains. The global catalog indexes and links them.

## 9. Authorization and safety

- Use existing RBAC + ABAC policy authorities; EIA does not introduce a parallel permission engine.
- Distinguish identity, role, permission, ownership, assignment and approval.
- Read access, local draft generation, sandboxed execution, remote processing, publication, commerce, account mutation and destructive mutation are distinct permission classes.
- Model/agent output never grants its own authority.
- Remote processing requires explicit policy and user consent; local-first is preferred when quality and resources permit.
- Publication, purchases, account changes, secrets and destructive actions require scoped approval.
- A blocked operation must explain the reason and a safe next step; the interface must not route around policy.

## 10. Progressive disclosure and accessibility

- Use plain language before technical terminology.
- Reveal complexity only when it affects the user's decision or when requested.
- Prefer examples, previews, defaults and editable results over configuration-heavy forms.
- Preserve Persian RTL, English LTR, mixed-direction code/path handling and locale-aware dates/numbers.
- Support keyboard, touch, screen readers, scalable text, visible focus, contrast and reduced motion.
- Do not infer skill level, disability or intent from a single behavioral signal; allow explicit preference control.
- Preserve the existing EMEW industrial-minimal visual system and Android-native interaction constraints where that client adopts EIA.

## 11. Conflict and overlap resolution

| Existing pattern | Risk | Resolution |
|---|---|---|
| Tool-first navigation in specialist clients | Novice users must understand internal modules | Add outcome-first entry without removing expert navigation |
| Workflow composition shown as the primary user task | Exposes implementation details too early | Treat Workflow as an execution plan; show progress in plain language |
| UCAP and H2H both describe intent conversion | Duplicate planner/orchestrator risk | UCAP owns accessibility/adaptive interaction requirements; H2H remains a reference interaction pattern; Plugin Orchestration owns DAG planning |
| Product/service catalog and outcome catalog | Duplicate products, prices or availability | Outcome catalog references canonical product/service IDs; domain catalogs own commercial truth |
| Multiple UI shells (EMEW, Workstation, UWIA) | Divergent navigation and duplicate state | Share interaction contracts and design tokens; retain platform-specific shells |
| Jaryan OS vs Workstation product scope | Confusing operating environment with one client app | Workstation is a delivery surface/product, not the OS runtime itself |

## 12. Implementation sequence

1. **EIA-01 — Contract:** outcome catalog and intent request schemas, ownership and acceptance tests.
2. **EIA-02 — Intake vertical slice:** catalog display, free-form request, local persistence and request history.
3. **EIA-03 — Context:** workspace/project association and existing user context.
4. **EIA-04 — Intent normalization:** UCAP-compatible typed brief and minimal clarification.
5. **EIA-05 — Resolution:** map requests to canonical products, capabilities and adapters.
6. **EIA-06 — Planning:** produce workflow/task plans through existing authorities.
7. **EIA-07 — Policy:** display approval, cost, locality and side-effect requirements.
8. **EIA-08 — Execution:** dispatch only authorized plans through Runtime Fabric.
9. **EIA-09 — Preview and delivery:** revision, verification and artifact handoff.
10. **EIA-10 — Role dashboards:** personal, project, operations and administration views.

## 13. Acceptance criteria

- A first-time user can submit a request without knowing Workflow, Agent, API or Pipeline.
- A specialist can open a direct workspace/capability without passing through the outcome catalog.
- Outcome entries never imply execution availability they do not have.
- Requests are persisted with stable IDs and accurate states.
- Invalid, oversized, unknown and cross-origin requests are rejected.
- UI labels and progress reflect actual backend states.
- Policy checks occur outside the presentation layer.
- Existing workspace, runtime and process restrictions remain unchanged.
- Persian RTL and English LTR render correctly.
- Tests cover catalog, request persistence, validation and cross-origin rejection.
- No production-readiness claim is made from the intake-only vertical slice.

## 14. Current implementation boundary

The first code increment is intentionally limited to the local JARYAN Workstation web surface:
- read-only outcome catalog endpoint;
- local intent-request capture/list endpoints;
- Persian-first outcome catalog and free-form request form;
- advanced workspace controls retained as a separate path;
- schema and API tests.

No AI planner, workflow execution, external provider, publishing, billing, multi-user authentication or production service is added in this increment. Those require separate contracts and evidence gates.
