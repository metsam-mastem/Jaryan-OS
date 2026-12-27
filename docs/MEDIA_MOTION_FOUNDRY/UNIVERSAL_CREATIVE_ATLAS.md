# Universal Creative Production Atlas

**ID:** JARYAN-UCPA-0001  
**Version:** 0.1.0  
**Status:** PROPOSED — canonical expansion index  
**Parent:** Jaryan OS → Media & Motion Foundry; knowledge authority: Creative Arts & Engineering Atlas (CAEA)  
**Purpose:** One reusable production architecture for films, games, animation, motion graphics, interactive experiences, simulations and other digital media.

## 1. Governing idea

Jaryan does not build a separate pipeline for every genre or object. It composes production from reusable primitives:

- **Intent:** what the creator wants to communicate or enable.
- **Product form:** film, game, animation, motion piece, simulation, interactive work, still image, spatial experience or hybrid.
- **Content model:** story, rules, world, audience, duration, interaction and constraints.
- **Objects:** reusable entities and assets independent of any one scenario.
- **Skills:** capabilities that operate on object types and production stages.
- **Workflows:** dependency graphs that connect skills, tools and artifacts.
- **Engines/adapters:** replaceable execution providers.
- **Evidence:** provenance, rights, validation, tests and delivery records.

A scenario is a configuration of the factory, not a new factory. An object is a reusable production unit, not a scenario-specific one.

## 2. Scope

This atlas spans:
1. Narrative and documentary film, television, web video and advertising.
2. 2D, 3D, stop-motion, motion-capture and hybrid animation.
3. Motion graphics, titles, data visualization and kinetic typography.
4. Games: action, adventure, RPG, strategy, simulation, puzzle, platformer, racing, sports, horror, survival, sandbox, tactics, rhythm, educational, narrative, multiplayer and experimental.
5. Interactive media: web experiences, installations, XR/VR/AR/MR, projection mapping and virtual production.
6. Product visualization, architecture visualization, digital twins and scientific visualization.
7. Still imagery, illustration, photography, graphic design, comics and publishing.
8. Audio: dialogue, voice, music, sound design, Foley, spatial audio and interactive sound.
9. Generative and procedural media, creative coding and data-driven art.
10. Hybrid outputs combining any of the above.

## 3. Factory architecture

```text
Creator Intent
  → Brief & Constraints
  → Product/Experience Architecture
  → Story / Rules / Information Structure
  → Object & Asset Graph
  → Production Plan (DAG)
  → Authoring / Generation / Simulation
  → Assembly (scene, timeline, level, composition)
  → Sound / Interaction / Effects
  → Render / Build / Export
  → QA / Rights / Accessibility / Performance
  → Delivery / Archive / Reuse
```

The same graph supports different outputs by swapping stage adapters and acceptance profiles. A film uses shots and an editorial timeline; a game uses levels, runtime systems and builds; animation uses shots, rigs and frame ranges; motion graphics uses compositions, layers and keyframes.

## 4. Canonical planes

| Plane | Responsibility | Authority |
|---|---|---|
| Knowledge | concepts, science, methods, terminology | CAEA + specialist encyclopedias |
| Design | brief, narrative, mechanics, visual/audio direction | project specification |
| Object | reusable object identities, variants and dependencies | asset/object registry |
| Skill | executable human/agent capabilities and rubrics | skill registry |
| Prompt | reusable instructions and parameter contracts | prompt registry |
| Workflow | stages, dependencies, gates, retries and artifacts | workflow catalog |
| Execution | local apps, engines, scripts, AI models, render workers | adapter/model registries |
| Timeline/Scene | time, spatial composition, tracks, scenes, levels | native projects + interchange |
| Evidence | rights, provenance, tests, logs, hashes and approvals | project evidence store |
| Delivery | target packages, versions and release records | delivery manifest |

## 5. Production dimensions

Every project must declare, where applicable:
- output type and target platform;
- audience, purpose, tone and content rating;
- duration, resolution, aspect ratio, frame rate and color pipeline;
- interaction model, input devices, accessibility requirements;
- visual style, sound direction, language and localization;
- quality tier and performance budget;
- offline/online execution policy and hardware profile;
- source, license, attribution, consent and publication permissions;
- delivery formats, editable-source requirements and archive policy.

Unknown values remain UNKNOWN; do not silently invent them.

## 6. Reuse and dependency rules

- Objects, skills, prompts and workflows have independent stable identities.
- Scenario packs reference shared records; they do not copy them.
- Engine-specific settings live in adapters or presets, not in universal concepts.
- Keep source assets immutable; derived assets receive new identities and lineage.
- Use native project files as authoritative when interchange is lossy.
- Record conversion losses and unsupported features.
- Never mark a candidate tool or model installed, tested or licensed without evidence.

## 7. Related canonical systems

- [Media & Motion Foundry](README.md): project intake, provenance, adapters and rendering MVP.
- [Creative Arts & Engineering Atlas](../CREATIVE_ARTS_ATLAS/README.md): artistic knowledge and competency authority.
- [JARYAN Creative Studio](../JARYAN_CREATIVE_STUDIO/README.md): project metadata and product/API contracts.
- [Object Atlas](OBJECT_ATLAS.md), [Core Workflow](CORE_WORKFLOW.md), [Scenario Atlas](SCENARIO_ATLAS.md), [Core Skills](CORE_SKILLS.md), [Core Prompt Library](CORE_PROMPT_LIBRARY.md), [Knowledge Map](KNOWLEDGE_MAP.md).

## 8. Maturity

This document defines a target architecture. It does not imply that every listed workflow, adapter, engine, model or production capability is implemented. Refer to the existing Foundry README and roadmap for implementation evidence.
