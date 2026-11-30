---
title: "Kandinsky"
category: "projects"
date: 2026-11-29
tags: ["feature_update", "kandinsky", "kandinsky-development", "kandinsky-imagesr-2", "project"]
aliases: ["Kandinsky", "Kandinsky 2", "Kandinsky 2.1", "Kandinsky 5.0 T2V Pro"]
---

# Kandinsky

Kandinsky ImageSR 2.0 is an open-weight image super-resolution model for local GPU users who need x2 or x4 enlargement.

**Development line:** project:kandinsky-imagesr-2 · thread kandinsky-development  
**Last event:** 2026-11-29 · 6 dated since 2023-02-13 · **Researched:** 2026-11-29 · confidence: medium

## What it is

Kandinsky ImageSR 2.0 uses one transformer checkpoint for x2 and x4 enlargement.

- 1024-pixel output tiles with overlap blending
- Creativity presets from 0 to 8
- BF16 inference through Diffusers or community ComfyUI nodes

The published H100 result for a 2048×2048 input at x4 is 37.5 seconds for an 8192×8192 output. Use it for controllable generative upscaling when local model weights and tiled processing are acceptable. Vendor and community timings are not portable benchmarks.

## Development line

- **2023-02-13 — Kandinsky feature update recorded.** On 2023-02-13, a Kandinsky-related item was classified as a feature update and linked to GreenNeuralRobots post 1185. No source text or independently described feature is provided, so this entry does not identify a specific capability.
- **2023-07-12 — Kandinsky 2.2 resources were recorded.** On 2023-07-12, Kandinsky was linked to a Habr article, the Kandinsky 2.2 Prior resource on Hugging Face, and the Kandinsky bot. The versioned model resource makes this a material development entry, but it does not establish capabilities absent from the available evidence.
- **2025-11-17 — Kandinsky 5.0 model and video resources were recorded.** On 2025-11-17, the Kandinsky 5.0 T2I Lite Hugging Face repository and a Kandinsky 5.0 Video Pro Diffusers collection were linked. This records versioned-model and video-line development. Capabilities, availability terms, and benchmark results remain unestablished.
- **2026-11-24 — Kandinsky update.** Kandinsky ImageSR 2.0 was released as the image component of the SR 2.0 line and supports x2 and x4 still-image upscaling. A later SR 2.0 video release is a separate model. (found in research)
- **2026-11-29 — Kandinsky ImageSR 2.0 upscaler released.** Sberkandinsky team released Kandinsky ImageSR 2.0, a one-step generative image upscaler with x1 detail restoration, x2/x4 tiled upscaling up to 8K, deterministic output, a creativity slider \(0-8\), and BF16 and GGUF Q8\_0 variants usable in ComfyUI. Community and vendor speed and VRAM figures were reported. Independent benchmarks against Real-ESRGAN or SeedVR2 were not available at the time.
- **2026-11-29 — Kandinsky ImageSR 2.0 open-source generative upscaler released.** Sberbank's Kandinsky team released Kandinsky ImageSR 2.0, a one-step generative image upscaler built on the Kandinsky 5 transformer. The text encoder was replaced by precomputed tables. It supports x1 detail restoration and x2/x4 upscaling up to 8K with 1024 px tiling, is deterministic, and has a 0–8 creativity slider. Released demos, code, and GGUF/BF16 weights are available. ComfyUI support is provided through the manager. The post says independent benchmarks against Real-ESRGAN and SeedVR2 are not yet available.
- **2026-11-29 — other reporting on this date.**
  - The official model card identifies the release as a 5B-parameter Diffusers bundle. A single transformer-weight set serves both x2 and x4 output. (2026-11-24) — <https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0?hardware=t10>
  - The model card specifies calibrated creativity levels 0–8, with level 4 as the default. Unsupported raw one\_step\_t values are not accepted. (2026-11-24) — <https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0?hardware=t10>

## What changed

Kandinsky ImageSR 2.0 is documented as a 5B one-step Diffusers super-resolution pipeline. It uses one checkpoint for x2 and x4 scaling, pre-baked zero-text conditioning, and tiled output assembly.

## How to use this

1. Install a CUDA-compatible PyTorch build. Then install the project pipeline package from the official repository.
  — <https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0?hardware=t10>
2. Load KandinskyImageSRPipeline from the model repository, move it to CUDA, provide an input image, and select upscale\_factor 2 or 4.
  — <https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0?hardware=t10>
3. For ComfyUI, install the community KSR-Unofficial node package. Place the transformer and FLUX.1 VAE in its documented model folders. Then connect Load Image, model loader, VAE, upscale node, and Save Image.
  — <https://github.com/the-aSak/ComfyUI-KSR-Unofficial>

## Best practices

- Use a calibrated creativity preset instead of an arbitrary one\_step\_t value. Level 4 is the documented default.
  — <https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0?hardware=t10>
- Plan large jobs around 1024-pixel output tiles and overlap blending. Increase tile batch size only when available VRAM permits it.
  — <https://github.com/the-aSak/ComfyUI-KSR-Unofficial>
- For faces, one practitioner recommends testing creativity in the 0–4 range before higher settings. Higher values can introduce details absent from the source.
  — <https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/>

## What practitioners say

- One ComfyUI practitioner found that creativity 0 stayed closest to a face source, while creativity 8 could add wrinkles absent from it. Their 16 GB comparison found Kandinsky slower than the tested SeedVR2 workflow at x4. (2026-11-28)
  — <https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/>
- A ComfyUI developer reported that FP8 conversion with torch.compile reduced measured peak VRAM and warm-run time on their RTX 5090. The first run incurred compilation overhead. (2026-11-28)
  — <https://www.reddit.com/r/comfyui/comments/1y6j6lt/kandinsky_imagesr_20_in_comfyui_my_rtx_5090/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The first-party model card does not publish an independent quality comparison with Real-ESRGAN or SeedVR2.
- The official repository page did not expose a reliable publication date in the accessible rendering. The 2026-11-24 release date is corroborated by the dated Chinese community report.
- Community speed, VRAM, and visual-comparison results use individual hardware and workflows. They are not general performance guarantees.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0?hardware=t10 | Kandinsky ImageSR 2.0 · Hugging Face | 2026-11-30 |
| https://github.com/kandinskylab/kandinsky-image-sr | kandinskylab/kandinsky-image-sr | 2026-11-30 |
| https://github.com/the-aSak/ComfyUI-KSR-Unofficial | ComfyUI-KSR-Unofficial | 2026-11-30 |
| https://cm.q258.de5.net/zh/news/2026-11-26-kandinsky-sr-2 | Kandinsky SR 2.0：在 ComfyUI 中放大图像与视频 | 2026-11-30 |
| https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/ | Kandinsky ImageSR 2.0 vs SeedVR2 vs Steppe on a 16 GB card | 2026-11-30 |
| https://www.reddit.com/r/comfyui/comments/1y6j6lt/kandinsky_imagesr_20_in_comfyui_my_rtx_5090/ | Kandinsky ImageSR 2.0 in ComfyUI: my RTX 5090 timings for 4× upscaling with FP8 | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:kandinsky-imagesr-2, thread kandinsky-development, 6 dated events 2023-02-13 → 2026-11-29.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.