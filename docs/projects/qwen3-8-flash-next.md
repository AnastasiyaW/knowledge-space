---
title: Qwen3.8-Flash-Next — Qwen
category: projects
date: 2026-08-26
tags: [project, qwen, qwen3-8-flash-next]
aliases: ["Qwen3.8-Flash-Next"]
---

# Qwen3.8-Flash-Next — Qwen

**Development line:** `project:qwen3-8-flash-next` · thread `qwen`  
**Last event:** 2026-08-26 · 1 dated since 2026-08-26 · **Researched:** 2026-09-05 · confidence: high

## What it is

Qwen3.8-Flash-Next: an open multimodal MoE model for developers who need vision+text, coding and agentic scenarios. - runs through Transformers, vLLM, SGLang, TokenSpeed and llama.cpp; - uses Gated DeltaNet, Qwen Sparse Attention, Gated Residual and n-gram embeddings. 125B parameters in the main model, 51B parameters of n-gram embedding tables and 6B active parameters per token; the official serving example sets a context of 262,144 tokens. A practical choice for experiments with open weights; for a managed production API, the official Qwen3.8-Flash is positioned separately.

## Development line

- **2026-08-26 — Qwen3.8-Flash-Next project resources were documented.** The multimodal MoE model and an early preview of the Qwen4 architecture.

## What changed

2026-08-26 — open weights of Qwen3.8-Flash-Next were published: a multimodal MoE model and an early preview of the Qwen4 architecture. 2026-08-31 — a technical report was released with architecture ablations, an efficiency assessment and training stability results.

## How to use this

As of 2026-08-26, practitioners should verify Qwen3.8-Flash-Next through its linked source repository, model-hosting resources, and demo before selecting a checkpoint or deployment route.

1. For a prototype with image and text, load `Qwen/Qwen3.8-Flash-Next` through the Transformers `image-text-to-text` pipeline or through `AutoProcessor` and `AutoModelForMultimodalLM`.
  — <https://huggingface.co/Qwen/Qwen3.8-Flash-Next>
2. For a self-hosted OpenAI-compatible API, run vLLM; the official example uses tensor parallelism 4, `--max-model-len 262144`, the `qwen3` reasoning parser and the `qwen3_coder` tool-call parser.
  — <https://github.com/QwenLM/Qwen3.8-Flash-Next>
3. If you do not need to maintain infrastructure for open weights, use Qwen Cloud: the current managed Qwen3.8-Flash is compatible with the OpenAI and Anthropic APIs.
  — <https://www.qwencloud.com/>

## Best practices

- To run with tool calls, enable the `qwen3` reasoning parser and the `qwen3_coder` tool-call parser together; without them, the official serving recipe for this mode is not given.
  — <https://github.com/QwenLM/Qwen3.8-Flash-Next>
- On Apple Silicon, use mlx-vlm or a ready-made MLX quantization; for llama.cpp, choose compatible GGUF weights, not the original checkpoint.
  — <https://github.com/QwenLM/Qwen3.8-Flash-Next>
- Do not carry the 262K limit from the self-hosted example over to the managed model: Qwen Cloud separately states a 1M context for Qwen3.8-Flash.
  — <https://www.qwencloud.com/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The current model card calls Qwen3.8-Flash the production version based on Flash-Next, with 1M context and built-in tools, but does not give the date of this transition; it cannot be tied to the 2026-08-26 event or recorded as a dated supersedes.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/QwenLM/Qwen3.8-Flash-Next | QwenLM/Qwen3.8-Flash-Next | 2026-09-05 |
| https://huggingface.co/Qwen/Qwen3.8-Flash-Next | Qwen/Qwen3.8-Flash-Next model card | 2026-09-05 |
| https://arxiv.org/abs/2608.30320 | On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability | 2026-09-05 |
| https://www.qwencloud.com/ | QwenCloud — AI-Native Models, Tools & Apps Platform | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:qwen3-8-flash-next`, thread `qwen`, 1 dated events 2026-08-26 → 2026-08-26.
- **Practical note:** As of 2026-08-26, practitioners should verify Qwen3.8-Flash-Next through its linked source repository, model-hosting resources, and demo before selecting a checkpoint or deployment route.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
