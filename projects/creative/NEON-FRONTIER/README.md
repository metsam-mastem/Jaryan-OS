# NEON FRONTIER — Project 001

**Project ID:** JRY-CRE-001  
**Version:** 0.1.0  
**Status:** VERTICAL SLICE PROTOTYPE — source committed; browser execution not verified in this session  
**Product lanes:** short film · 2D game · animated short · motion graphics · sound-led experience  
**Creative thesis:** In a city where memories are traded as electricity, one courier discovers that the blackout is a message from the people erased from the city's official history.

## 1. Why this project exists

NEON FRONTIER is both a standalone fictional IP and a practical proving ground for Jaryan OS. The same world bible, character, locations, props, symbols, sound motifs and story beats must feed several media formats without rebuilding the creative foundation.

The project is intentionally scoped as a compact vertical slice. It proves shared world design, reusable objects, a playable interaction loop, a short-film structure, an animation plan and a repeatable production recipe. It is not yet a complete commercial game or finished film.

## 2. Logline

During a citywide blackout, a young signal courier follows three forbidden memory fragments through the abandoned transit district and discovers that the city's power grid is hiding the voices of its missing citizens.

## 3. Product outputs

| Output | First milestone | Status |
|---|---|---|
| Playable 2D browser prototype | one level, one objective, one hazard, one ending | Source created; execution pending |
| 60–90 second short film | script, shot list, animatic and sound plan | Defined |
| 30–45 second animated short | key poses, timing, camera and effects plan | Defined |
| Motion identity package | title, symbol, UI transitions, end card | Defined |
| Reusable world/asset pack | objects, locations, palette, sound motifs | Defined |

## 4. Creative direction

- Visual language: graphic 2D/2.5D, cinematic silhouettes, industrial geometry, neon cyan + signal amber + deep ink.
- Mood: mysterious, tense, humane; not grimdark.
- Camera: controlled side view for gameplay; composed wide/close shots for film.
- Motion: deliberate anticipation, readable silhouettes, restrained glow, strong impact poses.
- Sound: electrical hum, distant rail resonance, three-note memory motif, warm human voices.
- Accessibility: high contrast, no information conveyed by color alone, keyboard and touch controls, reduced-motion option planned.

## 5. Shared canon

- **NARA:** courier and playable protagonist; resourceful, observant, reluctant hero.
- **PULSE:** a small floating relay drone; companion, guide and unreliable witness.
- **THE GRID:** city power-and-memory infrastructure.
- **THE QUIET:** district where archived voices were suppressed.
- **Memory Shards:** three fragments needed to open the relay gate.
- **The Warden:** a non-lethal patrol system that detects movement and blocks routes.

## 6. First playable loop

Explore → avoid patrol → collect three memory shards → reach relay gate → reveal a voice message → finish.

The prototype uses placeholder geometric art and synthesized browser tones. Replace placeholders with approved assets after the loop is validated.

## 7. Definition of done for the vertical slice

- A player can start, move, collect all three shards, avoid/recover from a patrol collision and complete the level.
- The objective and controls are understandable without external explanation.
- Keyboard and touch controls are available.
- Restart works.
- No network dependency or external asset is required.
- Film and animation documents reuse the same canon and asset IDs.
- Known limitations and test evidence are recorded honestly.

## 8. Directory map

- `game/index.html` — self-contained browser prototype.
- `WORLD_BIBLE.md` — canon, characters, places, objects and visual/audio rules.
- `FILM_AND_ANIMATION_BIBLE.md` — short film, scene/shot plan and animation recipe.
- `PRODUCTION_RECIPE.md` — roles, agent handoffs, skills, prompts, tools and gates.
- `ASSET_MANIFEST.yml` — stable object IDs and reuse links.

## 9. Next increments

1. Run and test the browser prototype on desktop and Android.
2. Replace geometric placeholders with a small consistent asset pack.
3. Build a timed animatic from the shot list.
4. Add sound and captions.
5. Produce one finished 60–90 second film.
6. Reuse the same world objects for a second game level and an animated character beat.


## 10. Run the game prototype

The prototype has no external dependencies.

1. Open `game/index.html` directly in a modern browser, or serve the project folder with any static file server.
2. On desktop, use WASD or the arrow keys.
3. On touch devices, use the on-screen directional pad.
4. Collect all three amber shards, avoid the moving Warden and enter the cyan relay gate.
5. Use Restart to replay and Sound to mute/unmute generated tones.

No account, network service, API key or external asset is required by this prototype. Browser execution and device compatibility still need to be tested and recorded.

## 11. Verification record

- Source files committed to the feature branch: **verified via GitHub file retrieval**.
- Browser runtime behavior: **NOT RUN**.
- Android touch behavior: **NOT RUN**.
- Keyboard, restart, collision and completion acceptance tests: **NOT RUN**.
- Film render and animation render: **NOT RUN**.

Use [TEST_PLAN.md](TEST_PLAN.md) to record actual outcomes. Do not change these states until evidence exists.
