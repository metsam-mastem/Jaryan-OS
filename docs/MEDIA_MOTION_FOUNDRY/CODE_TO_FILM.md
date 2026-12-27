# Code-to-Film: Minimal Procedural Pipeline

**ID:** JRY-CODE-TO-FILM-0001 · **Version:** 0.1.0  
**Status:** IMPLEMENTED SOURCE / EXECUTION NOT YET VERIFIED IN THIS REPOSITORY SESSION

## Purpose

Prove that a small film-like motion sequence can be authored with code and a simple workflow. This starter creates a deterministic 2D abstract sequence as raw PPM frames using only Python's standard library. FFmpeg is optional and must already be installed to encode MP4.

This is a technical proof of pipeline shape, not a finished film or a replacement for a full compositor.

## Run

From the repository root:

```bash
python tools/creative/signal_noise.py --out build/signal-noise
```

The default preview is deliberately lightweight (320×180, 12 fps, 6 seconds). Increase the dimensions and frame rate only after checking available storage and render time.\n\nGenerate a small test:

```bash
python tools/creative/signal_noise.py --out build/test --width 160 --height 90 --fps 2 --seconds 1
```

Run the unit tests from the repository root:\n\n```bash\npython -m unittest tests.test_signal_noise -v\n```\n\nIf FFmpeg is already installed:

```bash
python tools/creative/signal_noise.py --out build/signal-noise --encode
```

No Python package, account, API key, network connection or model weight is required for frame generation. MP4 encoding depends on an installed FFmpeg build with the H.264 encoder.

## Pipeline

```text
brief / parameters
  → deterministic Python scene function
  → numbered PPM frame sequence
  → render_manifest.json
  → optional FFmpeg encode
  → visual + technical QA
  → archive source + parameters + frames + master
```

## Current creative behavior

The sample contains an animated luminous signal moving across an abstract night skyline. Its position, pulse and glow are deterministic functions of normalized time. The frame generator is intentionally small and replaceable.

## Extension points

1. Replace the sample scene with declarative layers and reusable object IDs.
2. Add text/vector layers, camera transforms and easing curves.
3. Add a scene/shot timeline with transitions.
4. Add licensed/original sound and synchronization markers.
5. Add a renderer adapter for SVG, Blender, Godot, Motion Canvas or Remotion.
6. Add automated QA for dimensions, frame count, duration, decode, black frames and audio peaks.
7. Package editable source, configuration, manifest, rights, checksums and test evidence.

## Limitations

- PPM is an uncompressed intermediate and can consume substantial disk space.
- The sample has no dialogue, soundtrack, typography, transitions or editing UI.
- FFmpeg availability and codec support vary by build.
- The source and unit-test definitions are committed. The unit tests have not yet been executed against the repository checkout; CLI runtime, output quality, FFmpeg encoding and Android performance remain NOT RUN until tested in a declared environment.
