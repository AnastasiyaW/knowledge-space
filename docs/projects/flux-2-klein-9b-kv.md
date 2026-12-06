---
title: FLUX.2 [Klein] KV - 9B — Model release and local inference
category: projects
date: 2026-03-13
tags: [flux-2-klein-9b-kv, image_generation, model-release-and-local-inference, project]
aliases: ["FLUX.2 [Klein] KV - 9B"]
---

# FLUX.2 [Klein] KV - 9B — Model release and local inference

**Development line:** `project:flux-2-klein-9b-kv` · thread `model-release-and-local-inference`  
**Last event:** 2026-03-13 · 1 dated since 2026-03-13 · **Researched:** 2026-09-05 · confidence: medium

## What it is

FLUX.2 [klein] 9B-KV is a 9B flow model for local or API editing, for cases where the regular FLUX.2 [klein] 9B spends time reprocessing the same references. - text-to-image; - editing of a single image; - multi-reference editing with a KV cache; - BF16 and the official FP8 variant, plus third-party GGUF quantizations. Measure: a 9B flow model, an 8B Qwen3 text embedder, 4 steps; the official BF16 variant needs about 29 GB VRAM and is aimed at RTX 5090 or higher. Verdict: choose it for iterative multi-reference editing, not for speeding up plain text-to-image.

## Development line

- **2026-03-13 — FLUX.2 Klein 9B KV model availability and local-use resources.** Step zero computes the K/V of the references, steps 1–3 reuse the cache. The official model card claims up to 2.5× for multi-reference editing; a more detailed table shows dependence on the number of references and resolution — from 1.21× to 2.66×.

## What changed

2026-01-15 — Black Forest Labs released the FLUX.2 [klein] family: 9B already combined text-to-image, single-reference and multi-reference editing in a 4-step distilled model. 2026-03-12 — the official inference repository got the commit "FLUX.2 [klein] KV": a separate reference-caching path, a `flux.2-klein-9b-kv` choice in the CLI, and a speed-up table. 2026-03-13 — FLUX.2 [klein] 9B-KV was released as an exact 9B variant with K/V caching: step zero computes the K/V of the references, steps 1–3 reuse the cache. The official model card claims up to 2.5× for multi-reference editing; a more detailed table shows dependence on the number of references and resolution — from 1.21× to 2.66×.

## How to use this

From 2026-03-13, practitioners should evaluate this line through the linked Hugging Face checkpoint or demo, and use the linked GGUF and ComfyUI workflow resources when selecting a local inference path.

1. Accept the terms of the gated model and the FLUX Non-Commercial License, then download the official BF16 checkpoint or the FP8 variant.
  — <https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-kv>
2. For the local Python path, update Diffusers from GitHub, load `Flux2KleinKVPipeline`, move it to CUDA in bfloat16, and start with 1024×1024 and 4 inference steps.
  — <https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-kv>
3. For the official CLI, set `KLEIN_9B_KV_MODEL_PATH`, run `scripts/cli.py --model_name flux.2-klein-9b-kv`, specify one or more `input_images`, then the text instruction.
  — <https://github.com/black-forest-labs/flux2/blob/main/docs/flux2_klein_kv_cache.md>
4. For ComfyUI with a smaller disk and VRAM budget, you can take a third-party GGUF, put it in `ComfyUI/models/unet`, install ComfyUI-GGUF and import a compatible workflow; this is a community path, not the official BFL runtime.
  — <https://huggingface.co/QuantStack/FLUX.2-Klein-9B-KV-GGUF>
5. For cloud runs, use the current `flux-2-klein-9b-preview` for the latest KV improvements, or the fixed `flux-2-klein-9b` when reproducibility matters; poll the returned `polling_url`.
  — <https://docs.bfl.ai/quick_start/generating_images>

## Best practices

- Count on the speed-up only in image-conditioned tasks: the cache stores the K/V of the reference images specifically.
  — <https://github.com/black-forest-labs/flux2/blob/main/docs/flux2_klein_kv_cache.md>
- Check the gain at your own number of references and resolution: the official table gives 2.66× for four references at 512×512, but 1.85× at 1440×1440.
  — <https://github.com/black-forest-labs/flux2/blob/main/docs/flux2_klein_kv_cache.md>
