# Universal Object & Asset Atlas

**ID:** JARYAN-OBJECT-ATLAS-0001 · **Version:** 0.1.0 · **Status:** PROPOSED

## 1. Definition

An object is any independently identifiable, reusable or addressable element used to describe, author, simulate, render, interact with or deliver a creative work. It may be physical, digital, abstract, temporal, spatial, executable or informational.

Objects are independent of scenarios. A chair can appear in a film, game, architectural visualization, animation, simulation or XR scene without changing its base identity.

## 2. Universal object families

| Family | Examples | Core properties |
|---|---|---|
| Actor / Character | human, creature, robot, avatar, NPC | identity, appearance, behavior, rig, voice, state |
| Prop / Product | tool, furniture, vehicle, device, weapon-like fictional prop | dimensions, materials, function, variants, attachments |
| Environment | terrain, room, city, planet, underwater world | spatial bounds, climate, layers, navigation |
| Structure | building, bridge, machine, stage, set | components, constraints, assembly, safety |
| Organic entity | plant, animal, microorganism, ecosystem | morphology, growth, animation, behavior |
| Geometry | mesh, curve, point cloud, volume, CAD solid | topology, units, coordinate frame, precision |
| Surface / Material | paint, skin, fabric, glass, liquid, shader | base color, roughness, reflectance, normal, transparency |
| Image / Graphic | photo, illustration, icon, poster, texture, sprite | dimensions, color space, layers, alpha |
| Text / Typography | title, subtitle, script, label, UI copy | language, font, timing, layout, semantics |
| Audio object | dialogue, music, ambience, Foley, SFX | sample rate, channels, loudness, duration, rights |
| Motion object | action, gesture, camera move, choreography | time range, coordinate space, rig, curves |
| Camera / Lens | perspective, orthographic, virtual camera | projection, focal length, sensor, exposure |
| Light / Atmosphere | point light, sun, fog, cloud, smoke | spectrum/color, intensity, volume, falloff |
| Particle / Simulation | fire, water, cloth, hair, destruction | solver, parameters, cache, determinism |
| Scene / Set / Level | film scene, 3D set, game level, stage | graph, spatial layout, timeline, entry/exit |
| UI / Interaction | menu, HUD, button, dialogue choice, control | state, input, accessibility, feedback |
| Data / Signal | chart, graph, sensor stream, procedural field | schema, units, sampling, provenance |
| Code / Logic | script, shader, behavior tree, node graph | language, dependencies, permissions, tests |
| Document / Narrative | brief, screenplay, lore, dialogue, storyboard | authorship, version, structure, rights |
| Timeline / Composition | sequence, track, clip, keyframe, transition | timebase, ordering, references |
| Package / Deliverable | project, build, master, archive, asset bundle | format, version, checksums, target |

## 3. Object lifecycle

`CONCEPT → SPECIFIED → BLOCKOUT → AUTHORED → REVIEWED → APPROVED → INTEGRATED → VALIDATED → RELEASED → ARCHIVED`

Allowed side states: `DRAFT`, `BLOCKED`, `REJECTED`, `DEPRECATED`, `UNKNOWN`. State changes require evidence and an actor.

## 4. Universal object record

Minimum record fields:
- `object_id`: stable Jaryan identifier;
- `name`, `type`, `description`;
- `purpose`, `context_tags`, `scenario_links`;
- `source_asset_ids`, `derived_from`, `dependencies`;
- `spatial`: units, coordinate system, dimensions, transform, bounds;
- `temporal`: timebase, duration, frame range, animation tracks;
- `appearance`: style, palette, materials, textures, color space;
- `behavior`: state, actions, rules, interaction contract;
- `technical`: native format, interchange format, version, toolchain;
- `rights`: creator, source, license, attribution, consent, permitted uses;
- `provenance`: SHA-256, lineage, generation parameters, model/tool revision;
- `quality`: rubric, validation results, known defects;
- `status`, `revision`, `created_at`, `updated_at`.

Fields are conditional by object type. Do not force meaningless fields onto a still image or a sound file.

## 5. Object operations

`CREATE, IMPORT, INSPECT, NORMALIZE, DERIVE, VARIANT, INSTANCE, LINK, COMPOSE, ANIMATE, SIMULATE, VALIDATE, PACKAGE, ARCHIVE`.

Operations must be non-destructive by default. Overwrite requires explicit approval and revision-aware safeguards.

## 6. Object skills

Shared object skills include reference analysis, specification, measurement, decomposition, naming, topology/structure design, material assignment, rigging, animation, procedural generation, optimization, validation, documentation and rights review. Domain-specific skills attach through typed capability relations.

## 7. Cross-scenario reuse examples

- A character object may become a film performer, game player/NPC, animation rig or XR avatar.
- A building may become a film set, game environment, architectural visualization or digital twin.
- A vehicle may be a prop, drivable game entity, simulation body or product visualization.
- A sound asset may be a film cue, game event, UI signal or spatial installation element.
- A data graph may become a film overlay, motion graphic, interactive dashboard or game system visualization.

## 8. Quality dimensions

Identity integrity; semantic correctness; geometric/visual/audio fidelity; temporal/spatial consistency; technical compatibility; accessibility; performance; editability; provenance; rights; and integration fitness. Each type uses a relevant subset and explicit test method.
