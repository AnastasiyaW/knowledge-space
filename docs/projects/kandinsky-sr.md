---
title: "Kandinsky SR"
category: "projects"
date: 2026-11-28
tags: ["feature_update", "kandinsky", "kandinsky-development", "kandinsky-sr", "project"]
aliases: ["Kandinsky 2", "Kandinsky 2.1", "Kandinsky 5.0 T2V Pro", "Kandinsky SR"]
---

# Kandinsky SR

Kandinsky SR is a ComfyUI package around Kandinsky ImageSR 2.0 and Kandinsky 6.0 Video SR 2.0 for local image and video enlargement.

**Development line:** project:kandinsky-sr · thread kandinsky-development  
**Last event:** 2026-11-28 · 6 dated since 2023-02-13 · **Researched:** 2026-11-29 · confidence: medium

## What it is

Kandinsky SR is a ComfyUI package around Kandinsky ImageSR 2.0 and Kandinsky 6.0 Video SR 2.0.

- Image enlargement at ×1, ×2, or ×4.
- Video enlargement at ×2, ×2.25, or ×4.
- BF16 and INT8-ConvRot package weights.

The image and video paths use separate upstream models with different inputs and runtime constraints. Choose Kandinsky SR when a ComfyUI workflow needs these models rather than a general-purpose upscaler.

## Development line

- **2023-02-13 — Kandinsky feature update recorded.** On 2023-02-13, a Kandinsky-related Telegram item was linked to GreenNeuralRobots post 1185. It provides no source text or independently described feature, so it does not establish a specific capability.
- **2023-07-12 — Kandinsky 2.2 resources were recorded.** The 2023-07-12 entry linked Kandinsky to a Habr article, the Kandinsky 2.2 Prior resource on Hugging Face, and the Kandinsky bot. It does not establish capabilities beyond the available evidence.
- **2025-11-17 — Kandinsky 5.0 model and video resources were recorded.** The 2025-11-17 entry linked the Kandinsky 5.0 T2I Lite Hugging Face repository and a Kandinsky 5.0 Video Pro Diffusers collection. Capabilities, availability terms, and benchmark results remain unestablished.
- **2026-11-24 — Kandinsky ImageSR 2.0.** Kandinsky ImageSR 2.0 was released as an image super-resolution model with native-resolution enhancement plus ×2 and ×4 scaling. Its creativity setting ranges from 0 to 8.
- **2026-11-26 — Kandinsky 6.0 Video SR 2.0.** Kandinsky 6.0 Video SR 2.0 was released as a video model with ×2, ×2.25, and ×4 scaling. It changes only the SR-DiT weights and sampler shift from VSR 1.0, while retaining the pipeline, VAE, and latent-upscaler bank.
- **2026-11-28 — Kandinsky SR Image and Video Upscaler Released for ComfyUI.** Kandinsky SR was released with ComfyUI integration for image and video upscaling at x2 and x4, using int8 and bf16 model weights.
  - The package covers two models: Kandinsky ImageSR 2.0 for ×2/×4 images and Kandinsky 6.0 Video SR 2.0 for ×2/×2.25/×4 video. Its downloadable weights are converted single-file safetensors for the native nodes, including INT8-ConvRot variants. (2026-11-26) — <https://huggingface.co/PedroMarinhoDev/Kandinsky-SR-ComfyUI>

## What changed

Kandinsky SR brings two separate upstream super-resolution models into ComfyUI: ImageSR 2.0 for still images and Video SR 2.0 for video. The package includes BF16 and INT8-ConvRot weights.

## How to use this

1. Clone the ComfyUI node package into ComfyUI/custom\_nodes, then download the package safetensors into ComfyUI/models.
   — <https://huggingface.co/PedroMarinhoDev/Kandinsky-SR-ComfyUI>
2. Open the provided image or video workflow and select the matching Kandinsky SR weights.
   — <https://huggingface.co/PedroMarinhoDev/Kandinsky-SR-ComfyUI>
3. For direct Video SR 2.0 inference, use scale 2, 2.25, or 4 and set num\_inference\_steps to 2.
   — <https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers>
4. For ImageSR 2.0, select ×1, ×2, or ×4. Start with the documented default creativity level of 4, then adjust it for the input.
   — <https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0>

## Best practices

- Set Video SR 2.0 to exactly two inference steps. Its checkpoint is distilled for two model evaluations per tile, while the pipeline default is four.
  — <https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers>
- Treat the ImageSR creativity level as a fidelity control. One practitioner recommends 0–4 for real faces because higher values can add facial detail that was not in the source.
  — <https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/>
- Use frame-batch input when retaining source frames above 24 fps matters. The package's video input reduces higher frame rates to 24 fps.
  — <https://huggingface.co/PedroMarinhoDev/Kandinsky-SR-ComfyUI>

## What practitioners say

- One practitioner found ImageSR 2.0 slower than SeedVR2 and Steppe on a 16 GB card, but preferred its added fine detail. They advise lower creativity for real faces to avoid invented wrinkles. (2026-11-27)
  — <https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/>

## Superseded by this

- For Video SR, VSR 1.0 is superseded by VSR 2.0 as the preferred checkpoint. The older pipeline components remain compatible because the changed parts are the SR-DiT weights and sampler shift.
  — <https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers>

## Still unknown

- The package name groups separate image and video upstream models. They are not one interchangeable model or one uniform runtime path.
- No release timestamp was exposed on the package GitHub or Hugging Face pages. The package event is retained at its reviewed date, while the public pages establish its scope.
- The reviewed AGSoft repository is a general ComfyUI utility-node collection and did not provide a verified Kandinsky SR integration detail.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/PedroMarinhoDev/ComfyUI-KandinskySR | PedroMarinhoDev/ComfyUI-KandinskySR | 2026-11-29 |
| https://huggingface.co/PedroMarinhoDev/Kandinsky-SR-ComfyUI | PedroMarinhoDev/Kandinsky-SR-ComfyUI | 2026-11-29 |
| https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0 | kandinskylab/Kandinsky-ImageSR-2.0 | 2026-11-29 |
| https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers | kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers | 2026-11-29 |
| https://cm.q258.de5.net/en/news/2026-11-26-kandinsky-sr-2 | Kandinsky SR 2.0: Image and Video Upscaling in ComfyUI | 2026-11-29 |
| https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/ | Kandinsky ImageSR 2.0 vs SeedVR2 vs Steppe on a 16 GB card | 2026-11-29 |

## Agent brief {#agent-brief}

- **Subject:** project:kandinsky-sr, thread kandinsky-development, 6 dated events 2023-02-13 → 2026-11-28.
- **Practical note:** Usage and practice details, including their limits, are listed above.
- **Confidence:** medium. The supersession information above identifies what is obsolete.

