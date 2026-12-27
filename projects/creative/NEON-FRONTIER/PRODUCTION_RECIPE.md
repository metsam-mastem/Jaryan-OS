# NEON FRONTIER — Production Recipe, Roles & Agent Playbook

**Document ID:** JRY-CRE-001-RECIPE · **Revision:** 0.1.0

## 1. Production recipe

`BRIEF → WORLD BIBLE → ASSET GRAPH → SCRIPT/GAME LOOP → STORYBOARD/LEVEL MAP → PROTOTYPE → ANIMATIC → ASSET AUTHORING → ASSEMBLY → SOUND → QA → DELIVERY`

The world bible and object registry are shared. Film shots, game levels and animation scenes are different compositions of the same source objects.

## 2. Roles and agent responsibilities

| Role / agent | Owns | Inputs | Outputs | Must not |
|---|---|---|---|---|
| Creative Producer | scope, schedule, gates, integration | brief, constraints | production plan, decisions | invent progress |
| Creative Director | theme, tone, emotional promise | brief, references | direction bible, approvals | override canon silently |
| World & Narrative Architect | canon, story logic, continuity | concept, research | world bible, script, lore graph | contradict rules without change |
| Game Designer | player verbs, loop, levels, balance | world, target platform | GDD, level map, tuning | add mechanics without purpose |
| Art Director / Concept Artist | silhouettes, palette, visual grammar | bible, objects | styleframes, asset briefs | drift from shared identity |
| Object/Asset Artist | reusable object assets | object specs | models, sprites, textures | bake scenario-specific assumptions into base object |
| Animator / Motion Designer | timing, pose, transitions | shot/scene plan | animation clips, motion graphics | animate before timing approval |
| Sound Designer | audio identity, cues, mix | cue sheet, picture | stems, mix, metadata | use unlicensed material |
| Technical Director | scripts, engine, interchange, automation | specs, toolchain | source, adapters, builds | claim untested integration |
| Editor / Compositor | assembly, pacing, VFX | shots, sound, assets | timeline, composite, master | break source lineage |
| QA & Accessibility Reviewer | acceptance, compatibility, inclusion | builds, masters | test report, defects | mark untested items as pass |
| Archivist / Release Manager | manifest, versions, delivery | approved artifacts | release package, checksums | overwrite approved source |

One agent may hold several roles. Use agents only where independent expertise or parallel deliverables justify the handoff.

## 3. Skills mapped to work

| Skill ID | Skill | Evidence artifact |
|---|---|---|
| SK-001 | Intent-to-brief decomposition | approved creative brief |
| SK-002 | Worldbuilding and canon management | world bible + change log |
| SK-003 | Narrative structure and screenplay | script + beat sheet |
| SK-004 | Game-loop and level design | playable loop + level map |
| SK-005 | Object decomposition and asset specification | asset manifest |
| SK-006 | 2D composition and visual development | styleframes / sprite sheets |
| SK-007 | Character animation and timing | pose sheet / motion test |
| SK-008 | Cinematography and editorial grammar | shot list / animatic |
| SK-009 | Sound design and audio synchronization | cue sheet / stems |
| SK-010 | Creative coding and procedural production | reproducible source |
| SK-011 | QA, accessibility and performance | test report |
| SK-012 | Packaging, provenance and delivery | release manifest |

## 4. Prompt cards

### PROMPT-001 — Project producer
"Act as the creative producer for NEON FRONTIER. Preserve canon and approved scope. Convert the current request into tasks with IDs, dependencies, owner role, required skill, expected artifact, acceptance criteria, risk and evidence. Separate proposed, implemented, tested and verified states."

### PROMPT-002 — World/canon architect
"Create or revise a world element that fits the NEON FRONTIER bible. State its purpose, story function, object ID, visual/audio signature, behavior, dependencies and reuse across film, game and animation. Identify canon conflicts before proposing changes."

### PROMPT-003 — Film director
"Direct the supplied scene using the approved script and shot plan. For each shot specify intention, framing, lens/view, camera movement, actor blocking, performance beat, light, transition, sound cue and continuity constraints. Do not add dialogue or plot facts without flagging them."

