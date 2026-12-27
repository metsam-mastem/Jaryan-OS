# Universal Scenario & Product-Form Atlas

**ID:** JRY-SCENARIO-ATLAS-0001 · **Version:** 0.1.0  
**Status:** PROPOSED — scenario-neutral catalog for production planning

## 1. Governing model

A scenario is a configuration of a product form, audience, world/context, intent, constraints, object set, interaction model, style and delivery targets. It is not a separate factory.

`Scenario Pack = Intent + Product Form + Context + Objects + Skills + Prompts + Recipe + Quality Profile + Delivery Profile`

A scenario may combine several product forms. The same source objects can be reused across multiple scenarios; reuse must preserve identity, rights, version and lineage.

## 2. Product-form dimensions

| Product form | Primary structure | Typical deliverable |
|---|---|---|
| Narrative film | screenplay + scene/shot graph + editorial timeline | short, feature, series episode |
| Documentary | evidence/claim graph + interview/footage timeline | documentary, reportage |
| Advertisement | message hierarchy + brand assets + shot timeline | spot, campaign |
| Explainer | concept graph + visual metaphor + narration timeline | educational short |
| 2D animation | scene/shot + frame or rig timeline | animated short/series |
| 3D animation | scene graph + rig/simulation + render timeline | CGI sequence |
| Stop motion | physical set + capture sequence + frame timeline | stop-motion short |
| Motion graphics | composition graph + layers + keyframes | title, infographic, opener |
| Video essay | argument/claim graph + media timeline | essay, commentary |
| Music video | music structure + performance/visual timeline | music video |
| Game | world/level graph + runtime state | 2D/3D game |
| Interactive story | narrative graph + player choice/state | branching narrative |
| Simulation | model graph + solver/time-step | scientific/industrial simulation |
| Visualization | data schema + visual grammar + interaction | scientific/data visualization |
| XR experience | spatial scene + interaction/state graph | VR/AR/MR experience |
| Projection/live visual | canvas/surface map + cue timeline | stage visuals, projection mapping |
| Product visualization | CAD/mesh + material/light/camera setup | product film/stills |
| Architecture visualization | BIM/CAD/scene + camera path | walkthrough, stills |
| Training/safety media | procedure graph + scenarios + assessment | training module |
| UI/product demo | interface states + task flow + capture timeline | product walkthrough |
| Social content | channel constraints + modular story beats | vertical clips, reels |
| Print/editorial | document/layer graph + prepress profile | poster, brochure, book |
| Audio drama/podcast | script + multitrack session | episode, audio fiction |
| Interactive installation | sensor/event graph + spatial output | installation |
| Digital twin | source model + telemetry/state + visualization | operational twin |

## 3. Scenario families

### A. Narrative and performance
- science fiction, fantasy, mystery, thriller, comedy, drama, horror, romance, adventure;
- historical fiction, alternate history, myth retelling, folklore, speculative futures;
- character study, ensemble drama, anthology, episodic series, silent film.

### B. Real-world and evidence-led
- nature, science, engineering, history, culture, travel, craft, biography;
- investigative reporting, oral history, archival reconstruction, field observation;
- process documentary, behind-the-scenes, product teardown, experiment record.

### C. Interactive and ludic
- platformer, action-adventure, RPG, strategy, tactics, puzzle, roguelike;
- racing, sports, rhythm, party, management, city builder, survival, simulation;
- interactive fiction, escape room, educational game, sandbox, procedural exploration.

### D. Learning and communication
- classroom explainer, microlearning, tutorial, technical training, onboarding;
- public information, museum exhibit, scientific visualization, interactive textbook;
- language learning, skill rehearsal, scenario-based assessment.

### E. Commercial and identity
- brand film, product launch, campaign, social series, event opener;
- logo reveal, title sequence, product configurator, e-commerce visualization;
- sportswear/apparel lookbook, print campaign, packaging and retail media.

### F. Experimental and generative
- abstract animation, generative art, data-driven film, audiovisual performance;
- procedural worlds, algorithmic choreography, interactive poem, shader study;
- mixed-media collage, photogrammetry film, volumetric capture experiment.

## 4. Scenario pack record

Every scenario pack declares:

- `scenario_id`, title, revision, owner, maturity;
- intended audience, purpose, message and success measure;
- product forms and delivery channels;
- narrative or information structure;
- world/context and factuality constraints;
- reusable object IDs and required object types;
- required skills and roles;
- prompt IDs and variable bindings;
- production recipe IDs and stage graph;
- selected engine/tool adapters and availability states;
- rights, consent, safety and accessibility constraints;
- resource profile and quality tier;
- acceptance tests, evidence and known limitations;
- variants and links to related scenario packs.

## 5. Composition rules

1. Keep the scenario pack thin: it references canonical objects, skills, prompts, adapters and recipes.
2. Keep universal instructions in the universal prompt library; put scenario-specific context in scenario data.
3. Keep object specifications independent of a particular scenario.
4. Keep tool settings in versioned adapter profiles, not embedded as unstructured prompt prose.
5. Keep factual claims traceable to sources for documentary, training and scientific outputs.
6. Keep user-generated and third-party rights/consent explicit.
7. Keep platform-specific constraints in delivery profiles.
8. Do not fork the same recipe for cosmetic changes; use parameters/variants.
9. Fork only when the production logic or acceptance criteria materially differ.
10. A scenario pack is not production-ready until a representative run is tested.

## 6. Example combinations

| Scenario | Product forms | Shared objects | Distinctive recipe |
|---|---|---|---|
| NEON FRONTIER | game + film + animation + motion | Nara, Pulse, Quiet District, Memory Shard | cross-media world-to-vertical-slice |
| Mountain road safety | explainer + simulation + interactive quiz | road, vehicle, signs, weather | evidence-led safety visualization |
| Ancient city reconstruction | documentary + 3D environment + walkthrough | buildings, terrain, artifacts, maps | source-to-reconstruction |
| Sportswear launch | product visualization + brand film + social | garment, logo, athlete, print pattern | product-to-campaign |
| Solar system learning | animation + data visualization + interactive | celestial bodies, orbit, scale data | science-to-interactive explainer |
| Mystery escape room | game + interactive story + sound drama | rooms, clues, locks, audio cues | branching puzzle system |

## 7. First production slate

Choose one small, measurable proving project from each distinct family, not all at once:

1. **NEON FRONTIER** — cross-media narrative/game.
2. **SIGNAL / NOISE** — 60-second abstract code-generated motion film.
3. **FIELD NOTES** — evidence-led mini documentary with captions and source cards.
4. **ORBIT LAB** — interactive scientific visualization.
5. **THREAD / FORM** — sportswear product film + motion identity.
6. **THE LAST ARCHIVE** — branching audio-visual interactive story.

The slate is a portfolio proposal. Only NEON FRONTIER currently has project source files in this repository branch.

## 8. Scenario QA

Review narrative clarity, audience fit, factual integrity, interaction comprehension, object reuse, rights/consent, accessibility, platform constraints, technical integrity, editability and provenance. Use `PASS`, `FAIL`, `NOT RUN`, `BLOCKED`; do not turn an authored concept into a verified result.
