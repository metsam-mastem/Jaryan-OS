# Harness Factory Architecture
**Document ID:** JRY-HF-0001 · **Version:** 1.0.0 · **Status:** TARGET ARCHITECTURE

## 1. Definition

A harness is a governed execution envelope that binds a task or workflow to context, capability adapters, identity, policy, resource limits, validation and evidence. A harness is not synonymous with an agent, plugin, workflow, application or runtime.

## 2. Harness classes

| Class | Purpose | Example |
|---|---|---|
| Task harness | Execute one bounded task | repository audit |
| Tool harness | Wrap one tool/CLI/API with typed I/O and safety limits | CAD converter |
| Agent harness | Bind agent identity, task schema, allowed capabilities and evaluation | research agent |
| Workflow harness | Execute a multi-step DAG/state machine | source-to-release pipeline |
| Domain harness | Compose specialist tools, datasets and rules for a discipline | avionics engineering |
| Product harness | Operate a product's build/test/release workflow | Android application |
| Factory harness | Coordinate multiple production lines and shared controls | JARYAN Harness Factory |

## 3. Factory pipeline

`INTAKE → CLASSIFY → SELECT TEMPLATE → RESOLVE CAPABILITIES → BIND CONTEXT → COMPILE POLICY → GENERATE → STATIC VALIDATE → SANDBOX TEST → EVALUATE → PACKAGE → REGISTER → RELEASE`

A failed gate prevents promotion. Generated harnesses begin as untrusted proposals and cannot self-install, self-authorize or access unrestricted host resources.

## 4. Harness manifest

Required fields: harness ID, version, class, purpose, input/output schemas, task envelope, capability references and pinned versions, principal model, permission scopes, locality, resource budgets, timeout/cancellation, sandbox profile, policy references, evaluation suite, evidence sinks, provenance and lifecycle.

## 5. Execution contract

1. Resolve exact harness and capability versions.
2. Validate input and project scope.
3. Authenticate caller and obtain policy decision.
4. Verify approvals and resource budgets.
5. Allocate sandbox/runtime adapter.
6. Execute with correlation ID and bounded permissions.
7. Validate outputs and collect logs/metrics.
8. Emit evidence and release resources.
9. Return typed terminal state.

## 6. Existing implementation reuse

- Existing plugin/workflow orchestration remains the canonical workflow planner and capability-policy boundary.
- Existing Agent Ecosystem owns agent profiles and task envelopes.
- Existing AI Platform Runtime owns model/provider routing.
- Existing runtime owns job execution and audit integration.
- Existing schemas and registries remain canonical for their record families.
- PR #488 (AI Business Harness & AI Harnesses Forge) is a separate proposed product workstream; integrate it through this factory contract after review rather than duplicating its product implementation.

## 7. Safety invariants

Default-deny; no ambient shell/filesystem/network; manifests are data, not executable authority; pin dependencies; isolate untrusted tools; bound CPU/RAM/time/storage/network; redact secrets; enforce cancellation; approval for destructive/external/publish/deploy/payment/device-control actions; independent evaluation before release.
