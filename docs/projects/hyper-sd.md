---
title: Hyper-SD
category: projects
date: 2024-08-28
tags: [hyper-sd, hyper_sd, project]
aliases: ["Hyper-SD"]
---

# Hyper-SD

**Development line:** `project:hyper-sd` · thread `hyper-sd`  
**Last event:** 2024-08-28 · 2 dated since 2024-04-22 · **Researched:** 2026-09-04 · confidence: medium

## What it is

Hyper-SD is a set of distilled LoRAs and one SDXL UNet for generating images in fewer steps instead of regular multi-step sampling. — N-step LoRA for SDXL, SD1.5, SD3 and FLUX.1-dev. — Unified LoRA for 1–8 steps for SDXL and SD1.5. — ControlNet examples and ready-made ComfyUI workflows for SDXL/SD1.5. Limit: this is not a universal base model; FLUX.1-dev and SD3 require access to closed base weights. Conclusion: use it only with an exactly named supported base, and do not transfer settings to new model families without testing.

## Development line

- **2024-04-22 — Hyper-SD launched public models and interactive demos.** On 2024-04-22, Hyper-SD launched a public project site and model repository, alongside interactive demonstrations for one-step XL text-to-image and scribble-guided workflows. This was a public availability milestone for the project. The linked resources alone do not establish training details, benchmark results, or exact release versions.
- **2024-08-28 — Hyper-SD added FLUX.1-dev LoRA checkpoint variants.** On 2024-08-28, Hyper-SD added two LoRA checkpoint variants for FLUX.1-dev, corresponding to 8-step and 16-step generation. This extended the project's public artifact line to a FLUX.1-dev workflow. The dated links do not establish the checkpoints' quality, licensing, or whether they replaced earlier Hyper-SD artifacts.

## What changed

Hyper-SD is a development line that moved from accelerating SDXL/SD1.5 to four specific base-model families. — 2024-04-22: practical entry points appeared — the weights repository, Hyper-SDXL one-step text-to-image and Hyper-SD15 Scribble. — 2024-04-30 and 2024-05-13 [found today]: CFG-preserved LoRAs for 8 and 12 steps were added for SDXL and SD1.5, designed for CFG 5–8. — 2024-08-19 [found today]: CFG LoRAs for SD3 for 4, 8 and 16 steps were added. — 2024-08-28: Hyper-FLUX.1-dev LoRAs for 8 and 16 steps were added; the official card dates their availability to 2024-08-26. — 2024-11-04 [found today]: the paper was updated to v3 and accepted at NeurIPS 2024; no new checkpoint is claimed in this record. — 2026-09-04 [found today]: the current official card still documents FLUX.1-dev, SD3-Medium, SDXL Base 1.0 and SD v1.5, but does not claim support for newer families. Measure: each verified FLUX LoRA for 8 and 16 steps takes 1.39 GB. Conclusion: the current practical scope is accelerating these fixed bases, not a general adapter for new diffusion models.

## How to use this

From 2024-04-22, practitioners could evaluate Hyper-SD through its public model and demo resources. From 2024-08-28, practitioners working with FLUX.1-dev should select and test the 8-step or 16-step Hyper-SD LoRA variant rather than assuming the earlier Hyper-SD assets apply unchanged.

1. Hyper-SD: choose exactly one supported base and a LoRA of the same family with the needed number of steps; do not use one file as universal for SDXL, SD1.5, SD3 and FLUX.
  — <https://huggingface.co/ByteDance/Hyper-SD>
2. Hyper-SD: for FLUX.1-dev or SD3, first get access to the base model, then load the LoRA through a compatible Diffusers pipeline, fuse it, and move the pipeline to CUDA.
  — <https://huggingface.co/ByteDance/Hyper-SD>
3. Hyper-SD: start with the official settings of the family — for FLUX.1-dev use a LoRA scale of about 0.125, 8 or 16 steps and guidance 3.5; for SD3 use scale 0.125 and guidance 3/5/7 at 4/8/16 steps.
  — <https://huggingface.co/ByteDance/Hyper-SD>
