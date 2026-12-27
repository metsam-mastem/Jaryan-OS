# Decision Log

## ADR-AIBH-0001 — Separate Harness from Forge

**Status:** Accepted for foundation  
**Decision:** AI Business Harness is the deployed operating environment. AI Harnesses Forge is the factory that creates and governs Harness packages.  
**Reason:** The distinction separates customer-facing operations from product engineering and enables multiple Harness types without duplicating their runtime.

## ADR-AIBH-0002 — Reuse Jaryan OS canonical owners

**Status:** Accepted  
**Decision:** Reuse Agent Ecosystem, Plugin Orchestration, Knowledge Intelligence, RAG, AI Platform Runtime, EKTA Studio/UWIA and existing governance/evidence contracts.  
**Reason:** Avoid parallel registries, runtimes, permission systems and knowledge stores.

## ADR-AIBH-0003 — Local-first, model-neutral deployment

**Status:** Accepted as target principle  
**Decision:** Support local inference as a first-class mode and optional private, online and hybrid adapters. Do not bind the product to one model vendor.  
**Reason:** Portability, offline operation, cost control and hardware-aware deployment.

## ADR-AIBH-0004 — Plan-only before execution

**Status:** Accepted  
**Decision:** The initial slice can inspect, retrieve, analyze, draft and plan. External writes and consequential actions remain disabled until authorization, audit, rollback and validation controls are implemented.  
**Reason:** Prevent a product prototype from becoming an unsafe business automation system.
