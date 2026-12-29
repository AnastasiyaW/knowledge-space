---
title: "ComfyUI-Nemotron-Image"
category: "projects"
date: 2026-11-28
tags: ["comfy-cloud-pricing", "comfyui", "comfyui-development", "comfyui-nemotron-image", "comfyui_core_updates", "comfyui_desktop", "ecosystem_grants", "product_updates", "project"]
aliases: ["Comfy Cloud", "ComfyUI-Nemotron-Image"]
---

# ComfyUI-Nemotron-Image

ComfyUI-Nemotron-Image is an unofficial ComfyUI custom-node package for users who want to run NVIDIA Nemotron-Labs-Image-30B-A3B locally.

**Development line:** project:comfyui-nemotron-image · thread comfyui-development  
**Last event:** 2026-11-28 · 22 dated since 2023-11-24 · **Researched:** 2026-11-30 · confidence: medium

## What it is

ComfyUI-Nemotron-Image is an unofficial ComfyUI custom-node package for running NVIDIA Nemotron-Labs-Image-30B-A3B locally. It loads the model, generates image-code latents, loads the pixel decoder, and uses ComfyUI VAE Decode. W4A8 weights use 22.7 GB, while bf16 weights use 65.3 GB. The decoder adds 1.24 GB. This is suitable for research and evaluation, not a validated production image workflow.

## Development line

- **2023-11-24 — ComfyUI Publishes Stable Video Diffusion Workflows.** On 2023-11-24, ComfyUI published first-party Stable Video Diffusion workflows for image-to-video generation. They documented model placement and controls for frame count, motion, frame rate, and classifier-free guidance.
- **2024-06-12 — ComfyUI Core Adds SD3 Support.** On 2024-06-12, ComfyUI added SD3 support to its core engine in commit 8c4a9be. This established native engine support for SD3 workflows.
- **2024-09-16 — ComfyUI Adds SD3 and Flux Inpainting ControlNet Support.** On 2024-09-16, ComfyUI added support for AliMama ControlNet models for SD3 and Flux inpainting in commit f48e390. This expanded structurally conditioned inpainting workflows for those model families.
- **2024-10-21 — ComfyUI V1 Introduces a New Interface and Desktop Beta.** On 2024-10-21, ComfyUI introduced its V1 interface and opened closed-beta Desktop packaging. The release added a bundled Manager, tabs, settings, model and workflow browsers, and model-download assistance. The original interface moved to maintenance.
- **2024-12-06 — ComfyUI Responds to the Ultralytics Package Compromise.** On 2024-12-06, ComfyUI documented its response to malicious Ultralytics 8.3.41 and 8.3.42 packages found through some custom-node dependency chains. The project separated the compromised dependency from ComfyUI core and added Manager warnings and version pinning.
- **2025-07-28 — ComfyUI Adds Day-Zero Wan 2.2 Support.** On 2025-07-28, ComfyUI added native day-zero support for Wan 2.2. The release included official mixture-of-experts text-to-video and image-to-video workflows and packaged model files.
- **2025-08-13 — ComfyUI Expands Wan 2.2 Fun InP and Control Workflows.** On 2025-08-13, ComfyUI added Wan 2.2 Fun InP, Control, and LightX2V support. The workflows enabled first-and-last-frame generation, structural controls, and faster four-step generation with LoRA acceleration.
- **2025-08-26 — ComfyUI Adds Native Qwen-Image DiffSynth ControlNet Support.** On 2025-08-26, ComfyUI added native Qwen-Image DiffSynth ControlNet support. The update expanded controllable image generation and documented optional cache-based workflow acceleration.
- **2025-08-27 — ComfyUI Adds Hosted Gemini and Local Qwen-Image Control Paths.** On 2025-08-27, ComfyUI added two separate execution paths: Google Gemini 2.5 Flash Image through credit-billed Partner Nodes, and local InstantX Qwen-Image Unified ControlNet workflows. The local workflows supported canny, depth, pose, and soft-edge controls.
- **2025-08-28 — Second Comfy Challenge Expands the Community Workflow Program.** On 2025-08-28, ComfyUI expanded its community showcase and workflow-learning program through the second Comfy Challenge. This was an ecosystem and education milestone, not a core runtime release.
- **2025-09-24 — ComfyUI Adds Wan 2.2 Animate and Qwen Image Editing Workflows.** On 2025-09-24, ComfyUI added native workflows for Wan 2.2 Animate and Qwen-Image-Edit-2509. They supported performer-driven character animation and replacement, plus multi-image editing.
- **2025-10-07 — ComfyUI 0.3.63 Makes Subgraphs Publishable.** On 2025-10-07, ComfyUI 0.3.63 made subgraphs publishable as reusable blueprint nodes. The release also redesigned selection tools for graph editing.
- **2025-10-09 — ComfyUI Adds Sora 2 Partner Nodes.** On 2025-10-09, ComfyUI made Sora 2 and Sora 2 Pro available through paid Partner Nodes. The integration supported text-to-video and image-to-video generation with sound.
- **2025-10-22 — ComfyUI 0.3.66 Improves Subgraph and Template Tooling.** On 2025-10-22, ComfyUI 0.3.66 added a parameter panel for subgraphs. It also redesigned workflow-template discovery and filtering.
- **2025-11-26 — Comfy Cloud Expands Infrastructure and Feature Allowances.** On 2025-11-26, Comfy Cloud announced a move to RTX 6000 Pro infrastructure and support for personal LoRAs. It also described longer Pro runs and unified credits across Cloud GPU execution and Partner Nodes.
- **2025-12-30 — ComfyUI Begins Moving Its Canonical Repository to Comfy-Org.** On 2025-12-30, ComfyUI began moving its canonical GitHub repository from comfyanonymous/ComfyUI to Comfy-Org/ComfyUI. GitHub redirects remained, and users were advised to update their Git remotes.
- **2026-01-27 — ComfyUI Adds Day-Zero Z-Image Support.** On 2026-01-27, ComfyUI added day-zero support for the non-distilled Z-Image model. The release included an official workflow and model-specific sampling guidance.
- **2026-02-05 — ComfyUI Ecosystem Announces an Open-Model Grant Initiative.** On 2026-02-05, the ComfyUI ecosystem announced an open-model grant initiative described as a $1 million program alongside the Anima launch. It was presented as funding for open model development.
- **2026-03-26 — ComfyUI Introduces Stable Dynamic VRAM Management.** On 2026-03-26, ComfyUI documented Dynamic VRAM as a stable way to reduce memory pressure and out-of-memory failures on supported Nvidia systems. Its guidance said to measure total workflow time, not isolated iteration speed.
- **2026-11-24 — NVIDIA releases Nemotron-Labs-Image-30B-A3B.** NVIDIA released the underlying Nemotron-Labs-Image-30B-A3B image generator and bundled visual tokenizer. The initial official release did not include the broader VisualCreation harness or VisionCode models.
- **2026-11-28 — Unofficial ComfyUI nodes released for NVIDIA Nemotron autoregressive image generator.** On 2026-11-28, an unofficial set of ComfyUI custom nodes for NVIDIA's autoregressive image generator was published as a research preview. The package has three nodes: model loading, generation with a decoder loader, and standard VAE Decode. It includes a live preview during generation. Quantized files range from 22.7 GB (W4A8) to 65.3 GB (bf16). The author reports benchmarks on an RTX 4090 and lower-VRAM runs. The author also notes weak output quality, including distortions, text problems, and anatomy issues.
- **2026-11-28 — Unofficial ComfyUI nodes released for NVIDIA Nemotron autoregressive image generator.** An independent developer released experimental ComfyUI custom nodes for NVIDIA's autoregressive image generator, including model loading, generation, and decoder loader nodes. Quantized files range from 22.7 GB (W4A8) to 65.3 GB (bf16). The author reports benchmark timings on an RTX 4090 and notes weak output quality, with distortions and anatomy issues. The nodes are released as a research preview for experimentation.
- **2026-11-28 — Additional details.**
  - The integration targets the exact NVIDIA Nemotron-Labs-Image-30B-A3B model, a 30B mixture-of-experts autoregressive model with 3B active parameters per token. The converted package also requires a separate 1.24 GB pixel decoder. (2026-11-28) — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>
  - The available converted files include W4A8, W4A8 with int8 dense layers, W6A8, int8, and bf16. The project documentation says the weights remain subject to NVIDIA's research-and-evaluation license. (2026-11-28) — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>

