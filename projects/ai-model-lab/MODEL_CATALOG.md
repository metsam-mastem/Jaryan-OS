# AI Model Laboratory — Initial Model Catalog

**Revision:** 0.1.0  
**As of:** 2026-12-27  
**Status:** RESEARCHED; model execution NOT RUN

## Hosted frontier models

| Provider | Model ID / family | Deployment | Primary evaluation lane | Downloadable weights |
|---|---|---|---|---|
| OpenAI | GPT-6.3 Astra | API | reasoning, coding, research | No |
| OpenAI | GPT-6 Sol / Luna | API | general reasoning, latency/cost | No |
| Anthropic | claude-fable-5-2 | API | long-horizon reasoning and agents | No |
| Anthropic | claude-opus-5-5 | API | coding and knowledge work | No |
| Anthropic | claude-sonnet-5-5 | API | speed/intelligence balance | No |
| Anthropic | claude-haiku-5-5 | API | extraction, routing, high-volume | No |
| Google | Gemini 3.8 Flash | API | software engineering, agent workflows | No |
| Google | Gemini 3.1 Pro | API preview | advanced reasoning and coding | No |
| Google | Gemini 3.8 Live | API | realtime voice | No |

Model IDs and release state must be refreshed from the official catalogs before each experiment. Preview models must not be used as production defaults without a stability gate.

## Open-weight models

| Provider | Model ID | Parameters | Official checkpoint size | License | Primary hardware lane |
|---|---|---:|---:|---|---|
| OpenAI | gpt-oss-20b | 20.9B total / 3.6B active | 12.8 GiB | Apache 2.0 + usage policy | desktop / workstation |
| OpenAI | gpt-oss-120b | 116.8B total / 5.1B active | 60.8 GiB | Apache 2.0 + usage policy | 80 GB GPU-class server |
| Google | Gemma 4 E2B | 2B effective | revision/format dependent | Apache 2.0 | mobile / edge |
| Google | Gemma 4 E4B | 4B effective | revision/format dependent | Apache 2.0 | mobile / laptop |
| Google | Gemma 4 12B | 12B | revision/format dependent | Apache 2.0 | laptop / desktop |
| Google | Gemma 4 26B A4B | 26B total / 4B active | revision/format dependent | Apache 2.0 | desktop / server |
| Google | Gemma 4 31B | 31B | revision/format dependent | Apache 2.0 | workstation / server |

### Size interpretation

- GPT-OSS sizes above are official checkpoint sizes, not universal GGUF sizes.
- Quantized GGUF files have different sizes depending on quantization and conversion.
- Gemma artifact sizes vary by precision, quantization, framework and revision; do not record a guessed file size.
- Runtime memory must include weights, KV cache, context, graph buffers, runtime overhead and concurrent sessions.

## Additional candidate families

Qwen, DeepSeek, Mistral, Llama and Phi are candidate families for later intake. Do not register a family as a single model. Each exact repository, revision, license and artifact must be reviewed independently.

## Source register

- OpenAI model release notes: https://help.openai.com/en/articles/9624314-model-release-notes
- OpenAI open models: https://openai.com/open-models/
- GPT-OSS repository: https://github.com/openai/gpt-oss
- GPT-OSS model card: https://deploymentsafety.openai.com/gpt-oss/architecture
- Gemma 4 launch: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Gemma model family: https://gemma.ai/models/
- Gemini API model catalog: https://ai.google.dev/gemini-api/docs/models
- Claude model catalog: https://platform.claude.com/docs/en/models/overview
- Claude model ID versioning: https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions

## Intake rule

No candidate advances to VERIFIED until the exact artifact/API ID, source revision, license, runtime compatibility, resource requirements and reproducible test evidence are recorded.
