---
title: GalaxyAce LoRA
category: projects
date: 2026-03-30
tags: [galaxyace-lora, project]
aliases: ["GalaxyAce LoRA"]
---

# GalaxyAce LoRA

**Development line:** `project:galaxyace-lora` · thread `galaxyace-lora`  
**Last event:** 2026-03-30 · 1 dated since 2026-03-30 · **Researched:** 2026-09-04 · confidence: medium

## What it is

GalaxyAce LoRA is a set of separate style LoRAs for a photo and video author who needs footage with the look of an inexpensive Android camera from the early 2010s. — colour rendering, exposure and lens softness; — for the LTX variants, sensor noise, compression and handheld shake; — for H3, the same visual effect on video with native audio. Each file is tied to its own base model: LTX-2/2.3, Z-Image-Turbo, Krea 2 and MiniMax H3 do not use interchangeable weights. Verdict: this is an adapter for a specific workflow, not a universal filter for any checkpoint.

## Development line

- **2026-03-30 — GalaxyAce LoRA version-specific Civitai reference recorded.** On 2026-03-30, this development line recorded a version-specific Civitai URL for GalaxyAce LoRA, identifying model 2200329 and version 2808759. It provides a dated identity anchor for that model version, while its release context, training details, and compatibility remain unverified.

## What changed

GalaxyAce LoRA — the line moved from LTX-2.3 to separate variants for Krea 2 and MiniMax H3. 2026-03-30 — the link to version 2808759 fixes the LTXV 2.3 variant; the public update describes strength 1.0, no trigger word, and attaching the LoRA after the checkpoint inside the ComfyUI T2V/I2V subgraph. 2026-06-25 (found today, author update) — a separate variant for Krea 2 Raw and Turbo was added; strength now depends on how close the prompt is to the everyday scenes from the training data. 2026-07-06 — the root model page is listed without a version ID; a new weight or setting cannot be established for this date. 2026-08-05 (found today, author update) — the MiniMax H3 variant 3201619 was added for video with native sound and a different prompt form. As of 2026-09-04 the available card is named MiniMax H3, but its content requires sign-in.

## How to use this

As of 2026-03-30, practitioners can retain Civitai model 2200329, version 2808759 as the dated provenance reference for GalaxyAce LoRA, but should not infer its training method, contents, compatibility, or later updates from this line alone.

1. Open the card, sign in to Civitai and select the MiniMax H3 variant specifically; do not load an LTX or Krea weight into an H3 workflow.
  — <https://civitai.red/models/2200329/galaxyace-lora>
2. Install MiniMax H3 Base following the official instructions and start from the recommended ComfyUI T2V or R2V template.
  — <https://github.com/MiniMax-AI/MiniMax-H3>
3. Attach the H3-compatible GalaxyAce LoRA to the LoRA slot of the H3 workflow; the mirror of the current version lists starting values: strength 1.0, guidance_scale 1, 768p/24 fps, frame count 17n+5 and sizes that are multiples of 32.
  — <https://fastsdmodel.com/models/2200329?lang=zh>
4. Write a coherent prompt in this order: "scene → timecoded beats → camera behaviour → audio → no text or logos".
  — <https://www.reddit.com/r/comfyui/comments/1vgkbej/sora_2_vibes_on_minimax_h3_galaxyace_lora_update/>

## Best practices

- For MiniMax H3, describe the desired sound explicitly, and do not use tag tails or weight brackets as in CLIP pipelines; structure and positive wording work more reliably.
  — <https://fastsdmodel.com/models/2200329?lang=zh>
- Do not mix the cheap-camera effect with words such as cinematic, anamorphic, depth of field, iPhone and named colour grades: they conflict with a fixed small lens and auto exposure.
  — <https://www.reddit.com/r/comfyui/comments/1vgkbej/sora_2_vibes_on_minimax_h3_galaxyace_lora_update/>
- Only for the Krea 2 variant: start at 1.0 on everyday scenes, use 1.25–1.45 as a Realism Detailer and 1.7–2.0 for the full effect or an unusual plot; these are not H3 parameters.
  — <https://www.reddit.com/r/comfyui/comments/1ufksvg/galaxyace_lora_update_now_supports_krea_2/>
- If speech loses sync in H3, the mirror instruction advises first lowering the LoRA strength to 0.7 rather than rewriting the prompt; a negative prompt is not a working way to exclude content there.
  — <https://fastsdmodel.com/models/2200329?lang=zh>

## Superseded by this

- 2026-03-30 — the LTX-2.3 instruction to attach the LoRA after the checkpoint is not a universal instruction after the H3 variant appeared; it remains applicable only to the LTXV 2.3 weight.
- 2026-06-25 — the Krea 2 strength scale from 1.0 to 2.0 is outdated as a general recommendation for GalaxyAce LoRA: it applies only to Krea-2 Raw/Turbo.
- 2026-07-06 — the root link without a version ID cannot be considered a pointer to the current weight; the H3 variant 3201619 was published later.

## Still unknown

- The direct Civitai card requires sign-in: the file list, SHA-256, license, author account and availability of earlier versions are not confirmed.
- The H3 parameters from Fast SD Model were taken from a third-party mirror and have not been checked against the file downloadable from Civitai.
- The two dated links share one model ID, 2200329, so there are no signs of two different items; LTX, Krea and H3 look like different base-specific versions of one series.
- A Hugging Face repository with the same name exists, but its origin is not linked to the Civitai model by a verifiable source; it is excluded from the instructions.

## Sources

| source | title | read |
|---|---|---|
| https://civitai.red/models/2200329/galaxyace-lora | GalaxyAce LoRA - MiniMax H3 GalaxyAce LoRA | Hailuo H3 by MiniMax LoRA | Civitai | 2026-09-04 |
| https://www.reddit.com/r/comfyui/comments/1vgkbej/sora_2_vibes_on_minimax_h3_galaxyace_lora_update/ | Sora 2 vibes on MiniMax H3 — GalaxyAce LoRA Update | 2026-09-04 |
| https://github.com/MiniMax-AI/MiniMax-H3 | MiniMax H3 | 2026-09-04 |
| https://fastsdmodel.com/models/2200329?lang=zh | GalaxyAce LoRA | Fast SD Model | 2026-09-04 |
| https://civitai.com/models/2200329/galaxyace-lora?modelVersionId=2808759 | GalaxyAce LoRA model URL (version 2808759) | 2026-09-04 |
| https://www.reddit.com/r/comfyui/comments/1s5g11w/galaxyace_lora_update_now_supports_ltx23/ | GalaxyAce LoRA Update — Now Supports LTX-2.3 | 2026-09-04 |
| https://www.reddit.com/r/comfyui/comments/1ufksvg/galaxyace_lora_update_now_supports_krea_2/ | GalaxyAce LoRA Update — Now Supports Krea 2 | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `project:galaxyace-lora`, thread `galaxyace-lora`, 1 dated events 2026-03-30 → 2026-03-30.
- **Practical note:** As of 2026-03-30, practitioners can retain Civitai model 2200329, version 2808759 as the dated provenance reference for GalaxyAce LoRA, but should not infer its training method, contents, compatibility, or later updates from this line alone.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
