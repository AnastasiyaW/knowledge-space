---
title: "BerryLM OS"
category: "projects"
date: 2026-12-09
tags: ["berrylm-os", "berrylm-os-open-release", "project"]
aliases: ["BerryLM OS"]
---

# BerryLM OS

**Development line:** project:berrylm-os · thread berrylm-os-open-release  
**Last event:** 2026-12-09 · 2 dated since 2026-12-04 · **Researched:** 2026-12-10 · confidence: high

## What it is

BerryLM OS is an open-weight hybrid mixture-of-experts language model. It is for people who run Russian and English text generation, reasoning, tool calling and agents on their own infrastructure.

- Weights: BF16, FP8 and GGUF
- Draft model: DFlash2, for speculative decoding

The base model has about 18.3B total parameters, 3.2B active and a 256K-token context window. The model card gives working Transformers, vLLM and SGLang instructions. No independent production evaluation exists yet.

## Development line

- **2026-12-04 — BerryLM OS update.** A draft SGLang pull request added a BerryLM model implementation, reasoning and tool-call parsers, and DFlash2 speculative-decoding support. It is still a draft, so upstream SGLang had not merged support at the time checked.
- **2026-12-09 — RWB releases open-weight BerryLM OS MoE model under Apache 2.0.** RWB (Wildberries and Russ) published BerryLM OS on Hugging Face under Apache 2.0. The model has about 18.3B total and 3.2B active parameters and a 256K context. It comes as BF16, FP8 and GGUF, plus a DFlash2 draft model for speculative decoding.
  - RWB calls BerryLM OS the smaller model of the BerryLM family. It is trained on proprietary and Russian-language data and aimed at locally run AI products and agent scenarios. The announcement confirms downloadable Hugging Face weights and Apache-2.0 licensing. (2026-12-09) — <https://www.cnews.ru/news/line/2026-12-09_rwb_opublikovala_v_otkrytom>
  - The model card describes a hybrid Russian-and-English MoE with 40 decoder layers and a thinking mode. It has 128 routed experts with top-8 routing plus a shared expert, and a 180,224-token vocabulary. BF16 weights take 34 GiB and FP8 weights 17.8 GiB. GGUF variants are there for llama.cpp. (2026-12-09) — <https://huggingface.co/rwb-ai/BerryLM-OS>

## What changed

The weights are now public under Apache-2.0, in BF16, FP8 and GGUF, with the DFlash2 draft model alongside. The serving integration that was only a draft can now be used for local and server deployment.

## How to use this

1. For direct Python use, install the pinned Transformers release and load rwb-ai/BerryLM-OS with trust\_remote\_code=True. Render messages through the supplied chat template before generating.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>
2. Pass enable\_thinking=False to the chat template when you want a direct answer. By default the template emits a reasoning section before the final answer.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>
3. For vLLM or SGLang serving, use the branches named in the model card while their BerryLM pull requests are unmerged. Then start the server with the berrylm reasoning and tool-call parsers.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>
4. Use the FP8 artifact for supported accelerated serving. Use the GGUF artifact with a llama.cpp build that supports BerryLM. Use DFlash2 only on a server configured for DFlash speculative decoding.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>

## Best practices

- Set the context and concurrent-sequence limits to fit GPU memory. The BF16 model alone takes 34 GiB, and the full-context KV cache adds about 5 GiB.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>
- Install flash-linear-attention when long-prompt speed matters. Without it the documented Torch reference path is correct but slower.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>
- Do not assume released vLLM, SGLang or llama.cpp support BerryLM OS until the linked pull requests are merged. Use the documented source revisions, or test a newer release first.
  — <https://huggingface.co/rwb-ai/BerryLM-OS>

## Superseded by this

- The guidance from 2026-12-05 that BerryLM OS had no public downloadable checkpoint is obsolete. The weights are now public.
  — <https://www.cnews.ru/news/line/2026-12-09_rwb_opublikovala_v_otkrytom>

## Still unknown

- The model card reports benchmark and hardware numbers run by the vendor. No independent reproduction was found.
- The model card says the vLLM, SGLang and llama.cpp changes it needs are proposed, not merged. Support in released upstream packages can change.
- No public, dated, firsthand deployment report from a practitioner was found.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/rwb-ai/BerryLM-OS | rwb-ai/BerryLM-OS | 2026-12-10 |
| https://huggingface.co/rwb-ai | rwb-ai \(rwb-ai\) | 2026-12-10 |
| https://www.cnews.ru/news/line/2026-12-09_rwb_opublikovala_v_otkrytom | RWB опубликовала в открытом доступе большую языковую модель BerryLM OS для бизнеса и разработчиков - CNews | 2026-12-10 |
| https://github.com/sgl-project/sglang/pull/55435 | \[Feat\] berrylm: Add BerryLM with DFlash2 support by DanilSmorchkov · Pull Request \#55435 · sgl-project/sglang · GitHub | 2026-12-10 |
| https://www.orcarouter.ai/zh-CN/blog/berrylm-os-rwb-open-weights-leak | BerryLM-OS：RWB 未发布的开放权重模型解析 | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:berrylm-os, thread berrylm-os-open-release, 2 dated events 2026-12-04 → 2026-12-09.
- **Practical note:** the usage and practice sections above carry the steps and their limits.
- **Confidence:** high. The dated "superseded" entries above say what is obsolete.
