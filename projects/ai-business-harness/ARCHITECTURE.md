# System Architecture — AI Business Harness

**Status:** target architecture; implementation must be evidenced separately.

## 1. Layer model

```mermaid
flowchart TB
  H[Human users and business roles] --> UX[Harness Workspaces / Command Deck]
  UX --> CTX[Business Context and Session Assembly]
  CTX --> POL[Identity, Policy, Approval and Audit]
  POL --> ORCH[Task and Workflow Orchestration]
  ORCH --> ROUTE[Model / Agent / Tool Routing]
  ROUTE --> INF[Local Inference Runtime]
  ROUTE --> REMOTE[Optional Remote Model Adapters]
  ROUTE --> TOOLS[Approved Tools and Business Connectors]
  CTX <--> KNOW[Business Knowledge / Memory / RAG]
  TOOLS --> SYS[Existing Business Systems]
  INF --> OBS[Evaluation, Telemetry and Evidence]
  REMOTE --> OBS
  TOOLS --> OBS
  OBS --> UX
  FORGE[AI Harnesses Forge] --> PROFILE[Versioned Harness Profile]
  PROFILE --> UX
  PROFILE --> POL
  PROFILE --> ORCH
```

## 2. Separation of concerns

| Layer | Responsibility | Reuse / owner |
|---|---|---|
| Experience | Dashboards, studios, workspaces | EKTA Studio / UWIA |
| Business model | Business DNA, org/process/project model | AI Business Ecosystem Builder; project contracts |
| Context | Retrieval, memory, source provenance | Knowledge Intelligence, RAG, UCM |
| Agents | Role profiles and task contracts | Agent Ecosystem |
| Tools | Connector catalog and capability policy | Plugin Orchestration |
| Workflow | Plan, dependency graph, execution boundary | Existing orchestration/runtime |
| Inference | Local model serving, routing, remote adapters | AI Platform Runtime and inference-shell references |
| Forge | Profile generation, validation, packaging, versioning | New project layer; no parallel agent runtime |
| Governance | Identity, authorization, approvals, audit | Existing governance extended with business tenancy |
| Evidence | Evaluation, metrics, run artifacts | Existing schemas, tests and evidence conventions |

## 3. Runtime modes

A local deployment should be useful without remote calls. The minimum local stack is a model endpoint adapter, context store, application API, policy layer, workflow planner, local database/index, audit log and UI. Model weights are optional per installation and must be selected against actual device resources.

The system must inspect CPU, RAM, accelerator availability, VRAM when exposed, disk capacity, operating system and runtime compatibility before recommending or attempting model installation. Hardware discovery is advisory; it does not imply a model can fit or perform adequately.

## 4. Request lifecycle

`INTAKE → AUTHENTICATE → RESOLVE HARNESS → ASSEMBLE CONTEXT → CLASSIFY TASK → PLAN → AUTHORIZE → EXECUTE → VALIDATE → RECORD EVIDENCE → RESPOND`

If authorization is absent, execution stops at PLAN. If validation fails, the result is marked failed or needs review; it is not silently promoted.

## 5. Multi-tenant and local boundaries

Every business entity, user, session, document, memory record, task, agent run and connector credential must carry an explicit scope. Cross-tenant retrieval and tool access must fail closed. Local single-user deployments may simplify identity management but must not weaken resource scoping or audit semantics.

## 6. Security controls

- least privilege and deny-by-default tool access;
- tenant and project isolation;
- secrets outside Git and model-visible prompts;
- approval gates for consequential actions;
- prompt-injection-resistant handling of retrieved documents and tool output;
- egress controls and explicit remote-provider opt-in;
- rate, token, memory, CPU and storage budgets;
- immutable or append-only audit events for sensitive operations;
- backup, restore and deletion/retention procedures;
- model and connector supply-chain review.

## 7. Observability

Record task ID, Harness version, agent profile version, model/provider identifier, prompt/template version, tool calls, authorization decision, timing, resource usage where available, validation results, source references and human approvals. Avoid logging secrets or unnecessary personal data.

## 8. Architecture invariants

- A model is not an agent; an agent is not a Harness.
- A Harness profile cannot grant itself new permissions.
- Forge output is a proposal until validated and approved.
- No connector is considered active because it appears in a catalog.
- No report is considered factual without source and calculation provenance.
- No runtime capability is claimed without a tested adapter and evidence.
- Prefer a modular deployable application before introducing microservices.