- Write a detailed descriptive instruction: FLUX.2 [klein] has no prompt upsampling, so important objects, changes and properties to keep must be named explicitly.
  — <https://docs.bfl.ai/flux_2/flux2_overview>
- Do not carry over the 13 GB VRAM requirement of Klein 4B to 9B-KV: for the official 9B-KV the guideline is about 29 GB VRAM.
  — <https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-kv>
- For stable production results, choose the non-preview API endpoint; preview is meant for the latest weight changes.
  — <https://docs.bfl.ai/flux_2/flux2_overview>

## Superseded by this

- 2026-03-12 — manual activation of the KV cache in the official CLI is not needed: choosing `flux.2-klein-9b-kv` enables the KV path automatically.
- 2026-03-13 — for multi-reference editing, the regular FLUX.2 [klein] 9B stopped being the preferred low-latency choice; 9B-KV keeps its capabilities and removes the reprocessing of references.
- 2026-09-05 — the preview API variant cannot be considered reproducible: the current documentation separates the changing `flux-2-klein-9b-preview` from the fixed `flux-2-klein-9b`.

## Still unknown

- No independent run was performed: the stated speed-ups are official measurements, but the card does not disclose the full benchmark setup and does not replace a measurement on your own references and resolution.
- BF16, FP8 and GGUF are not interchangeable runtime paths: the GGUF conversion, ComfyUI-GGUF and the YarvixPA workflow are a third-party integration and have no independent end-to-end confirmation here.
- The Chinese-language search turned up a secondary ComfyUI guide but not a primary source; its recommendations have not been upgraded to official compatibility.
- There is no sign that the links refer to different models: BF16 and FP8 are official variants of one 9B-KV, and GGUF is a direct third-party quantization of the same base.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-kv | black-forest-labs/FLUX.2-klein-9b-kv · Hugging Face | 2026-09-05 |
| https://huggingface.co/black-forest-labs/FLUX.2-klein-9b-kv-fp8 | black-forest-labs/FLUX.2-klein-9b-kv-fp8 · Hugging Face | 2026-09-05 |
| https://github.com/black-forest-labs/flux2/blob/main/docs/flux2_klein_kv_cache.md | FLUX.2 [klein] 9B KV Cache — official inference documentation | 2026-09-05 |
| https://github.com/black-forest-labs/flux2/commits/main/docs/flux2_klein_kv_cache.md | History for flux2_klein_kv_cache.md — commit “FLUX.2 [klein] KV”, 2026-03-12 | 2026-09-05 |
| https://bfl.ai/blog/flux2-klein-towards-interactive-visual-intelligence | FLUX.2 [klein]: Towards Interactive Visual Intelligence — Black Forest Labs, 2026-01-15 | 2026-09-05 |
| https://docs.bfl.ai/flux_2/flux2_overview | FLUX.2 Overview — Black Forest Labs documentation | 2026-09-05 |
| https://docs.bfl.ai/quick_start/generating_images | Image Generation with Text Prompts — Black Forest Labs documentation | 2026-09-05 |
| https://huggingface.co/QuantStack/FLUX.2-Klein-9B-KV-GGUF | QuantStack/FLUX.2-Klein-9B-KV-GGUF · Hugging Face | 2026-09-05 |
| https://github.com/YarvixPA/ComfyUI-YarvixPA/blob/main/example_workflows/YarvixPA%20-%20Flux2%209B%20KV%20-%20GGUF.json | YarvixPA — Flux2 9B KV GGUF workflow | 2026-09-05 |
| https://www.stablediffusiontutorials.com/2026/03/flux2-klein-9b-kv.html | Flux2 Klein 9B KV (BF16/FP8/GGUF): Improved Multi-Editing, 2026-03-13 | 2026-09-05 |
| https://www.runcomfy.com/zh-CN/comfyui-workflows/flux-2-klein-9b-kv-image-edit-in-comfyui-precision-prompt-editing | FLUX.2 Klein 9B KV ComfyUI image-edit guide, Simplified Chinese | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:flux-2-klein-9b-kv`, thread `model-release-and-local-inference`, 1 dated events 2026-03-13 → 2026-03-13.
- **Practical note:** From 2026-03-13, practitioners should evaluate this line through the linked Hugging Face checkpoint or demo, and use the linked GGUF and ComfyUI workflow resources when selecting a local inference path.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
