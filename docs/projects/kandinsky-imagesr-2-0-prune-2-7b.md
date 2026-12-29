---
title: "Kandinsky-ImageSR-2.0-Prune-2.7B"
category: "projects"
date: 2026-11-30
tags: ["feature_update", "kandinsky", "kandinsky-development", "kandinsky-imagesr-2-0-prune-2-7b", "project"]
aliases: ["Kandinsky 2", "Kandinsky 2.1", "Kandinsky 5.0 T2V Pro", "Kandinsky-ImageSR-2.0-Prune-2.7B"]
---

# Kandinsky-ImageSR-2.0-Prune-2.7B

The Kandinsky materials recorded here include a local image-enhancement derivative for pixel-space upscaling and practitioners who need ×2 or ×4 output.

**Development line:** project:kandinsky-imagesr-2-0-prune-2-7b · thread kandinsky-development  
**Last event:** 2026-11-30 · 7 dated since 2023-02-13 · **Researched:** 2026-12-01 · confidence: medium

## What it is

Kandinsky-ImageSR-2.0-Prune-2.7B is a community-maintained, compressed derivative of Kandinsky ImageSR 2.0. It is for local pixel-space enhancement and ×2/×4 upscaling.

It provides:

- ×1 enhancement.
- ×2 and ×4 upscaling.
- PyTorch and Apple MLX ComfyUI nodes.
- An optional int8 transformer.

The model needs the FLUX.1 VAE and custom nodes. Its pruned tensor shapes do not work with loaders for the official checkpoint. The full transformer file is 4.26 GB. The int8 file is 2.17 GB. Use it when the smaller model footprint matters more than matching the official model’s exact output.

## Development line

- **2023-02-13 — Kandinsky feature update.** A Kandinsky-related item was classified as a feature update and linked to GreenNeuralRobots post 1185. No source text or independently described feature is available, so this entry does not assign a specific capability.
- **2023-07-12 — Kandinsky 2.2 resources.** Kandinsky was linked to a Habr article, the Kandinsky 2.2 Prior resource on Hugging Face, and the Kandinsky bot. The versioned model resource makes this a material development entry. It does not establish capabilities beyond the available evidence.
- **2025-11-17 — Kandinsky 5.0 model and video resources.** The Kandinsky 5.0 T2I Lite Hugging Face repository and a Kandinsky 5.0 Video Pro Diffusers collection were linked. This is a material versioned-model and video-line development entry. Capabilities, availability terms, and benchmark results remain unknown.
- **2026-11-28 — Kandinsky update.** Kandinsky ImageSR 2.0, the official base model for this derivative, was released with native-resolution enhancement, ×2/×4 upscaling, and a BF16 transformer bundle.
- **2026-11-30 — Kandinsky-ImageSR-2.0-Prune-2.7B pruned upscaler released.** A pruned 2.7B version of the Kandinsky-ImageSR-2.0 upscaler was announced. Weights shrink from 8.01 GB to 4.45 GB \(about 44% smaller\). The transformer runs 32% faster, and images render 16% faster. Reported quality at x2 and x4 stays within 0.3 dB. The model was pruned by removing 8 of 20 attention heads and half the feed-forward neurons in each of 50 blocks. It was then distilled for about five hours on one H200 using 11.5k fragments. Separate ComfyUI nodes are needed for PyTorch and Apple MLX, with ready workflows in the Hugging Face repo.
- **2026-11-30 — Kandinsky-ImageSR-2.0-Prune-2.7B pruned upscaler released.** A pruned 2.7B version of the Kandinsky-ImageSR-2.0 upscaler was released. Weights shrink to 4.45 GB from 8.01 GB \(about 44% smaller\). The transformer runs 32% faster, and images generate 16% faster. Quality at x2 and x4 stays within 0.3 dB. The model was pruned by removing attention heads and feed-forward neurons, then recovered through distillation \(about five hours on one H200\). The Hugging Face repo provides ComfyUI nodes for PyTorch and Apple MLX.
- **2026-11-30 — Pruned 2.7B Kandinsky ImageSR 2.0 upscaler released under MIT license.** A community developer released a pruned and distilled version of the Kandinsky ImageSR 2.0 one-step diffusion upscaler under MIT license. The transformer’s VRAM use drops from 8.01 GB to 4.45 GB \(about 44%\). Inference is about 32% faster on H200, and ComfyUI nodes and workflows for PyTorch and Apple MLX are included. The model was recovered by distillation from the original on 28,572 tiles.
- **2026-11-30 — additional details on this date.**
  - The release documentation identifies the package as a derivative with 12 of 20 attention heads and feed-forward width reduced to 5,120 in each of 50 blocks. It also documents a 4.26 GB full transformer file and a 2.17 GB int8 alternative. (2026-12-01) — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
  - The released ComfyUI workflow supports ×1, ×2, and ×4. It uses a separate FLUX.1 \`ae.safetensors\` VAE and requires custom PyTorch or MLX nodes because the pruned blocks have shapes that official-model loaders cannot accept. (2026-12-01) — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
  - The project card states that this is an MIT-licensed derivative of Kandinsky ImageSR 2.0. The required FLUX.1 VAE remains an Apache-2.0 component and is not redistributed in this repository. (2026-12-01) — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)

## What changed

The documented release is a narrower, distilled derivative, not a replacement for the official checkpoint. Each of 50 blocks keeps 12 of 20 attention heads and half of the feed-forward width. The original FLUX.1 VAE remains external and unchanged.

## How to use this

1. Download the pruned transformer and the FLUX.1 \`ae.safetensors\` VAE. Put them in ComfyUI’s diffusion-model and VAE folders. — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
2. Install the matching custom node set for PyTorch or Apple MLX. Restart ComfyUI and load the supplied workflow. — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
3. Choose ×1, ×2, or ×4. Begin with creativity 4, and lower it when preserving the input matters more than adding texture. — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)

## Best practices

- Use the official model when exact output matching matters. The pruned model can synthesize different fine texture in barely resolved regions. — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
- Use the int8 file only with a recent ComfyUI installation for its intended speed benefit. On unsupported hardware, it keeps the memory benefit but may run at full-file speed. — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)
- For ×8, chain a ×4 pass and a ×2 pass. There is no native ×8 mode. — [Hugging Face model card](https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B)

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The compressed model’s performance and quality comparisons are self-reported by the derivative’s maintainer. They were not independently reproduced here.
- The public model card was current when read, but it does not expose a stable publication timestamp for the pruned release.
- No useful Simplified-Chinese source about this exact pruned derivative was found in the executed search.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B | lvladikov/Kandinsky-ImageSR-2.0-Prune-2.7B | 2026-12-01 |
| https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0 | kandinskylab/Kandinsky-ImageSR-2.0 | 2026-12-01 |
| https://www.reddit.com/r/StableDiffusion/comments/1y8gmxr/kandinsky_imagesr_20_pruned_to_27b_and_healed_44/ | Kandinsky ImageSR 2.0, pruned to 2.7B and healed | 2026-12-01 |
| https://github.com/kandinskylab/kandinsky-image-sr/blob/main/README.md | Kandinsky ImageSR 2.0 README | 2026-12-01 |
| https://www.reddit.com/r/StableDiffusion/comments/1y6ic85/kandinsky_imagesr_20_vs_seedvr2_vs_steppe_on_a_16/ | Kandinsky ImageSR 2.0 vs SeedVR2 vs Steppe on a 16 GB card | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:kandinsky-imagesr-2-0-prune-2-7b, thread kandinsky-development, 7 dated events 2023-02-13 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.