# Universal Creative Production Workflow

**ID:** JARYAN-CORE-WORKFLOW-0001 · **Version:** 0.1.0 · **Status:** PROPOSED

## 1. The reusable workflow

The default factory workflow is a configurable dependency graph (DAG), not a rigid checklist. A small project may skip stages; a feature film or large game may expand them into hundreds of tasks.

1. **Capture intent** — preserve the user's request and source material.
2. **Clarify brief** — purpose, audience, output, constraints, references, success criteria.
3. **Classify product** — film, game, animation, motion, image, simulation, interactive or hybrid.
4. **Research & rights** — verify facts, source references, license, consent and use restrictions.
5. **Design architecture** — narrative/information structure, mechanics, world rules, interaction, style.
6. **Decompose objects** — create object graph, asset list, dependencies and reuse candidates.
7. **Plan production** — tasks, skills, tools, resources, schedule, gates and fallback routes.
8. **Prototype** — prove the riskiest visual, technical, interaction or narrative assumption.
9. **Author / generate** — create source objects and derivatives using approved tools.
10. **Assemble** — scene graph, level graph, timeline, composition, node graph or document structure.
11. **Animate / simulate / interact** — apply time, physics, state, input and procedural behavior.
12. **Sound & language** — dialogue, music, SFX, captions, localization and accessibility.
13. **Render / build / export** — produce target artifacts with pinned settings.
14. **Inspect & validate** — visual, audio, narrative, functional, performance, rights and format QA.
15. **Revise** — fix deviations, retain prior versions and rerun affected tests.
16. **Deliver** — masters, source projects, builds, manifests, evidence and usage notes.
17. **Archive & learn** — immutable source, checksums, reusable assets, lessons and change record.

## 2. Smallest useful workflow (idea → finished short)

`IDEA → BRIEF → OUTLINE → ASSET PLAN → SHOT/SCENE PLAN → GENERATE/AUTHOR → ASSEMBLE → SOUND → EXPORT → REVIEW → REVISE → DELIVER`

For a code-generated film, the authoring step can be a Python/Blender script, SVG/HTML animation, Motion Canvas/Remotion composition, procedural scene, or an AI-assisted generation adapter. The workflow must retain editable source and deterministic settings where feasible.

## 3. Workflow contracts

Every stage declares:
- stage ID, objective and entry conditions;
- required inputs and accepted schemas;
- responsible skill/agent and tool adapter;
- actions and parameter set;
- expected artifacts and output paths;
- resource budget, timeout and cancellation behavior;
- rights/privacy requirements;
- validation tests and acceptance criteria;
- retry/resume policy;
- evidence/logging and status.

## 4. Branches by output type

| Product | Primary assembly model | Typical specialized stages |
|---|---|---|
| Film/video | editorial timeline + shot graph | script, coverage, edit, color, captions, master |
| 2D animation | scene/shot + frame or rig timeline | design sheets, animatic, cleanup, compositing |
| 3D animation | scene graph + shot timeline | modeling, rig, layout, simulation, render passes |
| Motion graphics | composition + layers + keyframes | styleframes, type, easing, data binding, audio sync |
| Game | world/level graph + runtime state | mechanics, input, AI, gameplay, balancing, builds |
| Simulation | model graph + time-step solver | assumptions, calibration, scenarios, verification |
| Interactive/XR | scene graph + event/state graph | interaction, spatial UI, tracking, comfort, device QA |
| Still image/design | layer/vector/document graph | composition, typography, color, export/prepress |
| Audio | multitrack session + automation | record, edit, design, mix, master, loudness |
| Hybrid | linked graphs with shared object IDs | synchronization, interchange, integration QA |

## 5. Code-first production patterns

- **Scripted scene:** code creates geometry, cameras, lights, materials and animation.
- **Timeline-driven film:** code defines shots, timing, text, transitions and sound cues.
- **Node graph:** visual nodes define compositing, procedural materials, effects or logic.
- **Data-driven scene:** structured data controls objects, animation, camera and captions.
- **Template-driven production:** reusable composition plus variables and asset slots.
- **AI-assisted production:** model generates candidates; deterministic tools assemble and validate them.

Use a hybrid workflow: code for repeatability and structure, specialist applications for craft-sensitive refinement, and human review for creative judgment.

## 6. Gates

- G0 Intent accepted and source preserved.
- G1 Brief and acceptance criteria approved.
- G2 Rights and data handling cleared.
- G3 Prototype demonstrates feasibility.
- G4 Object graph and production plan reviewed.
- G5 Assembly is structurally valid.
- G6 Technical and creative QA completed.
- G7 Delivery package verified and approved.

A gate can be `PASS`, `FAIL`, `NOT RUN` or `BLOCKED`; never infer success from file existence alone.

## 7. Recovery and iteration

Use checkpoints after expensive stages. Preserve inputs and outputs, record tool/model versions, cache keys and hashes. If an upstream object changes, invalidate only dependent stages. Support cancellation, retries, partial renders, proxies and resumable chunks. Never rerun or overwrite unrelated approved work.

## 8. Simplicity principle

The user should be able to request: “Make a 45-second educational film about [topic] in [style] for [audience].” The factory should create a brief, script, storyboard, asset plan, timeline, voice/music/caption plan, render plan and QA checklist, then execute only capabilities that are installed, permitted and validated. Ask only for missing critical decisions.
