# NEON FRONTIER — World & Art Bible

**Document ID:** JRY-CRE-001-WORLD · **Revision:** 0.1.0

## 1. World rules

The city of Veyra runs on a network called THE GRID. Officially, the grid stores energy and transit records. Secretly, it stores fragments of human memory as signal patterns. During a scheduled blackout, a hidden signal leaks from THE QUIET, a district erased from public maps.

Rules:
1. Memory fragments are incomplete and subjective; they are not omniscient recordings.
2. The grid can replay a voice or sensory impression, but cannot restore a person.
3. Every shard produces a recognizable three-note motif.
4. PULSE can interpret signals but may misunderstand human intent.
5. The Warden is a security process, not a monster; it responds to detected movement and signal exposure.

## 2. Characters

### NARA — protagonist
- Role: courier, player avatar, film lead.
- Silhouette: compact jacket, asymmetric satchel, bright wrist signal.
- Palette: dark neutral base; amber signal accent.
- Behavior: cautious idle, quick run, low slide, focused pickup, moment of stillness on revelation.
- Voice: concise, observant; emotion shown through pauses more than exposition.
- Shared object ID: `OBJ-CHAR-NARA-001`.

### PULSE — relay companion
- Role: navigation aid and narrative counterpoint.
- Silhouette: small floating lozenge with one circular lens.
- Motion: hover drift, quick tilt when detecting a signal, dim pulse when uncertain.
- Sound: two soft ticks followed by a low harmonic.
- Shared object ID: `OBJ-CHAR-PULSE-001`.

### THE WARDEN — patrol hazard
- Role: readable obstacle and pressure mechanic.
- Shape: vertical scanning beacon / compact drone.
- Behavior: patrols a bounded route, emits a warning cone, causes a short reset on contact.
- Shared object ID: `OBJ-CHAR-WARDEN-001`.

## 3. Locations

| ID | Location | Story and gameplay purpose |
|---|---|---|
| LOC-QUIET-01 | The Quiet Transitway | tutorial space; teaches movement and signal reading |
| LOC-ARCHIVE-02 | Flooded Memory Archive | reveals the cost of the grid; second act |
| LOC-RELAY-03 | The Last Relay | climax and final choice |

## 4. Reusable props and objects

| ID | Object | Required properties |
|---|---|---|
| OBJ-SHARD-001 | Memory shard | amber core, cyan fringe, three-note audio cue |
| OBJ-GATE-001 | Relay gate | three sockets, state: locked/open |
| OBJ-PULSE-001 | Signal pulse VFX | expanding ring, short decay, additive glow |
| OBJ-SIGN-001 | Transit signage | fictional glyph system, legible icon + text |
| OBJ-ENV-001 | Modular rail wall | repeatable panels, vents, cable sockets |
| OBJ-ENV-002 | Platform floor | modular tile, puddle variant, collision bounds |
| OBJ-UI-001 | Objective HUD | shard count, readable text, non-color status |
| OBJ-AUD-001 | Memory motif | three-note signature, stems and variations |

## 5. Visual grammar

- Primary colors: deep ink `#101522`, electric cyan `#48E5E8`, signal amber `#FFB547`, muted steel `#637080`, pale mist `#DDE7E8`.
- Cyan means active system; amber means human memory or objective. Always pair color with shape/icon/text.
- Use large readable silhouettes; avoid excessive micro-detail.
- Glow is reserved for interactive signals and memory phenomena.
- Background detail must not compete with the playable route.
- Film and gameplay share palette and object identity, but may use different lighting and composition.

## 6. Audio grammar

- City bed: low electrical hum + distant rail vibration.
- Memory shard: three-note motif, warm and close.
- Warden: dry ticking pulse, narrow stereo image.
- Gate open: low-to-high harmonic release.
- Silence is a deliberate story beat when Nara hears the final voice.

## 7. Continuity and canon change

Any change to character silhouette, world rule, shard behavior, palette semantics or core sound motif must update this bible and the asset manifest. Scenario-specific staging may vary without changing canon.
