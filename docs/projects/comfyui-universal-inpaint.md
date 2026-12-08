---
title: "ComfyUI-Universal-Inpaint"
category: "projects"
date: 2026-12-04
tags: ["comfy-cloud-pricing", "comfyui", "comfyui-development", "comfyui-universal-inpaint", "comfyui_core_updates", "comfyui_desktop", "ecosystem_grants", "product_updates", "project"]
aliases: ["Comfy Cloud", "ComfyUI-Universal-Inpaint"]
---

# ComfyUI-Universal-Inpaint

ComfyUI-Universal-Inpaint is a ComfyUI node pack for editing selected regions of video: removal, redraw and replacement.

**Development line:** project:comfyui-universal-inpaint · thread comfyui-development  
**Last event:** 2026-12-04 · 21 dated since 2023-11-24 · **Researched:** 2026-12-05 · confidence: high

## What it is

ComfyUI-Universal-Inpaint is a custom-node pack for people who edit selected regions of video. It combines a video-mask editor, SIFT anchor alignment, crop compositing, and workflows for removal, prompt-led redraw, and reference-based replacement. The H3 workflows are documented for NVIDIA GPUs with at least 16 GB VRAM and 64 GB system RAM. It installs locally inside ComfyUI. It is not a standalone inpainting model.

## Development line

