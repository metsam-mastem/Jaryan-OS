# AI Harnesses Forge — Lifecycle and Contract

## 1. Mission

AI Harnesses Forge is the product factory that converts a business or project definition into a validated, versioned Harness package. It assembles existing capabilities; it does not generate an unconstrained autonomous system.

## 2. Forge pipeline

1. **Intake:** capture purpose, users, business scale, constraints and desired outcomes.
2. **Discover:** inventory processes, systems, data, tools, hardware and risks.
3. **Model:** create Business DNA and process/project maps.
4. **Compose:** select workspaces, agents, model routes, tools, workflows and reports.
5. **Govern:** define roles, scopes, approval rules, retention and egress policy.
6. **Validate:** schema checks, dependency checks, license review, threat review and plan simulation.
7. **Package:** produce a portable, versioned Harness bundle.
8. **Deploy:** install to local/private/online/hybrid target after operator approval.
9. **Operate:** monitor quality, resource use, failures, cost and outcomes.
10. **Evolve:** propose changes, compare versions, test and promote through review.

## 3. Harness package contents

- `harness.yaml` — identity, version, deployment profile and module selection;
- `business-dna.yaml` — organization, goals, processes, roles and context references;
- `workspaces/` — dashboard and studio composition descriptors;
- `agents/` — references to approved agent profiles and task contracts;
- `models/` — model routing policy and endpoint requirements, never embedded secrets;
- `workflows/` — declarative plans and approval boundaries;
- `policies/` — role, data, tool, egress and retention policies;
- `reports/` — metric definitions and report templates;
- `connectors/` — connector references, scopes and configuration schema;
- `tests/` — acceptance, isolation, policy and workflow tests;
- `evidence/` — validation and deployment evidence.

## 4. Illustrative Harness descriptor

This is a conceptual example, not a currently accepted runtime schema:

```yaml
apiVersion: jaryan.ai/v1alpha1
kind: BusinessHarness
metadata:
  id: example.local-shop
  name: Local Shop Command Desk
  version: 0.1.0
spec:
  deployment: LOCAL
  businessScale: SMALL_BUSINESS
  modules:
    - command-deck
    - operations-desk
    - project-office
    - knowledge-desk
    - agent-desk
  modelPolicy:
    mode: local-first
    remoteFallback: disabled
  execution:
    defaultMode: plan-only
    humanApprovalRequired: true
  dataPolicy:
    tenantIsolation: required
    externalEgress: deny-by-default
```

## 5. Validation gates

- descriptor schema valid;
- all referenced modules, models, agents and connectors resolve to versioned records;
- license and source provenance recorded;
- role and data scopes are explicit;
- no secret or credential appears in the package;
- tool permissions are least-privilege;
- workflow can be simulated in plan-only mode;
- critical actions require explicit approval;
- local deployment passes resource and dependency preflight;
- reports define source, calculation, freshness and missing-data behavior;
- tests and evidence are linked to exact package version.

## 6. Versioning and portability

Use semantic versioning for package releases and immutable references for dependencies. A package must be exportable without requiring a specific hosted provider. Environment-specific secrets, paths and endpoints are injected at deployment and never committed.

## 7. What Forge must not do

- silently install model weights or start services;
- grant permissions through generated prompts;
- execute business actions during preview;
- copy entire external projects without license and provenance review;
- invent business metrics or organizational facts;
- overwrite an existing Harness without versioned migration and rollback;
- claim deployment success before health checks and acceptance tests pass.
