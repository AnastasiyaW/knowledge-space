---
title: "Attention Routing Kernels (Ark)"
category: "projects"
date: 2026-12-09
tags: ["attention-routing-kernels-ark", "attention-routing-kernels-ark-token-routing-research", "project"]
aliases: ["Attention Routing Kernels (Ark)"]
---

# Attention Routing Kernels \(Ark\)

Attention Routing Kernels \(Ark\) is a research language-model architecture for model developers, aimed at long-context decoding and retrieval.

**Development line:** project:attention-routing-kernels-ark · thread attention-routing-kernels-ark-token-routing-research  
**Last event:** 2026-12-09 · 1 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: high

## What it is

Attention Routing Kernels \(Ark\) is a research language-model architecture for model developers. It combines learned per-token routing, softmax KV-cache retention and normalized linear recurrent memory. It targets long-context decoding and retrieval. The released implementation needs an NVIDIA Hopper GPU for log-state prefill. Public results cover 400M to 2B models and do not establish production performance outside those settings. Treat it as reproducible research code, not a drop-in serving standard.

## Development line

- **2026-12-09 — Ark introduces token-level routing between softmax cache and linear recurrent state.** Ark is a block with a learned router. The router sends each token either to a softmax attention cache or to a normalized linear recurrent state. Reported results at up to 2B parameters claim competitiveness with layer-wise hybrids on reasoning and needle-in-a-haystack retrieval. They also claim 25–53% memory savings versus hybrids and decoding up to 3.8x faster than FlashAttention-4 on long context. The limits are stated: accuracy and real cache behavior were not tested beyond training length, and training speed was not reported.
  - The paper was first submitted on 2026-12-03. It evaluates Ark from 400M to 2B parameters. It reports about 90% less stored memory than a Transformer and 25–53% less than hybrid baselines. At 64K context the 2B model is measured at 1.8x faster than a GLA hybrid and 3.8x faster than FlashAttention-4. (2026-12-03) — <https://arxiv.org/abs/2612.06276>
  - The public implementation documents Ark as a causal language model with learned routing. It includes 400M and 2B training configurations, a link to a trained 2B checkpoint, cached-generation benchmarking and CUDA validation checks. The documented H100 environment is PyTorch 2.11.0, CUDA 12.6 and Triton 3.8.0. (2026-12-10) — <https://github.com/goombalab/ark>
  - Routing is committed when a token is written, before any future query. Each later query reads both the retained cache and the recurrent state through a shared normalizer. Inference does not cap cache allocation after the training compression target. (2026-12-06) — <https://goombalab.github.io/blog/2026/ark-part1/>

## What changed

Ark replaces fixed layer-wise mixes of softmax and linear attention. It allocates per token, KV group and layer, and the allocation is learned.

## How to use this

1. Use a CUDA machine with an NVIDIA Hopper GPU for log-state prefill. Install the repository in an environment that matches its documented PyTorch, CUDA and Triton requirements.
  — <https://github.com/goombalab/ark>
2. Load a trained Ark checkpoint with ArkForCausalLM and its compatible tokenizer. Then generate on CUDA with the model in evaluation mode.
  — <https://github.com/goombalab/ark>
3. For direct cached calls, allocate enough cache capacity for the prompt and the generated tokens. Prefill once, decode one token at a time, and reset the cache before reuse.
  — <https://github.com/goombalab/ark>
4. Benchmark cached decoding separately after prefill. Change only one of prompt length, generation length or batch size per run.
  — <https://github.com/goombalab/ark>

## Best practices

- Benchmark Ark at the context length and batch shape you plan to deploy. The reported speed comparison is one measurement, a 2B model at 64K, not a general serving guarantee.
  — <https://arxiv.org/abs/2612.06276>
- Set cache capacity explicitly. Reset a static cache between requests so state from an earlier generation is not reused.
  — <https://github.com/goombalab/ark>
- Evaluate quality and memory separately. Routing keeps a recurrent summary for entries that are not retained, but exact recall exists only for retained cache entries.
  — <https://goombalab.github.io/blog/2026/ark-part1/>

## Superseded by this

- A fixed softmax-versus-linear choice for every token, or a hand-tuned layer-wise hybrid split, is the only available allocation strategy.
  — <https://arxiv.org/abs/2612.06276>

## Still unknown

- No independent production deployment, throughput reproduction or practitioner postmortem was found in the qualified sources.
- Public evidence does not establish quality, cache behavior or training throughput beyond the evaluated model sizes and context conditions.
- The repository page shows no publication date for its README, so the event uses the observed repository state.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2612.06276 | Not Every Token Deserves Softmax | 2026-12-10 |
| https://github.com/goombalab/ark | GitHub - goombalab/ark | 2026-12-10 |
| https://goombalab.github.io/blog/2026/ark-part1/ | Ark Part-1: Not Every Token Deserves Softmax \| Goomba Lab | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:attention-routing-kernels-ark, thread attention-routing-kernels-ark-token-routing-research, 1 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
