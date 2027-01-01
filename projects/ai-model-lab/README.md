# EKTA AI Model Laboratory

**Project ID:** EKTA-AIML-0001  
**Version:** 0.1.0  
**Status:** DOCUMENTED / runtime NOT IMPLEMENTED / hardware validation NOT RUN  
**Deployment:** Hybrid  
**Scope:** Android, Termux, Windows, Linux, workstation, GPU server and cloud APIs

## Purpose

Provide a reproducible environment to discover, register, download, execute, compare and select AI models for EKTA and JARYAN. The laboratory is a model lifecycle and evaluation system, not a chat-only interface.

## Scope and exclusions

In scope:
- Local open-weight inference and hosted proprietary model APIs.
- Provider-neutral model registry and routing.
- Artifact provenance, license review, checksums and storage accounting.
- Text, code, reasoning, Persian, vision, audio, video, tool-use and RAG evaluations.
- Hardware-aware model selection across mobile, desktop, workstation and GPU server.
- Cost, latency, throughput, memory, reliability and privacy measurements.

Out of scope for this foundation:
- Claiming access to proprietary model weights.
- Treating API access as a downloadable model.
- Automatic training/fine-tuning before baseline evaluation.
- Sending private project data to cloud providers without an explicit policy.
- Production deployment before security, load and regression validation.

## Architecture

`Model Control Plane` coordinates:
1. **MLR — Model Registry:** stable model IDs, provider IDs, version, modality, context, license and evidence.
2. **MDS — Model Downloader:** source URL, artifact format, revision, size, SHA-256 and download state.
3. **LIR — Local Inference Runtime:** llama.cpp first; Ollama for supported desktop/server workflows; vLLM for GPU serving.
4. **CIR — Cloud Inference Runtime:** provider adapters for OpenAI, Anthropic, Google and compatible APIs.
5. **MRO — Model Router:** routes by task, privacy, capability, latency, cost and availability.
6. **BME — Benchmark Engine:** reproducible benchmark suites and datasets.
7. **MEE — Evaluation Engine:** normalized scores, confidence intervals, failure analysis and model cards.
8. **AUD — Evidence Ledger:** immutable run metadata, logs, hashes and source references.

### Runtime boundaries

- Local inference is the default for private or offline tasks when a suitable model fits the device.
- Cloud inference is opt-in per task and governed by data classification.
- Provider adapters must not assume identical tool-call, JSON-schema, streaming or multimodal semantics.
- Every run records the exact model snapshot, runtime version, quantization, prompt/template, hardware and test-set revision.
- API aliases are resolved to dated or pinned model IDs where the provider supports this.

## Hardware deployment profiles

The following are planning bands, not benchmark guarantees. Actual memory depends on architecture, quantization, context length, KV cache, runtime and concurrent sessions.

| Profile | Practical starting range | Target workloads |
|---|---|---|
| Android / edge | 8–12 GB system RAM; 2B–4B quantized models | offline assistant, classification, extraction, small RAG |
| Laptop | 16–32 GB RAM; 4B–14B quantized | coding assistance, research, document processing |
| Desktop | 32–64 GB RAM; 8–32 GB VRAM where available | larger local models, vision, parallel workloads |
| Workstation | 64–128+ GB RAM; 24–48+ GB VRAM | 30B-class models, development, evaluation |
| GPU server | 128+ GB host RAM; 80 GB-class GPU or multi-GPU | 100B-class inference, serving, batch evaluation |
| Cloud API | provider quota and budget | frontier reasoning, long context, specialized multimodal tasks |

### Known device baseline

The current Android target recorded for this project is a Redmi Note 13 Pro 5G / Snapdragon 7s Gen 2 class device with approximately 11 GiB reported RAM. Treat this as an edge target, not a 20B/120B inference host. First mobile candidates are small instruction models (2B–4B effective/parameter class), quantized, with short context and one active session.

## Initial runtime choices