- **2023-11-24 — ComfyUI Publishes Stable Video Diffusion Workflows.** On 2023-11-24, ComfyUI published first-party Stable Video Diffusion example workflows for image-to-video generation. The examples show where to put the models and how to set frame count, motion, frame rate, and classifier-free guidance.
- **2024-06-12 — ComfyUI Core Adds SD3 Support.** On 2024-06-12, ComfyUI added SD3 support to its core engine in commit 8c4a9be. SD3 workflows can now be built on native engine support.
- **2024-09-16 — ComfyUI Adds SD3 and Flux Inpainting ControlNet Support.** On 2024-09-16, ComfyUI added support for AliMama ControlNet models for SD3 and Flux inpainting in commit f48e390. This widens structurally conditioned inpainting for both model families.
- **2024-10-21 — ComfyUI V1 Introduces a New Interface and Desktop Beta.** On 2024-10-21, ComfyUI introduced its V1 interface and opened closed-beta Desktop packaging. The release adds a bundled Manager, tabs, settings, model and workflow browsers, and help with model downloads. The original interface moves to maintenance only.
- **2024-12-06 — ComfyUI Responds to the Ultralytics Package Compromise.** On 2024-12-06, ComfyUI documented its response to malicious Ultralytics 8.3.41 and 8.3.42 packages, which some custom-node dependency chains pulled in. The project separated the compromised dependency from ComfyUI core. It added Manager warnings and version pinning.
- **2025-07-28 — ComfyUI Adds Day-Zero Wan 2.2 Support.** On 2025-07-28, ComfyUI added native day-zero support for Wan 2.2. It ships official mixture-of-experts text-to-video and image-to-video workflows, with the model files packaged.
- **2025-08-13 — ComfyUI Expands Wan 2.2 Fun InP and Control Workflows.** On 2025-08-13, ComfyUI added Wan 2.2 Fun InP, Control, and LightX2V support. The workflows cover first-and-last-frame generation and structural controls. LoRA acceleration gives faster four-step generation.
- **2025-08-26 — ComfyUI Adds Native Qwen-Image DiffSynth ControlNet Support.** On 2025-08-26, ComfyUI added native Qwen-Image DiffSynth ControlNet support. It extends controllable image generation and documents optional cache-based workflow acceleration.
- **2025-08-27 — ComfyUI Adds Hosted Gemini and Local Qwen-Image Control Paths.** On 2025-08-27, ComfyUI added two separate execution paths. One is Google Gemini 2.5 Flash Image through credit-billed Partner Nodes. The other is local InstantX Qwen-Image Unified ControlNet workflows, which support canny, depth, pose, and soft-edge controls.
- **2025-08-28 — Second Comfy Challenge Expands the Community Workflow Program.** On 2025-08-28, ComfyUI expanded its community showcase and workflow-learning program through the second Comfy Challenge. It was an ecosystem and education milestone, not a core runtime release.
- **2025-09-24 — ComfyUI Adds Wan 2.2 Animate and Qwen Image Editing Workflows.** On 2025-09-24, ComfyUI added native workflows for Wan 2.2 Animate and Qwen-Image-Edit-2509. They support character animation and replacement driven by a performer, and multi-image editing.
- **2025-10-07 — ComfyUI 0.3.63 Makes Subgraphs Publishable.** On 2025-10-07, ComfyUI 0.3.63 made subgraphs publishable as reusable blueprint nodes. It also redesigned selection tooling for graph editing.
- **2025-10-09 — ComfyUI Adds Sora 2 Partner Nodes.** On 2025-10-09, ComfyUI made Sora 2 and Sora 2 Pro available through paid Partner Nodes. They handle text-to-video and image-to-video generation with sound.
- **2025-10-22 — ComfyUI 0.3.66 Improves Subgraph and Template Tooling.** On 2025-10-22, ComfyUI 0.3.66 added a parameter panel for subgraphs. It also redesigned how workflow templates are found and filtered.
- **2025-11-26 — Comfy Cloud Expands Infrastructure and Feature Allowances.** On 2025-11-26, Comfy Cloud announced a move to RTX 6000 Pro infrastructure and support for personal LoRAs. It also described longer Pro runs and unified credits across Cloud GPU execution and Partner Nodes.
- **2025-12-30 — ComfyUI Begins Moving Its Canonical Repository to Comfy-Org.** On 2025-12-30, ComfyUI began moving its canonical GitHub repository from comfyanonymous/ComfyUI to Comfy-Org/ComfyUI. GitHub redirects stay in place. Users should update their Git remotes.
- **2026-01-27 — ComfyUI Adds Day-Zero Z-Image Support.** On 2026-01-27, ComfyUI added day-zero support for the non-distilled Z-Image model. It comes with an official workflow and sampling guidance for that model.
- **2026-02-05 — ComfyUI Ecosystem Announces an Open-Model Grant Initiative.** On 2026-02-05, the ComfyUI ecosystem announced an open-model grant initiative, described as a $1 million program, alongside the Anima launch. It was presented as funding for open model development.
- **2026-03-26 — ComfyUI Introduces Stable Dynamic VRAM Management.** On 2026-03-26, ComfyUI documented Dynamic VRAM as a stable mechanism that reduces memory pressure and out-of-memory failures on supported Nvidia systems. Its guidance says to measure total workflow time, not isolated iteration speed.
- **2026-12-04 — ComfyUI-Universal-Inpaint v0.3.0 released with five video inpaint workflows.** On 2026-12-04 the author announced v0.3.0 of ComfyUI-Universal-Inpaint, a video inpainting node pack for ComfyUI built on MiniMax H3 and MiniMax Remover. The release adds five workflows: object removal via MiniMax Clean Plate, texture and detail redraw from a text prompt, object replacement from a photo reference, aligned anchor-frame import with SIFT alignment, and two-stage replacement. It also adds compositing that keeps pixels outside the mask unchanged. The post lists hardware requirements: 16 GB+ VRAM and 64 GB RAM for the local H3 pipeline with Qwen3-VL 32B.
- **2026-12-04 — ComfyUI-Universal-Inpaint v0.3.0 released with five video inpainting workflows.** The author released v0.3.0 of ComfyUI-Universal-Inpaint, a video inpainting node pack built on MiniMax H3 and MiniMax Remover. It includes five ready-made workflows: object removal via Clean Plate, texture or detail redraw from a text prompt, object replacement from a photo reference, aligned external anchor frame input, and two-stage replacement. The author claims zero-pixel change outside the mask, with harmonic blending and holdout protection for foreground hands. A demo video and hardware requirements (16 GB+ VRAM, 64 GB RAM) are provided.
- **2026-12-04 — other reporting on this date.**
  - The release documents four bundled frame and geometry helpers and names the full showreel as a 68.5-second 1080p60 asset. (2026-12-04) — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases/tag/v0.3.0>
  - The release gives the exact workflow filenames. It says anchor alignment can use affine or similarity SIFT matching, with a resize-only fallback. (2026-12-04) — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases/tag/v0.3.0>

## What changed

The current release line packs five ready-to-run video inpainting workflows around MiniMax H3 and MiniMax Remover. It also adds mask restoration compositing, anchor-frame alignment, and frame-padding helpers.

## How to use this

