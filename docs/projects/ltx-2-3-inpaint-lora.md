---
title: LTX-2.3 inpaint LoRA
category: projects
date: 2026-03-24
tags: [ltx-2-3-inpaint-lora, ltx_2_3_inpaint_lora, project]
aliases: ["LTX-2.3 inpaint LoRA"]
---

# LTX-2.3 inpaint LoRA

**Development line:** `project:ltx-2-3-inpaint-lora` · thread `ltx-2-3-inpaint-lora`  
**Last event:** 2026-03-24 · 1 dated since 2026-03-24 · **Researched:** 2026-09-05 · confidence: medium

## What it is

LTX-2.3 inpaint LoRA is a set of community LoRAs for video masking in Lightricks/LTX-2.3: text-only inpaint, inpaint with a reference, and a choice of checkpoint by prompt following or by mask use. — it replaces or adds objects only inside the prepared area; — the MR2V variant accepts a visual reference, or an empty reference for text-only mode; — it is not the official LTX In-Outpainting IC-LoRA and not a declared solution for face/body swap. Limit: for MR2V the size and preparation of the mask are critical; the author states that quality drops noticeably below FP8. Verdict: suitable for object edits in short video if the workflow reproduces its colour coding; for faces and for the official LTX-2.5 in/outpainting, a different adapter is needed.

## Development line

- **2026-03-24 — LTX LoRA distribution links recorded.** On March 24, 2026, this development line recorded links to an LTX-LoRAs repository on Hugging Face and an LTX LoRAs page on Civitai. The links indicate a public distribution or discovery step relevant to the project, but the record does not establish the exact model variant, inpainting behavior, compatibility, provenance, or release details.

## What changed

2026-03-24 — the LTX-2.3 inpaint LoRA was shown as a ready workflow for object replacement, local frame editing and fixing a separate area without regenerating the whole clip. 2026-04-06 — the experimental MR2V variant `ltx23_inpaint_masked_r2v_rank32_v1_3000steps.safetensors` was published: reference-guided inpaint inside a mask, aimed at objects, not face/body swap. 2026-04-08 — the README corrected the names of two text-to-video checkpoints: the earlier `ltx23_inpaint_rank128...` names were replaced by `ltx23_inpaint_masked_t2v_rank128...`.

## How to use this

As of 2026-03-24, practitioners should treat the linked Hugging Face and Civitai locations as sources to inspect and verify before use, rather than assuming they provide a confirmed LTX-2.3 inpainting LoRA or a particular compatibility claim.

1. Install the LTX-2 pipeline via `uv sync --frozen`, then download the LoRA set and the Gemma text encoder.
  — <https://huggingface.co/Alissonerdx/LTX-LoRAs/tree/main>
2. For the native pipeline, load the required file via `--lora` and start with a weight of 1.0; for image-to-video, add `--image`.
  — <https://huggingface.co/Alissonerdx/LTX-LoRAs/tree/main>
3. For inpaint, do not pass the mask as a separate channel: embed it in the guide video and feed it through `LTXVAddGuideMulti`; the mask is magenta `(255,0,255)`, the reference area is chroma-key green `(0,255,0)`.
  — <https://huggingface.co/Alissonerdx/LTX-LoRAs/blob/main/README.md>
4. For object replacement with a reference, choose `ltx23_inpaint_masked_r2v_rank32_v1_3000steps.safetensors`; for text-only mode, use an empty reference and a detailed prompt.
  — <https://www.reddit.com/r/StableDiffusion/comments/1secygl/inpainting_with_reference_to_ltx23_mr2v/>

## Best practices

- First compare the 2500-step and 10000-step variants: the first is oriented to prompt following, the second to filling the mask; do not treat one checkpoint as universally best.
  — <https://huggingface.co/Alissonerdx/LTX-LoRAs/blob/main/README.md>
- For MR2V, start with Blockify Mask size 8 and widen the mask if needed: the training distribution used block-based marking, and a tight mask worsens object replacement.
  — <https://huggingface.co/Alissonerdx/LTX-LoRAs/blob/main/README.md>
