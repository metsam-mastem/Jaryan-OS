# SIGNAL / NOISE — QA & Evidence Plan

**ID:** JRY-CRE-002-QA · **Version:** 0.1.0  
**Status:** TESTS DEFINED; EXECUTION PENDING

| Test | Expected result | Status |
|---|---|---|
| PPM header | Valid P6 header with declared dimensions and max value 255 | NOT RUN |
| Pixel payload | Exactly width × height × 3 bytes | Core logic checked locally; repository test pending |
| Determinism | Same inputs produce identical frame bytes | Core logic checked locally; repository test pending |
| Temporal change | Different time indices produce different frames | Core logic checked locally; repository test pending |
| CLI generation | Expected number of numbered frames and manifest created | NOT RUN |
| Manifest consistency | Frame count, duration, FPS and dimensions agree | NOT RUN |
| MP4 encode | Optional FFmpeg output fully decodes | NOT RUN |
| Visual review | Signal is legible and ending reads clearly | NOT RUN |
| Storage profile | Actual output size and runtime recorded | NOT RUN |

## Evidence record

For each run, capture commit SHA, exact command, Python version, OS, parameters, output path, file sizes, elapsed time, manifest, test output and reviewer. Do not mark the project rendered or verified until the evidence exists.

## Known limitations

No soundtrack, typography, explicit fade, camera movement, parallax, compositing or editorial transitions exist in v0.1. PPM intermediates are large. The 320×180 preset is a preview profile, not a delivery master.