## What changed

This is an unofficial ComfyUI integration for NVIDIA Nemotron-Labs-Image-30B-A3B. It provides native model-loading, generation, decoder-loading, and standard VAE-decode nodes. The converted weights also offer several quantization choices for constrained VRAM.

## How to use this

1. Clone the custom-node repository into ComfyUI/custom\_nodes, or install its Git URL with ComfyUI Manager. Then restart ComfyUI.
  — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>
2. Download one converted model file to models/diffusion\_models/nemotron-image and the pixel decoder to models/vae/nemotron-image.
  — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>
3. Open the supplied nemotron\_image\_t2i workflow, connect the decoder through VAE Decode, enter a prompt, and run it.
  — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>

## Best practices

- Use image sizes divisible by 16. The supplied guidance recommends 1024×1024, 1184×880, 1248×832, or 880×1184.
  — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>
- Choose W4A8 for 12–24 GB cards. Reserve bf16 for reference comparisons because the documented setup needs roughly 80 GB of system RAM.
  — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>
- Write explicit prompts covering colours, quantities, visible text, shapes, and spatial placement.
  — <https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public material does not independently validate the reported speed or image-quality claims.
- The two reviewed event references have the same subject, date, and public repository. No public evidence establishes that they were separate release actions.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/PedroMarinhoDev/ComfyUI-Nemotron-Image | PedroMarinhoDev/ComfyUI-Nemotron-Image | 2026-11-30 |
| https://huggingface.co/PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI | PedroMarinhoDev/Nemotron-Labs-Image-ComfyUI | 2026-11-30 |
| https://huggingface.co/nvidia/Nemotron-Labs-Image-30B-A3B | nvidia/Nemotron-Labs-Image-30B-A3B | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:comfyui-nemotron-image, thread comfyui-development, 22 dated events 2023-11-24 → 2026-11-28.
- **Usage and limits:** The page includes sourced usage and practice notes, including their stated limits.
- **Confidence:** medium. Nothing is marked obsolete yet.