4. Hyper-SD: for the SDXL/SD1.5 N-step LoRA, set DDIM with trailing timestep spacing; for the unified LoRA, use TCDScheduler and tune the step count with eta.
  — <https://huggingface.co/ByteDance/Hyper-SD>
5. Hyper-SD: in ComfyUI, import the workflow that matches the weight family; for the one-step SDXL UNet, install the attached custom scheduler into custom_nodes.
  — <https://huggingface.co/ByteDance/Hyper-SD/tree/main/comfyui>

## Best practices

- Hyper-SD: first reproduce the official baseline on one prompt and the target step count, and only then change the LoRA scale, CFG or eta.
  — <https://huggingface.co/ByteDance/Hyper-SD>
- Hyper-SD: do not mix scheduler approaches — N-step variants use DDIM trailing, unified variants use TCDScheduler.
  — <https://huggingface.co/ByteDance/Hyper-SD>
- Hyper-SD: when working with ControlNet, keep the same base model family and sampler recipe as in the official example, instead of transferring settings between SDXL and SD1.5.
  — <https://huggingface.co/ByteDance/Hyper-SD>
- Hyper-SD: for ComfyUI, use the published workflow as the starting configuration; the one-step SDXL UNet without the required scheduler custom node does not reproduce the stated timestep-800 mode.
  — <https://huggingface.co/ByteDance/Hyper-SD/tree/main/comfyui>

## Superseded by this

- 2024-04-22 — presenting Hyper-SD only as an accelerator for SDXL/SD1.5 became incomplete after the official LoRAs for SD3 of 2024-08-19 and FLUX.1-dev of 2024-08-26.
- 2024-04-22 — transferring the one-step demo settings to all bases no longer works: later official instructions separate FLUX, SD3, SDXL and SD1.5 by LoRA, scheduler, CFG and step count. No early checkpoint is officially marked deprecated.

## Still unknown

- Official support for Flux.1 Kontext, Flux.2, SD3.5, SDXL-derived checkpoints and current ComfyUI/Diffusers versions is not confirmed.
- The current card ends the checkpoint announcement list at 2024-08-26; this does not prove the project has stopped, but no newer roadmap was found.
- The Hugging Face Spaces exist, but their successful generation under current load was not tested.

## Sources

| source | title | read |
|---|---|---|
| https://hyper-sd.github.io/ | Hyper-SD: Trajectory Segmented Consistency Model for Efficient Image Synthesis | 2026-09-04 |
| https://huggingface.co/ByteDance/Hyper-SD | ByteDance/Hyper-SD | 2026-09-04 |
| https://huggingface.co/spaces/ByteDance/Hyper-SDXL-1Step-T2I | Hyper SDXL 1Step T2I | 2026-09-04 |
| https://huggingface.co/spaces/ByteDance/Hyper-SD15-Scribble | Hyper SD15 Scribble | 2026-09-04 |
| https://huggingface.co/ByteDance/Hyper-SD/blob/main/Hyper-FLUX.1-dev-8steps-lora.safetensors | Hyper-FLUX.1-dev-8steps-lora.safetensors | 2026-09-04 |
| https://huggingface.co/ByteDance/Hyper-SD/blob/main/Hyper-FLUX.1-dev-16steps-lora.safetensors | Hyper-FLUX.1-dev-16steps-lora.safetensors | 2026-09-04 |
| https://huggingface.co/ByteDance/Hyper-SD/tree/main/comfyui | ByteDance/Hyper-SD ComfyUI workflows | 2026-09-04 |
| https://arxiv.org/abs/2404.13686 | Hyper-SD: Trajectory Segmented Consistency Model for Efficient Image Synthesis | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `project:hyper-sd`, thread `hyper-sd`, 2 dated events 2024-04-22 → 2024-08-28.
- **Practical note:** From 2024-04-22, practitioners could evaluate Hyper-SD through its public model and demo resources. From 2024-08-28, practitioners working with FLUX.1-dev should select and test the 8-step or 16-step Hyper-SD LoRA variant rather than assuming the earlier Hyper-SD assets apply unchanged.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