- Do not apply MR2V as a face/body-swap model; it was trained mainly on objects. Check the result at least in FP8, since the author's lower precision gave a noticeable drop in quality.
  — <https://www.reddit.com/r/StableDiffusion/comments/1secygl/inpainting_with_reference_to_ltx23_mr2v/>

## Superseded by this

- 2026-04-08: the names `ltx23_inpaint_rank128_v1_02500steps.safetensors` and `ltx23_inpaint_rank128_v1_10000steps.safetensors` in the examples were replaced by `ltx23_inpaint_masked_t2v_rank128_v1_02500steps.safetensors` and `ltx23_inpaint_masked_t2v_rank128_v1_10000steps.safetensors`.
- The official LTX-2.5 In-Outpainting IC-LoRA does not automatically replace this community set: it is a separate checkpoint and workflow.

## Still unknown

- Civitai returned no readable page content during research, so its existence is confirmed only as a link from the event, without independent checking of current files or version.
- The timestamp of the initial upload of each Hugging Face file was not obtained; 24.03.2026 confirms the public presentation of the workflow, not the Git timestamp of a specific weight.
- The official `ltx-2.3-22b-ic-lora-in-outpainting-0.9.safetensors`, which LTX uses in LTX-2.5, has not been shown to be compatible with or interchangeable with the community files from Alissonerdx.
- 2026-03-24 — On this day the set was described as a workflow for removing or replacing objects, targeted frame editing, and fixing one area without regenerating the whole clip ([source](https://www.youtube.com/watch?v=PX3-OqOz6rE)).
- 2026-04-06 — The author named the exact experimental MR2V file `ltx23_inpaint_masked_r2v_rank32_v1_3000steps.safetensors`; it performs reference-based inpaint inside a mask, is aimed at objects, and is not intended for face/body swap ([source](https://www.reddit.com/r/StableDiffusion/comments/1secygl/inpainting_with_reference_to_ltx23_mr2v/)).
- 2026-04-08 — The README renamed two T2V inpaint checkpoints to variants with `masked_t2v`, correcting the file names shown earlier ([source](https://huggingface.co/Alissonerdx/LTX-LoRAs/commit/345088ffcbda7ea9680bd73e145371e527450ff6)).

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/Alissonerdx/LTX-LoRAs/tree/main | Alissonerdx/LTX-LoRAs | 2026-09-05 |
| https://huggingface.co/Alissonerdx/LTX-LoRAs/blob/main/README.md | README.md · Alissonerdx/LTX-LoRAs | 2026-09-05 |
| https://civitai.com/models/2484952/ltx-loras | LTX LoRAs - LTX-2.3 Inpainting | Civitai | 2026-09-05 |
| https://www.youtube.com/watch?v=PX3-OqOz6rE | LTX23 Inpainting Is Here: Alissonerdx Inpaint LoRA + Ready Workflows | 2026-09-05 |
| https://www.reddit.com/r/StableDiffusion/comments/1secygl/inpainting_with_reference_to_ltx23_mr2v/ | Inpainting with reference to LTX-2.3 (MR2V) | 2026-09-05 |
| https://huggingface.co/Alissonerdx/LTX-LoRAs/commit/345088ffcbda7ea9680bd73e145371e527450ff6 | Update README.md · Alissonerdx/LTX-LoRAs | 2026-09-05 |
| https://docs.ltx.io/open-source-model/feature-guides/editing-effects/in-outpainting | Inpainting and Outpainting | LTX Documentation | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:ltx-2-3-inpaint-lora`, thread `ltx-2-3-inpaint-lora`, 1 dated events 2026-03-24 → 2026-03-24.
- **Practical note:** As of 2026-03-24, practitioners should treat the linked Hugging Face and Civitai locations as sources to inspect and verify before use, rather than assuming they provide a confirmed LTX-2.3 inpainting LoRA or a particular compatibility claim.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
