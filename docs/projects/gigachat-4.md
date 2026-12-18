---
title: "GigaChat"
category: "projects"
date: 2026-12-12
tags: ["gigachat", "gigachat-4", "gigachat-development", "project"]
aliases: ["GigaChat", "GigaChat 2"]
---

# GigaChat

**Development line:** project:gigachat-4 · thread gigachat-development  
**Last event:** 2026-12-12 · 1 dated since 2026-12-12 · **Researched:** 2026-12-18 · confidence: medium

## What it is

GigaChat 4 is Sber's family of open-weight hybrid Mixture-of-Experts language models for reasoning, coding and agent work.

Sber develops it and publishes it under the ai-sage organization. It is an alternative to models such as DeepSeek V4 and Qwen3.6-35B-A3B.

- Two MoE sizes: GigaChat4-708B-A41B (708B total, ~41B active parameters) and GigaChat4-37B-A4B (37B total, ~4B active parameters).
- Hybrid attention: a 3:1 ratio of Gated DeltaNet linear-attention layers and Multi-head Latent Attention with DeepSeek Sparse Attention. The native context window is 1,048,576 tokens.
- Two response modes in one checkpoint: Instant (fast) and Reasoning. Tool calling works for agent harnesses.
- Split licensing: the 708B weights use the MIT License. The 37B weights use a Noncommercial License for Individuals 1.0.

The limits are real. Enterprise use needs multi-node 80GB H100 clusters to serve the FP8 708B model. The 37B model is noncommercial only. Sber-originated software also faces sanctions-compliance checks. In practice, it is viable only for organizations with multi-node GPU capacity and cleared compliance for the MIT-licensed 708B model, or for individuals testing the 37B model noncommercially.

## Development line

- **2026-12-12 — GigaChat 4 open models released in 37B and 708B sizes.** Tests the new open GigaChat 4 models at 37B and 708B, each with a fast mode and a reasoning mode. The 37B weights have a non-commercial license for individuals. The 708B is under MIT.

## What changed

GigaChat 4 succeeds the GigaChat 3.5 generation. It brings a from-scratch hybrid Mixture-of-Experts architecture. That architecture combines Gated DeltaNet, Multi-head Latent Attention and DeepSeek Sparse Attention. It comes in a 37B compact variant and a 708B large variant. It adds a native one-million-token context window. It puts fast and reasoning modes into single checkpoints. Licensing is split: MIT for the 708B weights, and an individual noncommercial license for the 37B weights.

## How to use this

1. Select GigaChat4-708B-A41B (MIT License, 708B total / ~41B active parameters) from its Hugging Face repository. Choose it if you need commercial self-hosting permissions and can provision multi-node GPU capacity.
  — <https://huggingface.co/ai-sage/GigaChat4-708B-A41B/?erid=2W5zFGT52dQ>
2. Select GigaChat4-37B-A4B (Noncommercial License for Individuals 1.0, 37B total / ~4B active parameters) from its Hugging Face repository. Choose it for individual noncommercial testing.
  — <https://huggingface.co/ai-sage/GigaChat4-37B-A4B/?erid=2W5zFGT52dQ>

## Best practices

- Check jurisdiction and sanctions compliance first, such as OFAC restrictions on Sber-originated assets. Do this before you download or self-host GigaChat4-708B-A41B under its MIT License in a commercial setting.
  — <https://huggingface.co/ai-sage/GigaChat4-708B-A41B/?erid=2W5zFGT52dQ>
- Use GigaChat4-37B-A4B for personal noncommercial work only. Its Noncommercial License for Individuals 1.0 does not allow commercial or enterprise integration.
  — <https://huggingface.co/ai-sage/GigaChat4-37B-A4B/?erid=2W5zFGT52dQ>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Web searches returned only Google grounding redirect URLs for third-party and vendor pages: layer3labs.io, github.com, fluidifia.com, mlq.ai, unite.ai, virtualarcsoftware.com, magica.com, omidsaffari.com, reddit.com and giga.chat. The exact paths and source dates of these pages are unknown. Direct URL reading was not permitted, so they could not be checked or cited.
- Secondary summaries say Sber's ai-sage team announced GigaChat 4 at the AI Journey conference on 2026-11-26. That is earlier than the 2026-12-12 event date. The exact announcement URL and the primary publication date are not verified. Checking them means resolving the giga.chat or layer3labs.io redirects.
- Search summaries report architecture and serving details. These include 64/32 decoder layers, 256/192 routed experts, a GDN+MLA+DSA 3:1 ratio, DFlash2 and recurrent MTP speculative decoding, and FP8, BF16 and GGUF weights in ai-sage/gigachat-4 and salute-developers/gigachat4. They also include vLLM and SGLang serving recipes, with two 8x H100 80GB nodes at TP=16 for 708B FP8. Agent tool support is listed for Pi, OpenHands, Codex CLI and Claude Code. The summaries also claim 80.89% on SWE-bench Verified (7-hour timeout), plus BFCL v4, IFBench, GPQA Diamond and Terminal-Bench results. None of these could be checked against exact primary page URLs.
- Community discussion on Reddit (r/LocalLLaMA) appeared in search summaries. It shows interest in the hybrid architecture and the 1M context. It also shows doubts about the 708B hardware requirements and the 37B noncommercial licensing. The thread URLs and post dates were hidden behind grounding redirects.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/ai-sage/GigaChat4-37B-A4B/?erid=2W5zFGT52dQ | ai-sage/GigaChat4-37B-A4B | 2026-12-18 |
| https://huggingface.co/ai-sage/GigaChat4-708B-A41B/?erid=2W5zFGT52dQ | ai-sage/GigaChat4-708B-A41B | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:gigachat-4, thread gigachat-development, 1 dated event 2026-12-12 → 2026-12-12.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
