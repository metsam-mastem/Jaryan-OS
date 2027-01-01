# NEON FRONTIER — Verification & Test Plan

**ID:** JRY-CRE-001-TEST · **Version:** 0.1.0  
**Status:** TEST PLAN DEFINED; execution evidence pending

## 1. Test environment record

Record browser/version, operating system, device, viewport, input method, audio permission/state, source commit and date for every run. Do not combine results from different environments.

## 2. Functional acceptance

| Test ID | Scenario | Expected result | Status |
|---|---|---|---|
| NF-T-001 | Open `game/index.html` | Canvas and instructions render; no fatal console error | NOT RUN |
| NF-T-002 | Move with WASD | Player moves in four directions and stays within bounds | NOT RUN |
| NF-T-003 | Move with arrow keys | Same movement behavior as WASD | NOT RUN |
| NF-T-004 | Touch directional pad | Pointer press moves; release stops movement | NOT RUN |
| NF-T-005 | Collect one shard | Shard disappears, count increments, feedback tone plays if enabled | NOT RUN |
| NF-T-006 | Collect all three shards | HUD reports 3/3 and gate becomes active | NOT RUN |
| NF-T-007 | Touch Warden | Player returns to entry; game remains playable | NOT RUN |
| NF-T-008 | Reach gate before all shards | Level does not complete | NOT RUN |
| NF-T-009 | Reach gate after all shards | Completion overlay and final message appear | NOT RUN |
| NF-T-010 | Restart after completion | Level returns to initial state and count resets | NOT RUN |
| NF-T-011 | Toggle sound | Tone generation is muted/unmuted and control label updates | NOT RUN |
| NF-T-012 | Resize viewport / rotate phone | Canvas scales without clipping essential controls | NOT RUN |

## 3. Accessibility and usability

- All controls have accessible names.
- Keyboard controls work without a mouse.
- Touch targets are comfortably sized on a phone.
- Objective and state are expressed as text, not color alone.
- Text remains readable at narrow widths and browser zoom.
- Reduced-motion mode is a planned improvement; not implemented in v0.1.

## 4. Performance and compatibility

Test current stable Chrome, Firefox and Safari where available; include at least one Android mobile browser. Record frame stability, input latency, audio behavior, console errors and layout issues. Do not report a compatibility matrix until each environment has been tested.

## 5. Film / animation acceptance

- Storyboard timecodes sum to the approved runtime.
- Character screen direction and object identity remain consistent.
- Every shot has an intention, framing, movement, action, sound cue and asset references.
- Captions match dialogue and meaningful audio cues.
- Final voice message is intelligible; silence beat is preserved.
- Render has no missing assets, broken links, unintended black frames or clipping.
- Native project, source assets, export settings and manifest are archived.

All film/animation checks remain NOT RUN until a real animatic or render exists.

## 6. Evidence template

For each test, record:
- test ID and result (`PASS`, `FAIL`, `BLOCKED`, `NOT RUN`);
- source commit SHA;
- device/browser/runtime versions;
- exact steps and observed result;
- screenshot, recording, log or artifact reference;
- defect ID and severity if failed;
- tester and UTC timestamp.

A source file existing in GitHub is not evidence that the game runs correctly.
