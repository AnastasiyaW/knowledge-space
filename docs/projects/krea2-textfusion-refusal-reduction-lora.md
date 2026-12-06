---
title: Krea2 TextFusion Refusal-Reduction LoRA
category: projects
date: 2026-07-15
tags: [krea2-textfusion-refusal-reduction-lora, krea2_textfusion_refusal_reduction_lora, project]
aliases: ["Krea2 TextFusion Refusal-Reduction LoRA"]
---

# Krea2 TextFusion Refusal-Reduction LoRA

**Development line:** `project:krea2-textfusion-refusal-reduction-lora` · thread `krea2-textfusion-refusal-reduction-lora`  
**Last event:** 2026-07-15 · 1 dated since 2026-07-15 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Krea2 TextFusion Refusal-Reduction LoRA is a rank-64 LoRA for Krea 2, intended to reduce the suppression of concepts that the base model already knows. — it changes attention and MLP in four TextFusion blocks; — it does not add styles, characters or new visual concepts; — it does not change the image transformer, txtmlp or the 1×12 tap projector. The current available version is v2.0; the publicly stated strength recommendation: 0.75–1.00.

## Development line

- **2026-07-15 — Civitai reference recorded for Krea2 TextFusion Refusal-Reduction LoRA.** A rank-64 TextFusion-only LoRA for Krea 2; an independent copy of the description confirms the four target blocks and strength 1.00, but gives no publication date of its own, so this is not a dated addition to the event.

## What changed

2026-07-15 — the v1.0 branch was published: a rank-64 TextFusion-only LoRA for Krea 2; an independent copy of the description confirms the four target blocks and strength 1.00, but gives no publication date of its own, so this is not a dated addition to the event. 2026-08-29 — v2.0: better prompt following and less smoothed textures are claimed; a range of 0.75–1.00 is recommended, and 1.50 is noted as working but not recommended.

## How to use this

From 2026-07-15, practitioners should use the linked Civitai page as the discovery reference for this LoRA and verify its current version, license, and usage details there before adoption; the sealed evidence supports no stronger operational recommendation.

1. Prepare a local Krea 2 Turbo workflow in ComfyUI and install the base weights, the Qwen3VL text encoder and the VAE per the official scheme.
  — <https://docs.comfy.org/tutorials/image/krea/krea-2>
2. Download the LoRA file, put it in `ComfyUI/models/loras/`, select this file in the Krea 2 LoRA node and enable the LoRA.
  — <https://docs.comfy.org/tutorials/image/krea/krea-2>
3. For v2.0, start at strength 0.75–1.00; compare the result with the same seed without the LoRA before changing the sampler or prompt.
  — <https://tungsten.run/model/GJjkvTwp3m>

## Best practices

- Do not use this adapter as a style or concept LoRA: it is declared for the TextFusion route, not for adding trained visual concepts.
  — <https://huggingface.co/Quiho/Krea2_TextFusion_Refusal-Reduction_LoRA_v1.0_lora>
- Keep the base Krea 2 workflow reproducible: use the official template and enable the LoRA with a separate switch so that its contribution can be checked.
  — <https://docs.comfy.org/tutorials/image/krea/krea-2>
- Do not raise v2.0 straight to 1.50: the launch page marks this value as not recommended.
  — <https://tungsten.run/model/GJjkvTwp3m>

## Superseded by this

- 2026-08-29: for v2.0, the earlier v1.0 recommendation "strength 1.00" was replaced by the current starting range of 0.75–1.00; this concerns the setting, not proof that v1.0 stopped being available.

## Still unknown

- The primary Civitai card did not open during checking, so its original publication date and the author's description of v1.0 are not confirmed directly.
- No independent dated changelog was found linking v2.0 to the same author publication; the name and the Civitai model ID on the v2.0 page match.

## Sources

| source | title | read |
|---|---|---|
| https://civitai.com/models/2775340/krea2-textfusion-refusal-reduction-lora | Krea2 TextFusion Refusal-Reduction LoRA | Civitai | 2026-09-05 |
| https://huggingface.co/Quiho/Krea2_TextFusion_Refusal-Reduction_LoRA_v1.0_lora | Quiho/Krea2_TextFusion_Refusal-Reduction_LoRA_v1.0_lora | 2026-09-05 |
| https://tungsten.run/model/GJjkvTwp3m | Krea2 TextFusion Refusal-Reduction v2.0 | 2026-09-05 |
| https://docs.comfy.org/tutorials/image/krea/krea-2 | Krea 2 | ComfyUI Documentation | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:krea2-textfusion-refusal-reduction-lora`, thread `krea2-textfusion-refusal-reduction-lora`, 1 dated events 2026-07-15 → 2026-07-15.
- **Practical note:** From 2026-07-15, practitioners should use the linked Civitai page as the discovery reference for this LoRA and verify its current version, license, and usage details there before adoption; the sealed evidence supports no stronger operational recommendation.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
