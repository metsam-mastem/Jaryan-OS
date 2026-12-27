# Universal Creative Knowledge Map

**ID:** JARYAN-CREATIVE-KNOWLEDGE-0001 · **Version:** 0.1.0 · **Status:** PROPOSED

## 1. Knowledge architecture

This map is an index across existing Jaryan knowledge authorities. It must link records rather than duplicate them.

| Knowledge territory | Core topics | Connected production use |
|---|---|---|
| Aesthetics & art theory | aesthetics, semiotics, criticism, art history, style | direction, interpretation, critique |
| Narrative sciences | narratology, dramaturgy, rhetoric, information design | film, games, explainers, interactive stories |
| Perception & cognition | visual perception, auditory perception, attention, memory, affect | composition, sound, UX, pacing |
| Mathematics | algebra, calculus, linear algebra, probability, statistics, optimization | geometry, simulation, procedural generation |
| Geometry & topology | Euclidean/projective geometry, curves, meshes, topology, coordinate systems | 2D/3D objects, camera, spatial worlds |
| Physics | mechanics, optics, acoustics, thermodynamics, fluid/solid mechanics | animation, lighting, sound, simulation |
| Computer graphics | raster/vector, sampling, shading, rendering, compositing, color | image, 3D, VFX, display |
| Computer vision | image formation, segmentation, tracking, depth, reconstruction | ingest, reference analysis, VFX |
| Animation & movement | kinematics, dynamics, biomechanics, timing, interpolation | character, motion design, simulation |
| Color science | colorimetry, color spaces, transfer functions, HDR, display transforms | grading, consistency, delivery |
| Acoustics & DSP | waves, sampling, filtering, synthesis, psychoacoustics, spatial audio | dialogue, music, sound effects |
| Software & systems | algorithms, data structures, APIs, graphs, concurrency, versioning | creative coding and automation |
| AI & generative models | diffusion, transformers, GANs, multimodal models, evaluation | assisted creation and analysis |
| Game/interaction theory | mechanics, feedback, state, balance, usability, multiplayer | games, XR, interactive work |
| Production & operations | scheduling, pipeline, asset management, collaboration, version control | repeatable production |
| Rights & ethics | copyright, licenses, consent, privacy, cultural protocols, provenance | lawful and responsible creation |
| Accessibility | captions, audio description, contrast, input alternatives, motion sensitivity | inclusive delivery |
| Preservation | formats, codecs, checksums, migration, archival metadata | long-term reproducibility |

## 2. Formal methods and mathematical toolkit

Coordinate systems and transforms; matrices and quaternions; perspective and orthographic projection; Bézier/NURBS splines; mesh topology; differential geometry; sampling and aliasing; Fourier analysis; convolution; interpolation; numerical integration; rigid-body and continuum mechanics; probability and stochastic processes; graph theory; finite-state machines; optimization; information theory; color transforms and signal quantization.

Every equation or algorithm record must state variables, units, assumptions, domain, boundary conditions, numerical limitations and a worked example.

## 3. Technical standards and interchange families

- **OpenUSD:** composition and interchange of complex 3D scene descriptions; verify supported schemas and application adapters. Official documentation: https://openusd.org/release/intro.html
- **OpenTimelineIO (OTIO):** editorial timing and structure with references to external media; it is not a media container. https://opentimeline.io/
- **glTF 2.0:** runtime-oriented 3D asset interchange; verify extension support per target engine. https://www.khronos.org/gltf/
- **OpenEXR:** high-dynamic-range image and render-pass interchange. https://openexr.com/
- **OpenColorIO:** color management configuration and transforms. https://opencolorio.org/
- **FFmpeg:** media inspection, filtering, encoding and muxing; exact codec availability depends on build. https://ffmpeg.org/documentation.html
- **WebVTT:** timed text tracks for captions, subtitles and descriptions. https://www.w3.org/TR/webvtt1/

These standards serve different layers; none is a universal project container. Preserve native project files and test round trips.

## 4. Research record requirements

Each knowledge record needs a stable concept ID, definition, scope, synonyms, parent/child relations, equations/units where applicable, methods, examples, failure modes, safety/ethics, sources, version/access date, evidence class, confidence/uncertainty, reviewer and revision history.

## 5. Evidence classes

- Standard/specification
- Peer-reviewed research
- Official vendor documentation
- Reproducible implementation/test
- Independent technical evaluation
- Practitioner report
- Hypothesis or proposed method

Do not treat vendor claims as independent validation. Preserve conflicts and version differences.

## 6. Learning and validation

Every learning module should include objectives, prerequisites, explanation, worked example, practice task, expected artifact, rubric, common errors and references. Practical skill evidence should be attached to a specific context and version, not generalized into an unqualified expertise score.
