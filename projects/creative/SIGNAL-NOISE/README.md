# SIGNAL / NOISE — Project 002

**Project ID:** JRY-CRE-002  
**Version:** 0.1.0  
**Status:** CODE SOURCE + PROJECT DOCUMENTS CREATED; RENDER NOT VERIFIED  
**Product form:** procedural motion microfilm / generative visual study  
**Runtime target:** 6 seconds · 12 fps · 320×180 preview (configurable)  
**Execution:** Python standard library; optional preinstalled FFmpeg for MP4

## 1. Creative premise

In a silent city, one signal travels across the skyline. It is first mistaken for noise; as it moves, the city briefly reveals that it is still alive.

This is a deliberately small, code-first production. It tests whether Jaryan can convert a brief into a reusable object model, deterministic animation parameters, frame sequence, manifest and optional encoded film without a heavyweight editor or remote service.

## 2. Defined beginning and ending

- **Beginning (0–20%):** a dark indigo field and distant skyline establish silence; a small cyan signal enters.
- **Development (20–75%):** the signal crosses the frame; a soft glow and pulse reveal the city silhouette and sparse windows.
- **Ending (75–100%):** the signal reaches the far side of the composition; its bright core and ring remain the final visual punctuation.

The current generator implements the moving signal, pulse, glow, skyline and ring. It does not yet implement title typography, sound, an explicit fade-out or editorial transitions.

## 3. Shared object IDs

| Object ID | Role | Current implementation |
|---|---|---|
| JRY-OBJ-SIGNAL-CORE | luminous signal core | procedural circle |
| JRY-OBJ-SIGNAL-RING | signal boundary | procedural ring |
| JRY-OBJ-CITY-SILHOUETTE | distant city | generated pixel field |
| JRY-OBJ-NIGHT-ATMOSPHERE | gradient atmosphere | procedural background |
| JRY-OBJ-WINDOW-LIGHTS | city activity | sparse procedural marks |

These are project-level logical IDs. Their formal object records can be added to the shared object catalog without duplicating media bytes.

## 4. Run

From the repository root:

```bash
python tools/creative/signal_noise.py --out build/signal-noise
python -m unittest tests.test_signal_noise -v
```

Optional MP4 encoding with an already installed FFmpeg:

```bash
python tools/creative/signal_noise.py --out build/signal-noise --encode
```

To make a larger render, explicitly set `--width`, `--height`, `--fps` and `--seconds`. Check disk space first: PPM frames are uncompressed.

## 5. Production assets

- Generator: `tools/creative/signal_noise.py`
- Recipe: [RECIPE.yml](RECIPE.yml)
- Storyboard: [STORYBOARD.md](STORYBOARD.md)
- QA: [QA.md](QA.md)
- Shared factory contract: [Production Recipe Standard](../../../docs/MEDIA_MOTION_FOUNDRY/PRODUCTION_RECIPE_STANDARD.md)
- Shared object contract: [Object Atlas](../../../docs/MEDIA_MOTION_FOUNDRY/OBJECT_ATLAS.md)

## 6. Definition of done

- Deterministic frame sequence generated from declared parameters.
- Frame count, dimensions and duration agree with the manifest.
- Motion reads clearly at target size.
- Optional MP4 fully decodes and matches declared frame rate/duration.
- Source, parameters, manifest, output and test evidence are archived together.
- Any soundtrack, font or third-party visual asset has documented rights.

## 7. Current truth

The source and unit-test definitions are in the repository. Core frame-generation logic passed code-level checks. The repository CLI has not yet been run end-to-end, the unit-test file has not been executed against a checkout, and no MP4 or finished film is claimed to exist.
