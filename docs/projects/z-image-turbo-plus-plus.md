---
title: Z-Image Turbo++ — Research reference
category: projects
date: 2026-06-17
tags: [project, research-reference, z-image-turbo-plus-plus, z_image]
aliases: ["Z-Image Turbo++"]
---

# Z-Image Turbo++ — Research reference

**Development line:** `project:z-image-turbo-plus-plus` · thread `research-reference`  
**Last event:** 2026-06-17 · 1 dated since 2026-06-17 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Z-Image Turbo++ is a research text-to-image model for teams that want to check two-step generation instead of the eight-step Z-Image Turbo. — Distribution-Aligned Adversarial Learning: uses the teacher's images as the GAN target. — Step-Decoupled Parameterization: separates the parameters of the two denoising steps. — End-to-End Training with Iterative Regularization: passes the final quality evaluation into the first step. 2 steps instead of the teacher's 8; a separate ready-made checkpoint is not confirmed in the primary sources reviewed. Verdict: this is a reference for reproducing the research; for a working run today, only Z-Image-Turbo is confirmed.

## Development line

- **2026-06-17 — Z-Image Turbo++ paper reference linked.** On 2026-06-17, a Hugging Face Papers page, identified as paper 2606.12575, was linked in the Z-Image Turbo++ development line. The dated link establishes a research reference for the project, but does not establish the paper's title, technical claims, or release status. This history event records the reference itself rather than any unverified capabilities.

## What changed

2026-06-17 — Z-Image Turbo++ is described as a two-step distillation from the eight-step Z-Image Turbo; the difference is the number of steps, not a confirmed separate weight release.

## How to use this

From 2026-06-17, practitioners should treat the linked Hugging Face Papers record as a research reference to investigate, not as evidence of unverified technical claims or a product release.

1. For research reproduction, implement two independent denoising steps, training them on images from the eight-step teacher and keeping an auxiliary loss for the first step.
  — <https://arxiv.org/abs/2606.12575>
2. For practical generation, do not label the run as Turbo++: use the separately published eight-step Tongyi-MAI/Z-Image-Turbo.
  — <https://huggingface.co/Tongyi-MAI/Z-Image-Turbo>
3. For Z-Image-Turbo, load ZImagePipeline in bfloat16 on CUDA, set num_inference_steps=9, which gives 8 DiT passes, and guidance_scale=0.0.
  — <https://huggingface.co/Tongyi-MAI/Z-Image-Turbo>

## Best practices

- Keep Turbo++ and Z-Image-Turbo results separate in experiments: the paper defines Turbo++ as 2-step, while the official Turbo card defines it as 8-step.
  — <https://arxiv.org/abs/2606.12575>
- For the published Turbo, do not raise guidance_scale: the model card sets it to 0.0.
  — <https://huggingface.co/Tongyi-MAI/Z-Image-Turbo>
- Use bfloat16 on a supported GPU; enable CPU offload only when memory is short, accepting a slower run.
  — <https://huggingface.co/Tongyi-MAI/Z-Image-Turbo>

## Superseded by this

- 2026-06-10 — the research constraint that limited the Z-Image line to the 4–8 step range is outdated: this work demonstrates two-step distillation.

## Still unknown

- Separate official weights, code, model card or a compatible runtime for Turbo++ are not confirmed among the primary sources reviewed; absence from the pages checked does not prove that they do not exist.
- The Turbo++ abstract has no numerical quality or speed tables; a decision on adoption needs a reproducible benchmark with the same prompts and hardware.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/papers/2606.12575 | Paper page - High-Fidelity Two-Step Image Generation via Teacher-Aligned End-to-End Distillation | 2026-09-05 |
| https://arxiv.org/abs/2606.12575 | High-Fidelity Two-Step Image Generation via Teacher-Aligned End-to-End Distillation | 2026-09-05 |
| https://arxiv.org/abs/2511.22699 | Z-Image: An Efficient Image Generation Foundation Model with Single-Stream Diffusion Transformer | 2026-09-05 |
| https://huggingface.co/Tongyi-MAI/Z-Image-Turbo | Tongyi-MAI/Z-Image-Turbo | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:z-image-turbo-plus-plus`, thread `research-reference`, 1 dated events 2026-06-17 → 2026-06-17.
- **Practical note:** From 2026-06-17, practitioners should treat the linked Hugging Face Papers record as a research reference to investigate, not as evidence of unverified technical claims or a product release.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
