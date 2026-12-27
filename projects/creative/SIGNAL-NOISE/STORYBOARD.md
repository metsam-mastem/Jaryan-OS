# SIGNAL / NOISE — Storyboard & Motion Direction

**ID:** JRY-CRE-002-STORY · **Version:** 0.1.0

## Visual grammar

- Canvas: 16:9.
- Preview: 320×180, 12 fps, 6 seconds.
- Palette: deep indigo, ink black, cyan signal, pale cyan core.
- Composition: layered skyline, low horizon, single traveling signal.
- Motion: smooth left-to-right travel with a restrained vertical oscillation.
- Sound: intentionally silent in v0.1; a later version may add an original three-note signal motif.

## Beat sheet

| Time | Beat | Visual event | Dramatic function |
|---|---|---|---|
| 0.0–1.2 s | Establish | dark gradient and city silhouette | establish place and silence |
| 1.2–2.4 s | Detection | signal core and ring become the focal point | introduce the anomaly |
| 2.4–4.5 s | Transmission | signal travels across the skyline; glow pulses | create movement and expectation |
| 4.5–6.0 s | Arrival | signal reaches the far side and holds as final punctuation | provide a clear visual ending |

The current source implements continuous motion across the entire duration, rather than discrete scene cuts. The beat sheet is an editorial interpretation of that continuous movement.

## Camera and layout

The current generator uses a locked orthographic, full-frame composition. There is no camera object or parallax in v0.1. Future versions may add multi-plane parallax, camera easing, a title card and a controlled end hold.

## Motion parameters

- Signal horizontal position: normalized time mapped from 18% to 82% of canvas width.
- Signal vertical position: small sinusoidal oscillation around 43% of canvas height.
- Pulse: two cycles over the normalized clip duration.
- Ring radius: approximately twice the core radius.
- Glow radius: approximately 5.5 times the core radius.

Parameters are procedural approximations, not measured physical values.
