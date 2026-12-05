---
title: "Ternary Bonsai 2.5: ternary-bonsai-model-line — Ternary Bonsai Model Line"
category: "projects"
date: 2026-11-26
tags: ["project", "ternary-bonsai-2-5", "ternary-bonsai-model-line"]
aliases: ["Ternary Bonsai 2.5: ternary-bonsai-model-line"]
---

# Ternary Bonsai 2.5: ternary-bonsai-model-line — Ternary Bonsai Model Line

Ternary Bonsai 2.5 is an open-weight 27B language and vision model that runs locally on consumer GPUs with 12 GB VRAM.

**Development line:** project:ternary-bonsai-2-5 · thread ternary-bonsai-model-line  
**Last event:** 2026-11-26 · 2 dated since 2026-11-26 · **Researched:** 2026-11-27 · confidence: medium

## What it is

Ternary Bonsai 2.5 is an open-weight 27B language and vision model. It is built for local agent work on a consumer graphics card, not a multi-GPU server. It is a local alternative to full-precision 27B models for people with tight hardware limits.

Abilities:

- Function calling: works over multiple turns.
- Tool use: calls tools inside agent workflows.
- Code generation: holds up over long-horizon tasks.
- Vision-language understanding: reads images together with text.
- Long context: processes up to 262K tokens.

The 27B weights are compressed to about 5.93 GB. The method is ternary quantization with values {-1, 0, +1} and blockwise Hadamard rotations. Stable inference needs at least 12 GB VRAM.

## Development line

- **2026-11-26 — PrismML releases Ternary Bonsai 2.5, a 27B model with ternary quantization.** PrismML's Ternary Bonsai 2.5 is a 27B model with ternary quantization. Its weights are reported at about 5.93 GB, so it can run on consumer GPUs with 12 GB VRAM. The source reports benchmark claims of near parity with Qwen3.8 27B FP16 on tool use, and discusses local agents and RAG.
- **2026-11-26 — PrismML releases Ternary Bonsai 2.5, a 27B model claimed to run on 12 GB VRAM.** A Habr article covers PrismML's Ternary Bonsai 2.5, a 27B model with ternary quantization at about 5.93 GB of weights. It reports benchmark parity with Qwen3.8 27B FP16 in tool use. It frames the model as a way to run local AI agents and RAG on 12 GB GPUs.
- **2026-11-26 — other reporting on this date.**
  - Technical analysis of the format: ternary weights {-1, 0, +1} with per-128 FP16 scaling factors (~1.71-1.76 bits per weight), plus orthogonal blockwise Hadamard rotation. The base is Qwen3.8-27B with 262K context and hybrid attention. (2026-11-26) — <https://habr.com/ru/articles/1112562/>
  - Deployment specifications: the 5.93 GB footprint runs locally through custom llama.cpp forks and Apple MLX. It keeps over 94% of FP16 benchmark scores in tool use and coding evaluations, within a 12 GB VRAM envelope. (2026-11-26) — <https://habr.com/ru/articles/1112562/>

## What changed

The architecture moved from standard low-bit integer quantization to ternary weights. This applies to all linear projections, embedding layers and output heads. A later refinement moved the base to a hybrid-attention model with long-context tool calls. It also added ternary execution kernels for local runtimes.

## How to use this

1. Download the Ternary Bonsai 2.5 27B quantized GGUF weights (~5.93 GB), or the MLX distribution, for your runtime.
  — <https://habr.com/ru/articles/1112562/>
2. Run inference with a llama.cpp fork that supports ternary hybrid attention kernels, or with MLX on Apple Silicon.
  — <https://habr.com/ru/articles/1112562/>
3. Reserve at least 8-12 GB of GPU VRAM or unified memory for the weights and runtime context, so agent tool use and RAG pipelines have room.
  — <https://habr.com/ru/articles/1112562/>

## Best practices

- Use ternary-specific inference kernels with Hadamard transformation support, so activations are not dequantized at extra cost.
  — <https://habr.com/ru/articles/1112562/>
- For long-context agent work up to 262K tokens, use hardware with at least 12 GB VRAM, so the KV cache fits.
  — <https://habr.com/ru/articles/1112562/>

## What practitioners say

- The 5.93 GB ternary weights let a 27B reasoning model with near-FP16 quality run locally on a consumer 12 GB GPU. Custom runtime forks are needed for the best kernel speed. (2026-11-26)
  — <https://habr.com/ru/articles/1112562/>

## Superseded by this

- Standard FP16 or INT4 27B deployments need 16 GB to 54 GB VRAM. For local agent use on a 12 GB consumer GPU, 1.58-bit ternary quantization replaces them.
  — <https://habr.com/ru/articles/1112562/>

## Still unknown