| Runtime | Primary role | Notes |
|---|---|---|
| llama.cpp | cross-platform local inference | CPU, CUDA, Metal, Vulkan and selected mobile/ARM paths; GGUF |
| Ollama | desktop/server model lifecycle and local API | convenient pull/run interface; verify each model's runtime support |
| vLLM | GPU-backed serving | throughput and concurrent API workloads |
| Transformers | research, compatibility and model inspection | Python/PyTorch stack; higher setup and memory overhead |

## Installation baseline

### Desktop / Linux with Ollama

Install using the official installer from https://ollama.com/download, then:

```bash
ollama --version
ollama run gpt-oss:20b
```

The GPT-OSS 20B model is a baseline desktop/server candidate, not an Android recommendation. Verify current model tags in the Ollama library before pulling.

### Android / Termux

Do not install a desktop Ollama daemon as if it were a supported native Android package. Use an Android/ARM64-compatible llama.cpp build or a source build validated for the device.

A source-build starting point (requires available storage, compiler support and patience):

```bash
pkg update
pkg install git cmake clang make pkg-config
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --config Release -j2
```

Then run only a compatible, locally stored GGUF model:

```bash
./build/bin/llama-cli -m /path/to/model.gguf -c 2048 -n 256 -p "سلام. خودت را معرفی کن."
```

This is an installation recipe, not evidence that the build has been executed on the target phone. Mobile GPU/NPU acceleration must be separately validated; CPU fallback is the baseline.

### GPU server

Use vLLM for compatible Transformers checkpoints and supported quantizations. Pin CUDA/ROCm, driver, Python, vLLM and model revisions in the deployment manifest. Do not assume a single vLLM configuration supports every multimodal architecture.

## Model intake and license gates

Every candidate must have:
- canonical provider and model ID;
- exact revision or snapshot;
- source/model card URL and access date;
- architecture, parameter count and modality;
- weight availability and file format;
- checkpoint and quantized artifact sizes;
- license text, usage policy and redistribution constraints;
- supported runtimes and minimum memory;
- SHA-256 for every downloaded artifact;
- security and provenance review.

A provider's hosted frontier model is not a downloadable artifact unless the provider explicitly publishes weights. API access must be registered separately from local model weights.

## Security and privacy controls

- Store API keys in environment variables or an OS secret store; never commit them.
- Redact credentials, personal data and proprietary source before cloud evaluation.
- Use explicit per-provider data-egress policies.
- Keep model downloads in a dedicated artifact directory with hashes and license records.
- Treat model files, prompt templates and external tool outputs as untrusted inputs.
- Require approval for external publication, paid cloud usage beyond the configured budget, and destructive model/artifact cleanup.

## Acceptance criteria

1. Registry validates against a versioned schema.
2. Every model entry has provenance and license metadata.
3. At least one local model runs on desktop and one small model is tested on Android.
4. At least two cloud providers pass adapter contract tests.
5. Benchmark runs are repeatable from pinned manifests.
6. Reports include quality, latency, throughput, memory and cost.
7. No model is marked VERIFIED without attached execution evidence.

## Current verification

| Item | Status | Evidence |
|---|---|---|
| Repository architecture inspected | PASS | repository main at `0234cc1ec6ddeffc995e91e15952305893ec5d8b` |
| Design and scope | DOCUMENTED | this document |
| Local runtime installation | NOT RUN | no target shell session |
| Model downloads | NOT RUN | no target artifact store access |
| Android inference | NOT RUN | device execution unavailable in this session |
| Desktop/server inference | NOT RUN | host execution unavailable in this session |
| Benchmark suite | NOT RUN | no pinned environment or measured run |
| Cloud adapter validation | NOT RUN | no provider credentials supplied |

## References

- OpenAI GPT-OSS: https://github.com/openai/gpt-oss
- Google Gemma: https://ai.google.dev/gemma
- Anthropic model catalog: https://platform.claude.com/docs/en/models/overview
- Gemini API models: https://ai.google.dev/gemini-api/docs/models
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- vLLM: https://github.com/vllm-project/vllm
- Hugging Face local apps: https://huggingface.co/docs/hub/local-apps
- Evaluation harness: https://github.com/EleutherAI/lm-evaluation-harness
