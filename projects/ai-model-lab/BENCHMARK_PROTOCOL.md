# AI Model Laboratory — Benchmark Protocol

**Protocol ID:** EKTA-AIML-BENCH-0001  
**Version:** 0.1.0  
**Status:** PROPOSED  
**Execution status:** NOT RUN

## 1. Evaluation principles

- Compare models on the same task set, prompt policy, output budget and scoring rules.
- Pin model snapshot, tokenizer, runtime, quantization, context length, decoding parameters and dataset revision.
- Separate vendor-reported results from EKTA-reproduced results.
- Run at least three repetitions for latency/throughput measurements where stochastic or load effects matter.
- Report sample size, confidence intervals where appropriate, failures, timeouts and exclusions.
- Never combine scores from different benchmark versions into one ranking without a documented normalization method.
- Prevent benchmark contamination where possible; use held-out internal tasks for final selection.

## 2. Evaluation dimensions

| Dimension | Candidate tests / metrics | Required evidence |
|---|---|---|
| General knowledge | MMLU-Pro, GPQA Diamond | accuracy, sample count |
| Mathematics | AIME-style held-out tasks, GSM8K where relevant | exact-match / rubric score |
| Coding | HumanEval+, MBPP+, SWE-bench Verified | pass rate, patch validity, runtime |
| Tool use | BFCL and EKTA tool-call suite | schema validity, correct tool, argument accuracy |
| Instruction following | structured-output and constraint suite | exact schema/constraint pass rate |
| Persian | EKTA Persian QA, technical translation, summarization and code tasks | blind rubric, factuality, terminology |
| Long context | retrieval at multiple context positions | recall, citation accuracy, lost-in-middle |
| Vision | image QA, OCR, chart/table extraction | exact match, grounding |
| Audio | transcription, speech understanding | WER/CER, task accuracy |
| Video | temporal QA and event ordering | temporal accuracy |
| RAG | retrieval recall, answer faithfulness, citation precision | Recall@k, MRR, groundedness |
| Reliability | repeated runs, malformed outputs, timeouts | success rate, variance |
| Performance | TTFT, tokens/s, p50/p95 latency, throughput | raw traces |
| Resource use | peak RAM/VRAM, CPU/GPU utilization, disk | telemetry |
| Economics | cost per successful task, cost per 1M tokens | provider bill + measured usage |
| Privacy | egress audit, local-only task test | network and policy evidence |

## 3. Required benchmark lanes

### L0 — Runtime smoke test
- Load model.
- Run one prompt.
- Verify output is complete and not truncated.
- Record startup time, memory and runtime logs.

### L1 — Capability baseline
- Run a small fixed test set for reasoning, coding, Persian and structured output.
- Establish correctness and failure categories.

### L2 — Full evaluation
- Run all applicable benchmark dimensions.
- Use held-out tasks and multiple repetitions.
- Store raw outputs and scoring traces.

### L3 — Operational evaluation
- Measure concurrent requests, context growth, memory pressure, recovery and model switching.
- Test cloud timeout, quota, network loss and provider fallback.

### L4 — Regression evaluation
- Compare a new model/runtime/revision with the prior accepted baseline.
- Require no unexplained critical regression.

## 4. Hardware matrix

For every local run, record:
- device model, CPU, GPU/NPU, RAM, VRAM and operating system;
- runtime and compiler versions;
- model revision, artifact hash, quantization and context length;
- power mode, thermal state, batch size and concurrency;
- cold-start and warm-run results.

Android runs must additionally record battery/thermal behavior, app background restrictions and whether acceleration used CPU, GPU or NPU. CPU fallback must be labeled.

## 5. Persian-specific suite

The EKTA Persian suite should cover:
1. native Persian question answering;
2. English-to-Persian and Persian-to-English technical translation;
3. RTL code/document formatting;
4. technical terminology consistency;
5. mixed Persian/English source-code tasks;
6. Persian OCR and table extraction;
7. long-document summarization with source citations;
8. instruction adherence and refusal calibration.

Use human-reviewed gold answers for high-impact tasks. Automatic similarity scores alone are insufficient.

## 6. Scoring and model selection

Do not publish one universal model score. Report separate capability scores and operational measurements.

Suggested decision weights for the first internal profile:
- correctness and task completion: 35%;
- coding/tool execution: 20%;
- Persian quality: 15%;
- latency and throughput: 10%;
- memory and hardware fit: 10%;
- cost per successful task: 10%.

These weights are provisional and must be versioned by workload. Privacy and license are hard gates, not compensating score dimensions.

## 7. Run manifest

Each benchmark run must capture:
- run_id, timestamp, operator and objective;
- model/provider ID and exact snapshot;
- local artifact SHA-256 or API model ID;
- runtime version, hardware profile and environment;
- dataset and prompt-suite revisions;
- parameters, seeds, token limits and concurrency;
- raw outputs, scorer version and summary metrics;
- errors, excluded samples and deviations;
- cost and data-egress classification;
- evidence artifact locations.

## 8. Reporting format

Every report must include:
1. executive result by workload;
2. model/runtime/hardware matrix;
3. measured quality and performance tables;
4. per-task failure analysis;
5. cost per successful task;
6. license and privacy constraints;
7. reproducibility manifest;
8. PASS / FAIL / NOT RUN / BLOCKED decisions;
9. recommendation and known limitations.

## 9. Tooling

- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- llama.cpp benchmark utilities: https://github.com/ggml-org/llama.cpp
- vLLM benchmark utilities: https://docs.vllm.ai/
- Inspect AI: https://github.com/UKGovernmentBEIS/inspect_ai
- BFCL: https://gorilla.cs.berkeley.edu/leaderboard.html
- SWE-bench: https://www.swebench.com/

## 10. Acceptance gates

A model can be:
- **CANDIDATE:** catalog entry and provenance exist.
- **INSTALLED:** artifact or provider adapter is present.
- **SMOKE_TESTED:** minimal execution passed.
- **BENCHMARKED:** required workload suite completed with evidence.
- **APPROVED:** owner-selected for a named workload.
- **PRODUCTION_ELIGIBLE:** security, reliability, cost and regression gates passed.

These states are not interchangeable. No current model is marked benchmarked or production eligible by this document.