- The first-party pages on prismml.com, github.com and huggingface.co came back only as redirect tokens with no canonical URLs. We could not check those endpoints directly.
- The Qwen3.8 27B FP16 comparisons rest on community reporting and publisher release notes. No independent evaluation suite has replicated them.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/articles/1112562/ | PrismML releases Ternary Bonsai 2.5: 27B model with ternary quantization on 12 GB VRAM | 2026-11-27 |

## Agent brief {#agent-brief}

- **Subject:** project:ternary-bonsai-2-5, thread ternary-bonsai-model-line, 2 dated events 2026-11-26 → 2026-11-26.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.

<!-- live-update:2ed6f73527ca7433a0a3926223ed55b1b3f63582daa5c09e8e128525c8f40eae -->
## 2026-12-04 — Ternary Bonsai 2.5 is a 5.93 GB ternary Qwen3.8-27B release

The model came out on November 24 as a local 27B agent model with 262K native context. The 5.93 GB covers the PTQ1\_0 weights only, not full serving memory.

## 2026-12-04 — Ternary Bonsai 2.5 MTP improves RTX 5090 decode in vendor measurements

The official RTX 5090 table shows optional MTP drafting lifting decode from 174 to 305 tokens per second. It also cuts 2K prompt prefill from 3,854 to 2,998 tokens per second.

### Usage and practices

- Pick the build by platform: PTQ1\_0 on NVIDIA with PrismML’s llama.cpp fork, PQ2\_0 for the documented Apple Metal route, Q2\_0 for stock llama.cpp. [Source](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF?local-app=vllm)
- Clone the maintained Bonsai demo repository, run its platform setup script, then start the supplied llama-server launcher. [Source](https://github.com/PrismML-Eng/Bonsai-demo)
- Sample in thinking mode with temperature 1.0, top-p 0.95, top-k 20 and explicit min-p 0. Use medium reasoning effort when you want shorter responses and lower latency. [Source](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF?local-app=vllm)
- Budget memory for the KV cache and runtime buffers, not only the roughly 6 GB of base weights. Choose a context length that fits the machine. [Source](https://github.com/PrismML-Eng/Bonsai-demo)
- Use the MTP variant when decode throughput matters. Measure prompt-heavy workloads separately, because MTP can lower prefill throughput. [Source](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF?local-app=vllm)
- Run Q2\_0 on a current stock llama.cpp build. PTQ1\_0 and PQ2\_0 need PrismML’s supported fork, so do not assume an older loader implements the required transforms. [Source](https://github.com/PrismML-Eng/Bonsai-demo)

### What practitioners say

- One practitioner’s RTX 5090 agent benchmark put the ternary build close to an NVFP4 Qwen3.8-27B setup at roughly one quarter of the file size. The author warned that the different engine, GPU and reasoning settings rule out a clean quantization comparison. (2026-11-30) [Source](https://www.reddit.com/r/LocalLLM/comments/1y8iqvo/bonsai_25_27b_lands_level_with_nvfp4_qwen3827b_on/)
- One GTX 1080 user reported 30–38 tokens/s at a 20K context, with quantized KV caches and limited MTP drafting. Windows memory spillover caused a major speed drop in that setup. (2026-12-02) [Source](https://www.reddit.com/r/LowEndLocalAI/comments/1ya2qeq/running_ternarybonsai2527b_at_3038_ts_in_hermes/)

### Additional evidence

- 2026-12-04: Ternary Bonsai 2.5 27B, released on 2026-11-24, is an Apache-2.0 Qwen3.8-27B derivative. Its PTQ1\_0 weights run at 1.76 bits per weight, are rated at 5.93 GB, and come with a 262,144-token context. [Source](https://mini.joho-todai.com/en/ternary-bonsai-2-5-27b-lightweight-improvements/)
- 2026-12-04: The speed figures apply only to the optional MTP draft head. PrismML’s RTX 5090 table gives 174 tokens/s without it and 305 tokens/s with it. With it on, 2K-token prefill falls from 3,854 to 2,998 tokens/s. [Source](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF?local-app=vllm)

### Subsequent developments

- 2026-11-24: Ternary Bonsai 2.5 27B was released as a ternary Qwen3.8-27B derivative aimed at multi-step agent work. Its PTQ1\_0 weights keep the 5.93 GB rating of Bonsai 2. [Source](https://mini.joho-todai.com/en/ternary-bonsai-2-5-27b-lightweight-improvements/)

### Limits and open questions

- The Habr article could not be opened, so its date and wording are unchecked.
- The 256K-context FP16 KV-cache estimate depends on configuration. It was not reproduced from a primary runtime calculation.
- The upstream status of PTQ1\_0 can change. Check the current llama.cpp compatibility note before deployment.


<!-- Retained base: 0f068b4d080627539730d17d7971f11418229a01; article blob: dc54a3b750dadf71c2f82ced44100f94b99dd938 -->
