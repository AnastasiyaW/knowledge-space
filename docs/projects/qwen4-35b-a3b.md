---
title: "Qwen4 35B A3B"
category: "projects"
date: 2026-12-11
tags: ["project", "qwen4-35b-a3b", "qwen4-35b-a3b-release"]
aliases: ["Qwen4 35B A3B"]
---

# Qwen4 35B A3B

Qwen4-35B-A3B is an open-weight multimodal Mixture-of-Experts model from Alibaba's Qwen team, for local and server use.

**Development line:** project:qwen4-35b-a3b · thread qwen4-35b-a3b-release  
**Last event:** 2026-12-11 · 4 dated since 2026-12-04 · **Researched:** 2026-12-18 · confidence: medium

## What it is

Qwen4-35B-A3B is an open-weight multimodal Mixture-of-Experts model. It has about 35 billion total parameters and 3 to 3.8 billion active per token. It suits local and server users who want less active compute than a dense 60B-class model, or more batched throughput than Qwen3.6.

It can do the following:

- Understand text, image, and video.
- Handle coding, reasoning, and multi-turn agent tasks.
- Take a native 1,048,576-token context, backed by hybrid Gated DeltaNet and Qwen Sparse Attention layers.
- Speed up decoding with a built-in 2B Multi-Token Prediction module for speculative decoding.
- Use a separate ~20B N-gram embedding table that fits well in system RAM.

The limits matter. The full KV cache is kept in only about 10 of 40 layers. Local llama.cpp GGUF Q5\_K\_M generation measured 16 to 27 percent slower than Qwen3.6 Q5 at concurrency 1 \(170.7 vs 232.8 tokens/s\). The separate N-gram lookup module also needs system RAM or mmap alongside GPU VRAM.

For concurrent serving, use vLLM with official FP8 weights. That setup measured 1647 tokens/s across 16 parallel requests. For consumer and low-memory devices, use GGUF or LookAtMyQuant compressed builds with offloading. Validate task quality on your own work either way.

## Development line

- **2026-12-04 — Qwen4 35B A3B update.** Qwen4-35B-A3B was released publicly before the later local GGUF and vLLM throughput tests. (found in research)
- **2026-12-11 — Qwen4-35B-A3B measured slower than Qwen3.6 in llama.cpp but faster in vLLM.** A benchmark post reports local tests of Qwen4-35B-A3B after its December 4 release. At batch size 1 in llama.cpp, the Q5\_K\_M quant generated 170.7 tokens/s. Qwen3.6 Q5 reached 232.8, so Qwen4 was slower. In vLLM with official FP8 weights at 16 concurrent requests, it reached 1647 tokens/s. That is about twice the best GGUF result. The author measured speed only, not agent answer quality.
- **2026-12-11 — Qwen4 benchmarks slower than Qwen3.6 in llama.cpp, faster in vLLM.** A local benchmark found Qwen4 GGUF Q5\_K\_M generating 16–27% slower than Qwen3.6 Q5 in llama.cpp \(170.7 vs 232.8 tokens/s at concurrency 1\). Qwen4 FP8 in vLLM reached 1647 tokens/s at 16 parallel requests, nearly double the best GGUF result. The author measured speed only, not agent quality.
- **2026-12-11 — Qwen4-35B-A3B mobile variant runs on 3.5 GB RAM.** A community post reports a mobile-oriented version of Qwen4-35B-A3B. It peaks at about 3.5 GB RAM by offloading data to disk, keeping frequently used experts in memory, and using mixed-precision compression with extra distillation. The post reports an 85% result, 2 percentage points below the full model, with roughly 20 times lower memory use.

## What changed

Alibaba's Qwen team released Qwen4-35B-A3B with day-zero integration across vLLM, SGLang, and upstream llama.cpp. The release brought a hybrid linear and sparse attention layout, a separate N-gram embedding lookup table, and an integrated Multi-Token Prediction module.

Later work added FP8 serving configurations, GGUF conversions for llama.cpp, and community benchmark matrices across consumer and server GPUs. It also added compressed disk-offloaded builds aimed at mobile-class memory budgets.

## How to use this

1. Serve official FP8 weights with vLLM when you run multi-request workloads and batched throughput matters most \(measured at 1647 tokens/s across 16 concurrent requests\).
  — <https://habr.com/ru/articles/1118924/>
2. Run GGUF Q5\_K\_M checkpoints in llama.cpp for single-user local inference when you need GGUF tooling. Expect lower single-stream speed than Qwen3.6 Q5.
  — <https://habr.com/ru/articles/1118924/>
3. Use the LookAtMyQuant compressed package with disk offloading and in-memory caching for frequent experts. This runs Qwen4-35B-A3B in roughly 3.5 GB peak RAM on constrained hardware.
  — <https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB>

## Best practices

- Use vLLM with official FP8 weights, not llama.cpp GGUF, for concurrent requests. At 16 batched requests, FP8 reached nearly double the best GGUF result.
  — <https://habr.com/ru/articles/1118924/>
- Test answer and agent task quality apart from speed before you pick a quantization or engine. Throughput-only numbers do not show output quality.
  — <https://habr.com/ru/articles/1118924/>
- Compare engine matrices \(vLLM, llama.cpp, Strata\), GPU and Apple Silicon hardware tiers, and quantization families before you lock a deployment profile.
  — <https://github.com/lifeidle/qwen4-35b-a3b-benchmarks>

## What practitioners say

- One practitioner benchmarked Qwen4-35B-A3B locally. GGUF Q5\_K\_M in llama.cpp ran 16 to 27 percent slower than Qwen3.6 Q5 at batch size 1 \(170.7 vs 232.8 tokens/s\). Official FP8 weights in vLLM reached 1647 tokens/s at 16 concurrent requests. Answer quality was not evaluated. (2026-12-11)
  — <https://habr.com/ru/articles/1118924/>
- The LookAtMyQuant build author reports running Qwen4-35B-A3B at roughly 3.5 GB peak RAM. The method uses disk offloading, hot-expert RAM caching, mixed-precision compression, and extra distillation. The author claims an 85 percent score, 2 percentage points below the full model, at about 20x lower memory usage. (2026-12-11)
  — <https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- First-party release, model card, and documentation page URLs on alibabacloud.com, huggingface.co, vllm.ai, openrouter.ai, nvidia.com, lookatmyquant.com, and reddit.com could not be cited. The search tool returned only grounding redirects and site domains, not exact page paths.
- Agent and reasoning answer quality was not measured in the llama.cpp versus vLLM FP8 comparison \(https://habr.com/ru/articles/1118924/\).
- The 85 percent score \(2 percentage points below the full model\) and the benchmark suite behind the 3.5 GB peak-RAM build \(https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB\) could not be verified without direct page retrieval.
- Records live-a68622ad678e and live-12c42c25b435 cover the same benchmark source \(https://habr.com/ru/articles/1118924/\). Record live-d92775c4942d covers a separate community compression release for the same model.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/articles/1118924/ | Qwen4-35B-A3B measured slower than Qwen3.6 in llama.cpp but faster in vLLM | 2026-12-18 |
| https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB | shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB | 2026-12-18 |
| https://github.com/lifeidle/qwen4-35b-a3b-benchmarks | lifeidle/qwen4-35b-a3b-benchmarks | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:qwen4-35b-a3b, thread qwen4-35b-a3b-release, 4 dated events 2026-12-04 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