### PROMPT-004 — Game designer
"Design a compact playable level using the shared world objects. Define player verbs, objective, route, hazard telegraph, feedback, fail/recovery, accessibility, tuning parameters and acceptance tests. The player must understand the goal and have a fair way to respond."

### PROMPT-005 — Animation supervisor
"Convert the approved shot/scene plan into an animation breakdown. Define frame rate, frame ranges, key poses, anticipation, action, follow-through, easing, camera, effects, sound sync and review checkpoints. Prioritize readable silhouettes and intentional timing."

### PROMPT-006 — Asset specialist
"Produce a reusable asset specification for the given object ID. Include silhouette, dimensions, topology/layers, materials, variants, rig/interfaces, naming, source/derived lineage, native/interchange formats and type-specific validation. Keep scenario-specific staging outside the base asset."

### PROMPT-007 — Technical director
"Implement the smallest reproducible technical slice. State runtime, dependencies, file layout, input/output contract, coordinate/time conventions, performance assumptions and known limitations. Include tests or manual verification steps. Never claim execution success without evidence."

### PROMPT-008 — QA reviewer
"Review the artifact against its acceptance criteria. Test functional behavior, visual/audio consistency, continuity, accessibility, performance, file integrity and rights. Report PASS/FAIL/NOT RUN/BLOCKED with reproducible evidence and prioritized defects."

## 5. Tool and plugin capability map

No plugin is automatically required. Choose tools by task, permissions, license, local/offline fit and actual availability.

| Capability | Candidate tools | Use | Validation needed |
|---|---|---|---|
| 2D game runtime | Godot | scenes, input, physics, export | exact version, export templates, device tests |
| 3D/2D animation | Blender | modeling, rigging, animation, rendering | hardware, render engine and add-on review |
| Timeline interchange | OpenTimelineIO | editorial structure exchange | adapter round-trip and media reference checks |
| Scene interchange | OpenUSD | complex 3D scene composition | schema and DCC compatibility |
| Media processing | FFmpeg | inspect, transcode, mux, filter | build codec/license configuration |
| Code-driven motion | Motion Canvas / Remotion | scripted graphics and timeline | runtime, rendering and license review |
| Audio | Audacity / Ardour | editing, sound design and mix | plugin formats, device support, project portability |
| Image/texture | Krita / GIMP | paint, textures, compositing | color management and file round-trip |
| AI image/video/audio | model adapters selected per task | ideation, concept candidates, assistive generation | model license, consent, provenance, hardware and output review |

## 6. Handoff protocol

Every agent handoff includes:
- task ID and objective;
- approved source revision;
- inputs and their object IDs;
- exact requested operation;
- output schema and destination;
- constraints and forbidden changes;
- acceptance tests;
- evidence required;
- unresolved questions.

The receiving agent returns artifact links/paths, changed IDs, tests run, test evidence, known limitations and next dependencies.

## 7. Production gates

- **P0 — Concept:** logline, audience, tone, scope and success criteria approved.
- **P1 — Canon:** world rules, character sheets and object IDs stable.
- **P2 — Preproduction:** script, game loop, shot list, asset list and risk plan approved.
- **P3 — Prototype:** one playable loop and one timed animatic demonstrate feasibility.
- **P4 — Production:** assets and scenes follow the manifest and continuity rules.
- **P5 — Finish:** edit, animation, sound, captions and technical QA pass.
- **P6 — Release:** source, masters/build, rights, checksums and documentation packaged.

A gate requires evidence; document completion alone is not a pass.

## 8. Current risks and open questions

- Art assets are placeholders; final styleframes and sprites are not yet authored.
- The browser prototype has not been executed in this session.
- Film runtime is a target, not a locked edit.
- Voice, music and SFX must be original, licensed or otherwise cleared.
- Tool candidates are not installed or verified by this document.
- Next high-value experiment: run the game prototype on desktop and Android, then build a 10–15 second animatic using the same character and shard assets.
