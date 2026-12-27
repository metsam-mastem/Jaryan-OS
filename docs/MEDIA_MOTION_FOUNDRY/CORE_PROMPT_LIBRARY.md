# Universal Creative Production Prompt Library

**ID:** JARYAN-CORE-PROMPTS-0001 · **Version:** 0.1.0 · **Status:** PROPOSED

## 1. Prompt design rules

Prompts are reusable task contracts. Keep the universal prompt separate from scenario data, object specifications, engine settings and execution permissions. Use explicit variables. Never claim that a prompt can execute a tool or produce a file unless a connected execution capability actually exists.

## 2. Universal prompt envelope

```yaml
prompt_id: JARYAN-PROMPT-CORE-000
version: 0.1.0
task: "{{task}}"
project_context: "{{project_context}}"
product_form: "{{film|game|animation|motion|image|simulation|interactive|hybrid}}"
objective: "{{objective}}"
audience: "{{audience}}"
references: "{{references}}"
constraints: "{{constraints}}"
inputs: "{{input_assets_and_data}}"
required_outputs: "{{artifacts}}"
tool_policy: "{{local|hybrid|remote_opt_in}}"
quality_profile: "{{draft|standard|high|cinema|mobile|custom}}"
rights_and_consent: "{{verified_state}}"
acceptance_criteria: "{{tests_and_rubric}}"
return_format: "{{brief|plan|schema|code|asset|report}}"
```

## 3. Core prompts (scenario-neutral)

### P-001 — Intent to production brief
"Convert the request into a production brief. Preserve the user's intent. Identify objective, audience, product form, message, constraints, references, deliverables, unknowns, risks, rights requirements and measurable acceptance criteria. Separate facts, assumptions and recommendations. Ask only for missing critical information."

### P-002 — Architecture and workflow planner
"Design the smallest complete production architecture for this brief. Select the appropriate scene/timeline/level/composition model; decompose reusable objects; map dependencies; identify skills, tools, adapters, data, checkpoints, resource budgets, fallback paths and QA gates. Prefer existing Jaryan capabilities. Mark unavailable capabilities as NOT_IMPLEMENTED or NOT_VERIFIED."

### P-003 — Universal object specification
"Specify the requested object independently of any scenario. Define identity, purpose, form, dimensions/units, coordinate system, structure, components, materials/appearance, behavior, temporal properties, interfaces, variants, dependencies, source/rights, native and interchange formats, quality criteria and test cases. Omit irrelevant fields and state unknowns."

### P-004 — Reference analysis
"Analyze supplied references. Describe observable attributes only; extract composition, structure, camera, palette, materials, lighting, motion, sound and style where visible/audible. Separate observation from inference. Identify uncertainty, contradictions, rights and missing views. Do not invent unseen details."

### P-005 — Scene/world/composition builder
"Construct a reusable scene specification from approved objects. Define spatial hierarchy, transforms, layers, timeline/state, camera/view, lighting, audio, interactions, dependencies and optimization constraints. Preserve stable object IDs and make the result editable."

### P-006 — Story/information architecture
"Create a coherent beginning, development and ending for the target audience. Define premise, intent, structure, beats, scenes/sections, transitions, pacing, emotional/information progression and final resolution. For factual work, map claims to sources and flag unsupported claims."

### P-007 — Scripted production/code generator
"Produce a deterministic, maintainable implementation plan and source code for the requested artifact. State language, runtime, dependencies, input/output paths, configuration, coordinate/time conventions, error handling and reproducibility. Use modular functions and data-driven parameters. Do not execute code or claim successful rendering without execution evidence."

### P-008 — Asset and object production
"Generate or author a production-ready object plan. Include source specification, geometry/content layers, naming, materials, rig/animation if needed, variants, level-of-detail, texture/audio budgets, export settings and validation. Preserve original sources and create new derived IDs."

### P-009 — Timeline and synchronization
"Build a timeline with explicit timebase, duration, tracks, clips, source ranges, transitions, keyframes, markers, captions, audio cues and synchronization rules. Keep media essence external when using editorial interchange formats. Report unsupported conversions."

### P-010 — Multimodal QA
"Evaluate the artifact against its brief and acceptance criteria. Inspect semantic correctness, continuity, visual/audio quality, temporal stability, interaction, accessibility, performance, file integrity, rights and provenance. Report severity, evidence, root cause, correction and retest. Use PASS, FAIL, NOT RUN or BLOCKED."

### P-011 — Optimization
"Profile the target workload and propose measured optimizations for geometry, textures, draw calls, memory, CPU/GPU, codecs, caching, batching, streaming and render time. Preserve approved quality. Never invent benchmark values; distinguish measured results from estimates."

### P-012 — Delivery and archive
"Prepare the final package: master/build, editable source, dependencies manifest, asset manifest, licenses/attributions, prompts/settings, model/tool versions, checksums, QA report, known limitations and archive instructions. Verify all paths and outputs before declaring delivery complete."

## 4. Object-specific prompt overlays

Use P-003 plus one typed overlay:
- Character: anatomy/design, silhouette, expression, rig, controls, performance, voice and consent.
- Prop/product: dimensions, function, assembly, material, tolerances, variants and interaction.
- Environment: spatial bounds, terrain/architecture, climate, navigation, lighting and population.
- Creature/organic: morphology, locomotion, growth, behavior and biological plausibility.
- Vehicle/machine: components, constraints, kinematics, controls, safety and simulation assumptions.
- Camera/light: optics, projection, exposure, intensity, color and motion.
- Audio: source, duration, sample rate, channels, loudness, spatial placement and rights.
- Text/UI: semantic hierarchy, language, reading order, localization and accessibility.
- Data/diagram: schema, units, source, mapping, uncertainty and legibility.
- Code/logic: interfaces, state, deterministic behavior, tests, permissions and dependencies.

## 5. Scenario overlays

A scenario pack supplies only its specific variables: film shot list, game mechanics and levels, animation rig/frame plan, motion composition, simulation model or interactive event graph. Do not fork the core prompt for every genre.

## 6. Prompt evaluation rubric

Score independently: intent fidelity; completeness; ambiguity; technical correctness; constraint compliance; reproducibility; output usability; rights/safety; and testability. Store prompt version, inputs, resolved variables, model/tool revision, outputs and review result.
