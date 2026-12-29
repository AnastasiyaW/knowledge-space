---
title: Stable Diffusion 3
category: projects
date: 2024-02-22
tags: [project, stable-diffusion-3]
aliases: ["Stable Diffusion 3", "Stable Diffusion 3 Medium"]
---

# Stable Diffusion 3

**Development line:** `project:stable-diffusion-3` · thread `stable-diffusion-3`  
**Last event:** 2024-02-22 · 1 dated since 2024-02-22 · **Researched:** 2026-09-04 · confidence: high

## What it is

Stable Diffusion 3 is a family of MMDiT text-to-image models from Stability AI for ComfyUI, Diffusers and API. Capabilities: text-to-image generation, complex compositions, typography, image-to-image through supporting pipelines. SD3 Medium is a 2B-parameter, gated model; organisations with commercial use and annual revenue above $1M need an Enterprise licence. Verdict: SD3 Medium is available, but Stability AI itself acknowledged that the first open release of the series did not meet expectations and released SD 3.5 as a replacement line.

## Development line

- **2024-02-22 — Stability AI announced Stable Diffusion 3.** A line of 0.8B–8B models with a diffusion transformer and flow matching was announced.

## What changed

2024-02-22 — Stability AI opened an early-preview waitlist for Stable Diffusion 3: a line of 0.8B–8B models with a diffusion transformer and flow matching was announced. 2024-06-03 — the saved link leads to an unavailable Reddit short link; a verifiable model change cannot be established from it. 2024-06-12 — the open weights of Stable Diffusion 3 Medium, a 2B-parameter model, were released. 2024-10-22 — Stable Diffusion 3.5 Large and 3.5 Large Turbo were released; the company explicitly stated that the June SD3 Medium did not meet its expectations. 2024-10-29 — Stable Diffusion 3.5 Medium was added to the line.

## How to use this

From 2024-02-22, practitioners should treat Stable Diffusion 3 as an officially announced project and follow its official news and project pages for verified updates.

1. Create a Hugging Face account, accept the access terms for the gated repository, and download the SD3 Medium weights or a compatible Diffusers version.
  — <https://huggingface.co/stabilityai/stable-diffusion-3-medium>
2. For local runs in ComfyUI, use the attached official workflows; if the weights are delivered separately, put all three text encoders alongside the model.
  — <https://huggingface.co/stabilityai/stable-diffusion-3-medium>
3. For Python, update Diffusers, load StableDiffusion3Pipeline from the stable-diffusion-3-medium-diffusers repository and move the pipeline to CUDA.
  — <https://huggingface.co/stabilityai/stable-diffusion-3-medium>
4. Before commercial deployment, check the organisation's revenue: commercial use above $1M per year requires an Enterprise License.
  — <https://stability.ai/license>

## Best practices

- For repeatable results, pass a torch.Generator with a fixed seed; Diffusers uses it for deterministic latent sampling.
  — <https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion_3>
- Do not mix weight packages: the variant without T5XXL requires separate encoders, and the FP8 variant of T5XXL is a trade-off between quality and resource use.
  — <https://huggingface.co/stabilityai/stable-diffusion-3-medium>
- For a new project, compare SD3 Medium with SD 3.5: SD 3.5 was released after the shortcomings of the first open SD3 release were acknowledged.
  — <https://stability.ai/news-updates/introducing-stable-diffusion-3-5>

## Superseded by this

- 2024-10-22: the recommendation to start a new project with SD3 Medium is outdated for most tasks; Stability AI presented SD 3.5 after acknowledging that the June open release did not meet expectations.
- 2024-06-12: SD3's status as preview/waitlist is outdated after the open release of SD3 Medium weights.

## Still unknown

- The Reddit short link from the 2024-06-03 event returned Internal Error, so its original post, author and specific claim are not verified.
- The history combines Stable Diffusion 3 and Stable Diffusion 3 Medium; this is one product line, but Medium is a specific 2B release, not the full set of variants announced in February 2024.

## Sources

| source | title | read |
|---|---|---|
| https://stability.ai/news/stable-diffusion-3 | Stable Diffusion 3 — Stability AI | 2026-09-05 |
| https://www.reddit.com/r/StableDiffusion/s/xBOocPBskt | Reddit short link for the 2024-06-03 item | 2026-09-05 |
| https://stability.ai/news-updates/stable-diffusion-3-medium | Announcing the Open Release of Stable Diffusion 3 Medium | 2026-09-05 |
| https://huggingface.co/stabilityai/stable-diffusion-3-medium | stabilityai/stable-diffusion-3-medium — Hugging Face | 2026-09-05 |
| https://huggingface.co/docs/diffusers/api/pipelines/stable_diffusion/stable_diffusion_3 | Stable Diffusion 3 pipeline — Diffusers documentation | 2026-09-05 |
| https://stability.ai/news-updates/introducing-stable-diffusion-3-5 | Introducing Stable Diffusion 3.5 — Stability AI | 2026-09-05 |
| https://stability.ai/license | Stability AI License | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:stable-diffusion-3`, thread `stable-diffusion-3`, 1 dated events 2024-02-22 → 2024-02-22.
- **Practical note:** From 2024-02-22, practitioners should treat Stable Diffusion 3 as an officially announced project and follow its official news and project pages for verified updates.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
