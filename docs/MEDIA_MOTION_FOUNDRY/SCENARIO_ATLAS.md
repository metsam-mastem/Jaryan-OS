# Scenario & Product-Form Atlas

**ID:** JARYAN-SCENARIO-ATLAS-0001 · **Version:** 0.1.0 · **Status:** PROPOSED

## 1. Rule

Scenarios configure the universal workflow, object graph, skill set, prompts, toolchain and acceptance profile. They do not create isolated production architectures.

## 2. Film and video scenarios

- Narrative short, feature film, episodic series, web series.
- Documentary, reportage, interview, archival reconstruction.
- Advertisement, brand film, product demo, explainer.
- Music video, lyric video, concert visual, live session.
- Educational lesson, lecture capture, tutorial, training film.
- News package, sports recap, event film, social short.
- Experimental film, abstract visual poem, essay film.
- Virtual production, previs, animatic, pitch film.

Core object graph: project → sequence → scene → shot → take/clip → track → effect → master.

## 3. Animation scenarios

- 2D frame-by-frame, cut-out/rigged 2D, puppet, vector animation.
- 3D character animation, stylized CGI, photoreal CGI.
- Stop-motion, clay, paper, object and replacement animation.
- Motion capture, performance capture, procedural animation.
- Motion-comic, animated infographic, title sequence.
- Hybrid live-action + animation, projection and stage animation.

Core objects: character, rig, control, action, pose, frame, background, prop, camera, light, render layer.

## 4. Game scenarios

- Platformer, metroidvania, action, fighting, beat-'em-up.
- Adventure, point-and-click, narrative, visual novel, interactive fiction.
- RPG, action RPG, tactical RPG, roguelike, roguelite.
- Strategy, RTS, turn-based, grand strategy, tower defense.
- Simulation: vehicle, flight, farming, city, factory, life, economy, physics.
- Racing, sports, rhythm, music, party, board/card, puzzle.
- Survival, horror, stealth, sandbox, crafting, open world.
- Multiplayer co-op, competitive, MMO-like, asynchronous.
- Serious games, educational games, training and accessibility-first games.
- Experimental, generative, location-based and mixed-reality games.

Core object graph: game → mode → world → level/scene → entity/component → state/event → UI/audio → build.

## 5. Interactive and spatial scenarios

- Interactive websites and data stories.
- Museum, gallery and public-space installations.
- AR product/learning overlays; VR environments; MR collaboration.
- Projection mapping, immersive rooms, dome and planetarium.
- Digital twins, operational visualization and simulation dashboards.
- Interactive theatre, live performance systems and audience participation.

## 6. Still-image and design scenarios

Photography, retouching, illustration, concept art, character sheets, comics, posters, packaging, branding, editorial layouts, UI assets, maps, diagrams, scientific plates, product visualization and print production.

## 7. Audio-first and sonic scenarios

Podcast, audiobook, radio drama, soundscape, field recording, game audio, interactive music, soundtrack, Foley library, voice-over, dubbing, spatial audio and music visualization.

## 8. Simulation and visualization scenarios

Scientific visualization, engineering simulation, procedural city/world generation, architectural visualization, product configurators, training simulators, digital humans, crowd simulation, fluid/cloth/rigid-body simulation and data-driven animation. Each simulation must expose assumptions, units, solver, boundary conditions, calibration and verification; visual plausibility is not scientific validation.

## 9. Scenario pack contract

Each pack references:
- product-form ID and intended audience;
- brief template and required variables;
- narrative/information/mechanics schema;
- object types and starter object graph;
- workflow IDs and stage overrides;
- skills and prompt IDs;
- adapter/tool capability requirements;
- technical delivery profile;
- quality rubric, accessibility and rights gates;
- reference sources and maturity state.

## 10. Starter scenario packs

1. **Micro-film:** 30–90 second story, 3–8 shots, simple sound and captions.
2. **Explainer:** claim map → script → storyboard → diagrams → voice → edit → captions.
3. **Animated short:** character/world sheets → animatic → assets → animation → composite.
4. **Game vertical slice:** one mechanic, one level, one playable loop, instrumentation and build.
5. **Interactive story:** branching narrative graph, state model, accessible interface and export.
6. **Motion identity:** logo/type system, styleframes, keyframes, audio sting and format variants.
7. **Product visualization:** reference capture, CAD/mesh cleanup, materials, lighting, turntable and still/video exports.
8. **Simulation demo:** model assumptions, input dataset, solver, visual mapping, comparison and report.
9. **Music visualizer:** audio analysis, beat/section map, procedural visuals, synchronized render.
10. **Virtual environment:** modular environment kit, lighting, navigation, interaction and performance profile.

All packs are templates, not evidence that every engine or adapter is available.