1. Clone the repository into ComfyUI/custom\_nodes. Run the documented editor-profile setup command against the ComfyUI root.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md>
2. Drop the right JSON workflow onto the ComfyUI canvas. Replace its video placeholder and, where required, its reference-image placeholders.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md>
3. Create and review the mask in the video editor. Describe the masked edit you want. Optionally supply a foreground holdout mask, then queue the workflow.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md>

## Best practices

- Use Clean Plate for plain removal. Use the H3 workflows only for prompt-led, reference-image, anchored, or two-stage replacement.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md>
- Inspect the tracked mask timeline before queuing. Connect a holdout mask wherever foreground objects cross the edited region.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md>
- Clear GPU memory between H3 batches as documented. Plan for the stated 16 GB VRAM and 64 GB RAM.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent practitioner report about this exact custom-node pack qualified for inclusion.
- The public README is a moving main-branch document, so its usage guidance is not pinned to the v0.3.0 release.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint | ComfyUI-Universal-Inpaint repository | 2026-12-05 |
| https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases/tag/v0.3.0 | Release v0.3.0 — 5 Video Inpainting Workflows, Harmonic Multiband & Showreel | 2026-12-05 |
| https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md | ComfyUI Universal Inpaint & Video Mask Editor — English README | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:comfyui-universal-inpaint, thread comfyui-development, 21 dated events 2023-11-24 → 2026-12-04.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.

<!-- live-update:e97268e4286eac4020f732d22b70396cb89082687e2d6a24007d8e817f296849 -->
## 2026-12-04 — ComfyUI-Universal-Inpaint v0.3.0 adds five video workflows

The release adds Clean Plate removal plus MiniMax H3 workflows for text-guided edits, reference-image replacement, anchor alignment, and two-stage replacement.

## 2026-12-04 — ComfyUI-Universal-Inpaint v0.3.0 adds five video workflows

The release packages five video inpainting workflows built on MiniMax H3 and MiniMax Remover. They use mask-restoration compositing and anchor-frame alignment.

### Usage and practices

- Clone the repository into ComfyUI/custom\_nodes. Then run the documented editor-profile setup command against the ComfyUI root. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md)
- Drop the matching bundled JSON workflow onto the ComfyUI canvas. Replace its video placeholder and, when the workflow needs one, its reference-image placeholder. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md)
- Create and inspect the tracked mask, then describe the masked edit you want. Optionally connect a foreground holdout mask, then queue the workflow. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md)
- Use Clean Plate for object removal. Keep the H3 workflows for text-led edits, reference-based replacement, anchored edits, or two-stage geometry changes. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md)
- Check the tracked-mask timeline before queueing. Use holdout\_mask when a foreground object crosses the edited area. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md)
- Plan H3 work around the documented 16 GB VRAM and 64 GB RAM recommendation, and clear VRAM between batches. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/blob/main/README_EN.md)

### Additional evidence

- 2026-12-04: The release names the five bundled workflow files. They are Clean Plate removal, text-guided H3 inpainting, reference-photo H3 replacement, SIFT-aligned anchor inpainting, and a two-stage clean-plate-plus-H3 replacement. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases/tag/v0.3.0)
- 2026-12-04: The release also adds four frame and geometry helpers. It identifies the full showreel as a 68.5-second 1080p60 asset with eight examples. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases/tag/v0.3.0)

### Subsequent developments

- 2026-11-17: v0.1.0 public alpha introduced the video mask editor, SAM3 and optical-flow masking routes, five portable workflows, and Windows/Linux setup guidance. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases)
- 2026-11-17: v0.1.1 revised the mask-editor layout. The explicit Calculate frame, inspect, and Track video sequence stayed. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases)
- 2026-11-17: v0.1.2 fixed SAM3 undo and redo, so an unchanged source, seed frame, and object rectangle keep the approved seed. Completed tracking still needs recalculation before H3. [Source](https://github.com/jimmorisedu-boop/ComfyUI-Universal-Inpaint/releases)

### Limits and open questions

- No independent practitioner report about this exact custom-node pack qualified for inclusion.
- The English README is a moving main-branch document. Its operating guidance is therefore not a release-pinned v0.3.0 manual.


<!-- Retained base: 4c41904a0d1a1bd7167c8a94659f35de6843eadf; article blob: 5afe87456fcf82978600d46cbb931b2a2b2cb6f6 -->
