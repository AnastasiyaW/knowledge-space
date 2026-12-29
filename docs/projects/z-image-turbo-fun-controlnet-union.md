---
title: Z-Image-Turbo-Fun-Controlnet-Union
category: projects
date: 2025-12-12
tags: [project, z-image-turbo-fun-controlnet-union, z-image-turbo-fun-controlnet-union-development, z_image]
aliases: ["Z-Image-Turbo-Fun-Controlnet-Union", "Z-Image-Turbo-Fun-Controlnet-Union-2.0"]
---

# Z-Image-Turbo-Fun-Controlnet-Union

**Development line:** `project:z-image-turbo-fun-controlnet-union` · thread `z-image-turbo-fun-controlnet-union-development`  
**Last event:** 2025-12-12 · 2 dated since 2025-12-02 · **Researched:** 2026-09-05 · confidence: high

## What it is

Z-Image-Turbo-Fun-Controlnet-Union is a family of ControlNet weights for Z-Image-Turbo in VideoX-Fun. Capabilities: steer generation by contours, depth, pose, lines, Scribble and Gray; use inpaint; apply a separate Tile checkpoint for super-resolution. The current Union 2.1-2602-8steps supports seven control types and is designed for 8 steps. Verdict: this is a local workflow, not a hosted inference provider; the current 2.1 branch has replaced 1.0 and 2.0 for practical use.

## Development line

- **2025-12-02 — Initial Z-Image-Turbo-Fun-Controlnet-Union repository milestone.** ControlNet on six blocks with Canny, HED, Depth, Pose and MLSD.
- **2025-12-12 — Z-Image-Turbo-Fun-Controlnet-Union 2.0 repository milestone.** More controllable blocks, longer training and an inpaint mode.

## What changed

2025-12-02 — the original Z-Image-Turbo-Fun-Controlnet-Union was published: ControlNet on six blocks with Canny, HED, Depth, Pose and MLSD. 2025-12-12 — Z-Image-Turbo-Fun-Controlnet-Union-2.0 was published: more controllable blocks, longer training and an inpaint mode. 2025-12-17 — 2.1 fixed a 2.0 bug in which the blocks ran two forward passes and slowed inference. 2025-12-22 — the 8-step distillation of 2.1 and the Tile model for super-resolution were released. 2026-01-12 — 2601 added Scribble, lite variants, and retraining against mask leakage and artifacts. 2026-02-26 — 2602 added Gray Control.

## How to use this

From 2025-12-02, practitioners should use the linked Z-Image-Turbo-Fun-Controlnet-Union repository as the dated starting point for this line; from 2025-12-12, they should separately evaluate the linked 2.0 repository rather than assume it is identical to the initial repository.

1. Clone VideoX-Fun and create the model folders `models/Diffusion_Transformer` and `models/Personalized_Model`.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>
2. Download the base Z-Image-Turbo weights and the current `Z-Image-Turbo-Fun-Controlnet-Union-2.1-2602-8steps.safetensors`; put the ControlNet in `models/Personalized_Model`.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>
3. Feed the prepared control image of the needed type and run the 2.1 workflow from VideoX-Fun; for inpaint, use the matching example `predict_i2i_inpaint_2.1.py`.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>
4. For 2602 Union, use 8 diffusion steps and choose one of Canny, Depth, Pose, MLSD, HED, Scribble or Gray control.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>

## Best practices

- For a new installation, choose 2.1-2602-8steps: it includes the 2.0 fixes, 8-step distillation and Gray Control.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>
- Keep a detailed text prompt; for 2.1 and 2.0, set `control_context_scale` in the range 0.65–1.00, and increase it for inpaint to keep the image continuous.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>
- For weak hardware, or for a more natural result at a high control scale, use the lite 2601/2602 variants; this weakens control, since control is applied to fewer layers.
  — <https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0>

## Superseded by this

- 2025-12-17 — Z-Image-Turbo-Fun-Controlnet-Union-2.0 is obsolete for new runs: 2.1 fixes its double-forward-pass error and restores single-step inference speed.
- 2025-12-22 — the non-distilled 2.1 is inferior to 2.1-8steps for ordinary generation: the model card recommends 8 steps.
- 2026-02-26 — 2.1-2601-8steps does not cover Gray Control; 2.1-2602-8steps is needed for it.

## Still unknown

- The path `Z-Image-Turbo-Fun-Controlnet-Union-2.0` now redirects to 2.1; a separate immutable model card for 2.0 is not available at this URL. The historical properties of 2.0 are confirmed by the preserved section "Models Before 2601" in the current primary card.
- It cannot be established from the available primary pages which exact text accompanied the source messages; the conclusions are tied to the publication and update dates of the weights in the primary repository.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union | alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union — Hugging Face model card | 2026-09-05 |
| https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union/commits/main | Commit history — Z-Image-Turbo-Fun-Controlnet-Union | 2026-09-05 |
| https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.0 | Z-Image-Turbo-Fun-Controlnet-Union-2.0 URL, redirected to the maintained 2.1 model card | 2026-09-05 |
| https://huggingface.co/alibaba-pai/Z-Image-Turbo-Fun-Controlnet-Union-2.1/commits/main | Commit history — Z-Image-Turbo-Fun-Controlnet-Union-2.1 | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:z-image-turbo-fun-controlnet-union`, thread `z-image-turbo-fun-controlnet-union-development`, 2 dated events 2025-12-02 → 2025-12-12.
- **Practical note:** From 2025-12-02, practitioners should use the linked Z-Image-Turbo-Fun-Controlnet-Union repository as the dated starting point for this line; from 2025-12-12, they should separately evaluate the linked 2.0 repository rather than assume it is identical to the initial repository.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
