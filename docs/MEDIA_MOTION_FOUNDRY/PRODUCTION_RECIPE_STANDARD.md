# Production Recipe Standard — From Knowledge to Repeatable Creation

**ID:** JARYAN-RECIPE-STANDARD-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — canonical production-method contract  
**Authority:** Media & Motion Foundry; shared with Project Data Engine and Software Factory

## 1. Purpose

A knowledge article explains a subject. A production recipe explains how to reliably make a result.

Jaryan must turn knowledge into executable, testable recipes. A recipe is a versioned production contract that binds inputs, object types, skills, roles, tools, prompts, workflow stages, quality gates, expected artifacts and recovery methods.

A recipe is not merely a prompt, checklist or tutorial. It is the smallest reusable unit that can be planned, executed, inspected, repeated and improved.

## 2. Recipe anatomy

Every recipe must define:

1. **Identity:** recipe ID, title, version, owner, maturity and related recipes.
2. **Outcome:** what will exist at the end, for whom and why.
3. **Inputs:** source files, references, data, object specs, permissions and prerequisites.
4. **Ingredients:** required objects/assets, formats, units, quantities, variants and rights.
5. **Roles:** human decision owners, specialist agents and execution responsibilities.
6. **Skills:** required capability IDs, competency level and evidence expected.
7. **Tools/plugins:** exact candidate or selected tools, versions, permissions, license and availability state.
8. **Prompts:** prompt IDs, variables, context and expected response schema.
9. **Procedure:** ordered or dependency-based steps with entry/exit conditions.
10. **Parameters:** settings, ranges, defaults, units, profiles and hardware/resource budgets.
11. **Outputs:** named artifacts, schemas, locations, source/derived lineage and delivery formats.
12. **Quality control:** acceptance criteria, tests, rubrics, reviewers and evidence.
13. **Failure and recovery:** known failure modes, diagnosis, rollback, retry and fallback.
14. **Variants:** quality tiers, platforms, genres, styles, offline/online routes and optional branches.
15. **Provenance:** source references, license, author, tool/model revisions, timestamps and checksums.
16. **Learning loop:** observed results, deviations, discoveries, recipe change proposals and regression tests.

## 3. Recipe execution model

```text
REQUEST
  → RECIPE MATCH
  → INPUT / RIGHTS VALIDATION
  → RESOURCE & TOOL RESOLUTION
  → WORK BREAKDOWN
  → ROLE / SKILL ASSIGNMENT
  → STEP EXECUTION
  → ARTIFACT ASSEMBLY
  → QUALITY GATES
  → DELIVERY
  → EVIDENCE CAPTURE
  → RECIPE IMPROVEMENT
```

A recipe may branch, loop or run independent steps in parallel. Represent dependencies as a DAG. Human approval is required at declared decision gates; never automate an approval by treating silence as consent.

## 4. Recipe types

| Type | Purpose | Example |
|---|---|---|
| Object recipe | make or transform one reusable object | character turnaround sheet |
| Asset recipe | create a production-ready asset | PBR environment prop |
| Scene recipe | assemble objects into a spatial composition | cinematic subway shot |
| Motion recipe | create time-based movement | 4-second character reveal |
| Sound recipe | produce and mix audio | memory motif and ambience |
| Story recipe | transform intent into narrative | 75-second short-film script |
| Game-system recipe | implement a player-facing system | collectible and gate loop |
| Product recipe | create a complete media output | short explainer film |
| Pipeline recipe | automate repeated production | batch render and export |
| QA recipe | verify a result | caption, continuity and format audit |
| Release recipe | package and archive | source + master + evidence bundle |

## 5. Agent and human role contract

An agent is a bounded role in a workflow, not an unrestricted autonomous actor. Each role declares:
- scope and objective;
- permitted inputs and tools;
- decisions it may make;
- decisions reserved for human approval;
- output schema;
- acceptance criteria;
- escalation conditions;
- evidence and handoff requirements.

Use a producer/orchestrator as the integration owner. Specialist agents create bounded outputs. A reviewer distinct from the author checks critical work when risk justifies it. Avoid agent proliferation where a single deterministic tool or human skill is sufficient.

## 6. Plugin/tool contract

For every tool or plugin, record:
- provider and exact tool name;
- local, remote or hybrid execution;
- authentication and account requirements;
- API key or payment requirements;
- permissions and data sent externally;
- supported formats and operations;
- license and commercial-use constraints;
- supported platforms and hardware requirements;
- version, maintenance and security status;
- fallback and export path;
- tested/not-tested evidence.

States must remain explicit: `CANDIDATE`, `AVAILABLE`, `CONNECTED`, `CONFIGURED`, `TESTED`, `APPROVED`, `DEPRECATED`. A tool found in research is not thereby installed or authorized.

## 7. Recipe quality rubric

Evaluate independently:
- outcome fidelity;
- completeness and clarity;
- repeatability;
- editability and portability;
- resource efficiency;
- output quality;
- rights and provenance;
- accessibility;
- fault recovery;
- evidence quality.

A recipe cannot be labeled production-ready until a representative run has passed its acceptance criteria in a declared environment. A written recipe with no execution evidence remains `DEFINED`.

## 8. Standard recipe record (YAML)

```yaml
recipe_id: JRY-RECIPE-EXAMPLE-001
schema_version: 1.0.0
title: Example production recipe
version: 0.1.0
maturity: defined
outcome:
  description: "{{measurable outcome}}"
  audience: "{{audience}}"
inputs: []
rights_requirements: []
objects: []
roles: []
skills: []
tools: []
prompts: []
workflow:
  stages: []
parameters: {}
outputs: []
quality:
  acceptance_criteria: []
  tests: []
  review_roles: []
recovery:
  failure_modes: []
  fallback_routes: []
variants: []
provenance:
  sources: []
  tool_versions: []
learning:
  observations: []
  change_requests: []
```

## 9. Learning loop: project → discovery → atlas

Every real project must return structured knowledge to the factory:

- **Discovery:** what was learned that was not known before?
- **Evidence:** what test, source, artifact or observation supports it?
- **Boundary:** where does the discovery apply, and where does it not?
- **Reusable primitive:** is this a new object, skill, prompt, workflow, adapter or recipe?
- **Change:** which canonical record should be amended?
- **Regression:** what earlier recipe or project might be affected?
- **Publication:** who reviews and approves the knowledge update?

Do not promote one project's workaround into a universal rule without validation across contexts.

## 10. NEON FRONTIER reference implementation

The NEON FRONTIER project is the first proving case:
- shared world bible = narrative/world recipe inputs;
- asset manifest = reusable object graph;
- game prototype = interactive product recipe;
- film bible = screenplay, directing and editorial recipe;
- animation plan = character/motion recipe;
- production recipe = roles, skills, prompts, tools and gates.

Its source and execution results must be linked back here after the game is run and the first animatic/film is produced. The existence of the project documents does not prove that the media outputs have been rendered or validated.

## 11. Non-negotiable rules

- Do not call a prompt a complete production recipe.
- Do not call a recipe tested without a recorded run and evidence.
- Do not hide manual steps or human approvals.
- Do not silently substitute tools, versions, assets or source references.
- Do not discard failed attempts; preserve useful diagnostics.
- Do not make a project-specific style rule universal without evidence.
- Do not claim a plugin is available, free, offline or safe without verification.
