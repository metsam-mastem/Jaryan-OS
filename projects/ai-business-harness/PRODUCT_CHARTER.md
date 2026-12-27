# Product Charter — AI Business Harness

## 1. Product identity

AI Business Harness is a configurable Human–AI work environment for operating an organization or bounded mission. Its scope ranges from a solo operator and local shop to a studio, factory, project portfolio or enterprise.

It is not merely Business Intelligence (BI), because it does not stop at collecting and visualizing metrics. It connects business context to decisions and governed work. It is not merely an ERP or CRM replacement, and it does not assume every customer needs one.

## 2. Users and operating scales

| Scale | Example | Primary needs |
|---|---|---|
| Individual | Founder, consultant, creator | Personal command desk, plans, knowledge, follow-up |
| Small business | Shop, workshop, clinic administration | Sales, stock, customers, shifts, daily reports |
| Team | Studio, agency, department | Projects, workload, production, approvals |
| Organization | Multi-team company | Strategy, finance, operations, risk, performance |
| Portfolio | Multiple ventures or business units | Cross-entity overview, shared services, governance |

The Harness must be configurable by scale; an enterprise-only architecture is not acceptable.

## 3. Business DNA

A Harness starts with a structured description of the entity it serves:

- identity, mission, products and services;
- goals, strategy, constraints and success measures;
- organizational units, people, roles and responsibilities;
- processes, policies, approvals and operating hours;
- projects, tasks, dependencies and service levels;
- data sources, systems, assets and knowledge;
- financial categories and reporting boundaries;
- risks, compliance obligations and retention rules;
- hardware, deployment and model constraints.

Business DNA is versioned configuration and context, not a free-form prompt and not a grant of permissions.

## 4. Experience model

The deployed Harness composes workspaces from enabled modules:

1. **Command Deck:** organization pulse, priorities, blockers, alerts and decisions.
2. **Business Intelligence:** metrics, trends, forecasts, scenarios and evidence-backed reports.
3. **Operations Desk:** processes, queues, schedules, inventory and service operations.
4. **Project Office:** portfolios, milestones, tasks, dependencies, capacity and delivery.
5. **Finance Desk:** read-only financial analysis initially; transaction execution remains out of scope.
6. **People & Roles:** organization structure, responsibilities and access policy.
7. **Knowledge Desk:** governed documents, retrieval, provenance and business memory.
8. **Agent Desk:** specialist agent catalog, assignments, plans, approvals and outcomes.
9. **Studio Spaces:** domain-specific creative, engineering, production or service workspaces.
10. **Governance & Audit:** policies, approvals, changes, incidents, costs and traceability.

A profile may enable only a small subset. Do not force a shop to use an enterprise cockpit.

## 5. Agent and model relationship

A model generates or transforms information. An agent is a configured worker with a role, task contract, context scope, allowed tools, limits and evaluation criteria. A Harness is the complete operating environment that coordinates humans, agents, models, data, tools and workflows.

The Harness must support:
- local model endpoints and optional remote provider adapters;
- model selection by task, quality, latency, context size, hardware and cost;
- deterministic non-LLM tools for tasks where they are better;
- explicit fallback and offline behavior;
- model and prompt version tracking;
- structured outputs and validation;
- plan-only mode before execution is enabled.

## 6. Business intelligence plus operational intelligence

Reports must distinguish:
- observed source facts;
- calculated metrics;
- model-generated interpretations;
- forecasts and scenarios;
- recommendations;
- decisions and actions;
- verified outcomes.

Each report includes time window, source coverage, freshness, calculation definition, uncertainty and missing data. No fabricated KPIs or simulated telemetry may appear as real business facts.

## 7. Deployment profiles

- **LOCAL:** all required core functions run on the operator's device or local network.
- **PRIVATE:** dedicated customer-controlled infrastructure.
- **ONLINE:** hosted services and external model providers.
- **HYBRID:** local/private data and execution with optional remote capabilities.

Deployment profile is selected per Harness. Offline mode must state which functions degrade or stop.

## 8. Non-goals for the first release

- replacing every ERP, CRM, accounting or HR platform;
- unrestricted autonomous agents;
- autonomous financial transfers, payroll or purchasing;
- training a frontier model from scratch;
- claiming universal compatibility with all hardware or model formats;
- mandatory cloud accounts or external API keys;
- pretending a local model is available before installation and health checks.

## 9. Product success measures

Measure task completion quality, decision lead time, workflow cycle time, report traceability, human override rate, error rate, availability, local resource use, inference latency, cost per completed task, and user adoption. Establish baselines before claiming improvement.
