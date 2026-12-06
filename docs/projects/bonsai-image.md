---
title: Bonsai Image 4B — Bonsai Image development
category: projects
date: 2026-05-29
tags: [bonsai-image, project]
aliases: ["Bonsai Image 4B"]
---

# Bonsai Image 4B — Bonsai Image development

**Development line:** `project:bonsai-image` · thread `bonsai-image`  
**Last event:** 2026-05-29 · 1 dated since 2026-05-29 · **Researched:** 2026-09-05 · confidence: high

## What it is

Bonsai Image 4B is a family of text-to-image diffusion models for local use: Binary 1-bit for minimum size, Ternary for the best quality; the WebGPU variant remains experimental. Limit: the ternary transformer takes 1.21 GB, and the full Apple Silicon payload is 3.88 GB. Verdict: for local generation, start with the ternary low-bit pack, not the FP16 version.

## Development line

- **2026-05-29 — Bonsai Image 4B was surfaced through Hugging Face resources.** On 2026-05-29, a dated record pointed readers to a Hugging Face collection for Bonsai Image and to a WebGPU Space associated with the project. This is treated as a material distribution and evaluation-access event because it identifies concrete public project resources. The links alone do not establish whether a model release, update, or benchmark occurred on that date.

## What changed

2026-05-26 — PrismML released Bonsai Image 4B in two variants: Binary 1-bit and Ternary. 2026-05-29 — the links to the weights collection and the WebGPU demo reflected the model's availability; the primary release specifies the FLUX.2 Klein 4B base, a size of 0.93 GB for Binary and 1.21 GB for the Ternary diffusion transformer, and local Apple Silicon and CUDA paths. 2026-06-01 — the collection gained platform low-bit packs and unpacked FP16 variants; FP16 is meant for compatibility with regular Diffusers, not for saving memory or speeding up.

## How to use this

From 2026-05-29, practitioners can use the linked Hugging Face collection and WebGPU Space as starting points for locating and evaluating Bonsai Image 4B; they should not infer release status, capabilities, or usage guidance from these links alone.

1. Clone Bonsai Image Demo and run the setup for your platform: MLX on macOS, or gemlite/HQQ on Linux or Windows.
  — <https://github.com/PrismML-Eng/Bonsai-image-demo>
2. Load the Ternary variant by default; choose Binary if minimum size matters more than quality.
  — <https://github.com/PrismML-Eng/Bonsai-image-demo>
3. Run the studio through scripts/serve, or send requests to an already running backend through send_request, so that you do not pay the cold start on every image.
  — <https://github.com/PrismML-Eng/Bonsai-image-demo>
4. For an experimental browser run, open the WebGPU demo, load the Ternary model, and set the prompt and parameters; the page asks for a Hugging Face access token.
  — <https://huggingface.co/spaces/webml-community/bonsai-image-webgpu>

## Best practices

- Use Ternary as the default variant: the official demo recommends it for better quality at a moderate increase in size.
  — <https://github.com/PrismML-Eng/Bonsai-image-demo>
- Do not choose unpacked FP16 safetensors for local efficiency: they are meant as a fallback for stock Diffusers and do not keep the advantages of the low-bit pack.
  — <https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked>
- For the browser demo, treat compatibility as unverified outside Apple M4 Max and M5 Max; Chrome/Edge offers an unsafe WebGPU flag only for performance.
  — <https://webml-community-bonsai-image-webgpu.static.hf.space/index.html>

## Superseded by this

- 2026-06-01 — the recommendation to use unpacked FP16 as the main path is outdated: the official cards recommend optimized MLX or gemlite low-bit packs.

## Still unknown

- The primary release is dated 2026-05-26, while the recorded step is 2026-05-29; the exact creation date of the collection and the WebGPU Space is not confirmed in the sources reviewed.

## Sources

| source | title | read |
|---|---|---|
| https://prismml.com/news/bonsai-image-4b | Introducing 1-bit and Ternary Bonsai Image 4B: Image Generation for Local Devices | 2026-09-05 |
| https://huggingface.co/collections/prism-ml/bonsai-image | Bonsai Image - a prism-ml Collection | 2026-09-05 |
| https://huggingface.co/spaces/webml-community/bonsai-image-webgpu | Bonsai Image WebGPU - a Hugging Face Space by webml-community | 2026-09-05 |
| https://webml-community-bonsai-image-webgpu.static.hf.space/index.html | Bonsai image generation WebGPU demo | 2026-09-05 |
| https://huggingface.co/prism-ml/bonsai-image-ternary-4B-mlx-2bit | prism-ml/bonsai-image-ternary-4B-mlx-2bit | 2026-09-05 |
| https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked | Bonsai Image Ternary 4B — Unpacked FP16 Safetensors | 2026-09-05 |
| https://github.com/PrismML-Eng/Bonsai-image-demo | PrismML-Eng/Bonsai-Image-Demo | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:bonsai-image`, thread `bonsai-image`, 1 dated events 2026-05-29 → 2026-05-29.
- **Practical note:** From 2026-05-29, practitioners can use the linked Hugging Face collection and WebGPU Space as starting points for locating and evaluating Bonsai Image 4B; they should not infer release status, capabilities, or usage guidance from these links alone.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
