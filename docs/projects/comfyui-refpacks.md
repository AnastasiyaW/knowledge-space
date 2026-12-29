---
title: "ComfyUI RefPacks"
category: "projects"
date: 2026-12-01
tags: ["comfy-cloud-pricing", "comfyui", "comfyui-development", "comfyui-refpacks", "comfyui_core_updates", "comfyui_desktop", "ecosystem_grants", "product_updates", "project"]
aliases: ["Comfy Cloud", "ComfyUI RefPacks"]
---

# ComfyUI RefPacks

ComfyUI is a node-based image, video and audio workflow tool for people who need reusable model workflows and reference data.

**Development line:** project:comfyui-refpacks · thread comfyui-development  
**Last event:** 2026-12-01 · 22 dated since 2023-11-24 · **Researched:** 2026-12-02 · confidence: medium

## What it is

ComfyUI RefPacks are custom nodes that save and reload image, video and audio reference data as safetensors assets or complete role-ordered scene bundles. People preparing repeated ComfyUI video shots can reuse compatible encodings instead of running source VAE preparation again.

The roles are Character, Item, Outfit, Location, Motion and Style. The shared package is version 1.0.1. Its Flux 2 and LTXV 0.9.8 adapters are still experimental. This is reference caching, not LoRA training, and a pack does not work across incompatible model encodings.

## Development line

- **2023-11-24 — ComfyUI Publishes Stable Video Diffusion Workflows.** On 2023-11-24, ComfyUI published first-party Stable Video Diffusion example workflows for image-to-video generation. They documented model placement and controls for frame count, motion, frame rate, and classifier-free guidance.
- **2024-06-12 — ComfyUI Core Adds SD3 Support.** On 2024-06-12, ComfyUI added SD3 support to its core engine in commit 8c4a9be. This gave the engine native support for building SD3 workflows.
- **2024-09-16 — ComfyUI Adds SD3 and Flux Inpainting ControlNet Support.** On 2024-09-16, ComfyUI added support for AliMama ControlNet models for SD3 and Flux inpainting in commit f48e390. This expanded structurally conditioned inpainting workflows for those model families.
- **2024-10-21 — ComfyUI V1 Introduces a New Interface and Desktop Beta.** On 2024-10-21, ComfyUI introduced its V1 interface and opened closed-beta Desktop packaging. The release added a bundled Manager, tabs, settings, model and workflow browsers, and model-download assistance. The original interface moved to maintenance.
- **2024-12-06 — ComfyUI Responds to the Ultralytics Package Compromise.** On 2024-12-06, ComfyUI documented its response to malicious Ultralytics 8.3.41 and 8.3.42 packages found through some custom-node dependency chains. The project separated the compromised dependency from ComfyUI core and added Manager warnings and version pinning.
- **2025-07-28 — ComfyUI Adds Day-Zero Wan 2.2 Support.** On 2025-07-28, ComfyUI added native day-zero support for Wan 2.2. The release included official mixture-of-experts text-to-video and image-to-video workflows and packaged model files.
- **2025-08-13 — ComfyUI Expands Wan 2.2 Fun InP and Control Workflows.** On 2025-08-13, ComfyUI added Wan 2.2 Fun InP, Control, and LightX2V support. The workflows enabled first-and-last-frame generation, structural controls, and faster four-step generation with LoRA acceleration.
- **2025-08-26 — ComfyUI Adds Native Qwen-Image DiffSynth ControlNet Support.** On 2025-08-26, ComfyUI added native Qwen-Image DiffSynth ControlNet support. The update expanded controllable image generation and documented optional cache-based workflow acceleration.
- **2025-08-27 — ComfyUI Adds Hosted Gemini and Local Qwen-Image Control Paths.** On 2025-08-27, ComfyUI added two separate execution paths: Google Gemini 2.5 Flash Image through credit-billed Partner Nodes, and local InstantX Qwen-Image Unified ControlNet workflows. The local workflows supported canny, depth, pose, and soft-edge controls.
- **2025-08-28 — Second Comfy Challenge Expands the Community Workflow Program.** On 2025-08-28, ComfyUI expanded its community showcase and workflow-learning program through the second Comfy Challenge. This was an ecosystem and education milestone, not a core runtime release.
- **2025-09-24 — ComfyUI Adds Wan 2.2 Animate and Qwen Image Editing Workflows.** On 2025-09-24, ComfyUI added native workflows for Wan 2.2 Animate and Qwen-Image-Edit-2509. They supported performer-driven character animation and replacement, along with multi-image editing.
- **2025-10-07 — ComfyUI 0.3.63 Makes Subgraphs Publishable.** On 2025-10-07, ComfyUI 0.3.63 made subgraphs publishable as reusable blueprint nodes. The release also redesigned selection tooling for graph editing.
- **2025-10-09 — ComfyUI Adds Sora 2 Partner Nodes.** On 2025-10-09, ComfyUI made Sora 2 and Sora 2 Pro available through paid Partner Nodes. The integration supported text-to-video and image-to-video generation with sound.
- **2025-10-22 — ComfyUI 0.3.66 Improves Subgraph and Template Tooling.** On 2025-10-22, ComfyUI 0.3.66 added a parameter panel for subgraphs. It also redesigned workflow-template discovery and filtering.
- **2025-11-26 — Comfy Cloud Expands Infrastructure and Feature Allowances.** On 2025-11-26, Comfy Cloud announced a move to RTX 6000 Pro infrastructure and support for personal LoRAs. It also described longer Pro runs and unified credits for Cloud GPU execution and Partner Nodes.
- **2025-12-30 — ComfyUI Begins Moving Its Canonical Repository to Comfy-Org.** On 2025-12-30, ComfyUI began moving its canonical GitHub repository from comfyanonymous/ComfyUI to Comfy-Org/ComfyUI. GitHub redirects remained, and users were advised to update their Git remotes.
- **2026-01-27 — ComfyUI Adds Day-Zero Z-Image Support.** On 2026-01-27, ComfyUI added day-zero support for the non-distilled Z-Image model. The release included an official workflow and model-specific sampling guidance.
- **2026-02-05 — ComfyUI Ecosystem Announces an Open-Model Grant Initiative.** On 2026-02-05, the ComfyUI ecosystem announced an open-model grant initiative described as a $1 million program alongside the Anima launch. It was presented as funding for open model development.
- **2026-03-26 — ComfyUI Introduces Stable Dynamic VRAM Management.** On 2026-03-26, ComfyUI documented Dynamic VRAM as a stable way to reduce memory pressure and out-of-memory failures on supported Nvidia systems. Its guidance said to measure total workflow time rather than isolated iteration speed.
- **2026-12-01 — ComfyUI RefPacks and RefCap reference-encoding tools released.** On 2026-12-01, ComfyUI RefPacks were introduced as tools that pre-encode video references into safetensors files with Character, Item, Motion, Outfit, Location and Style roles. RefCap was described as a single-file-per-character alternative. The post states that the tools do not retrain weights and do not use a trigger word.
- **2026-12-01 — ComfyUI RefPacks and RefCap reference caching tools introduced.** On 2026-12-01, ComfyUI RefPacks were described as tools that pre-encode video reference images into safetensors files for reuse without running VAE or text encoding again. RefCap was described as a single-file-per-character alternative with no dependencies. The post states that the tools do not perform training and do not change model weights.
- **2026-12-01 — ComfyUI RefPacks and RefCap reference-encoding tools introduced.** On 2026-12-01, a post on Comfy\_UI describes ComfyUI RefPacks as tools that pre-encode video references into safetensors files for reuse without running VAE and text encoder again. It also describes RefCap, a simpler companion that uses one file per character. The post states that these tools do not train or change weights and produce output matching native reference conditioning when packs are valid.
- **2026-12-01 — other reporting on this date.**
  - The linked RefCap project is specifically for MiniMax H3. It stores one character, object or place per file and documents its first public release with capture, exact replay, view sets, clips, audio, multi-file packs and 16 example workflows. (undated) — <https://github.com/AEmotionStudio/ComfyUI-RefCap>
  - RefPacks is separately documented as version 1.0.1. It stores cached image, video and audio data with role and encoder metadata, while Flux 2 and LTXV 0.9.8 adapters are experimental rather than validated integrations. (undated) — <https://github.com/BExplains/ComfyUI-RefPacks>
  - The RefPacks documentation says complete bundles preserve ordered groups, roles, IDs and cached media. Loading does not convert model families, so a compatible receiving encoder remains required. (undated) — <https://github.com/BExplains/ComfyUI-RefPacks>
  - RefPacks stores cached image, video and audio reference data with metadata, assigns roles, and does not train or modify diffusion weights. (undated) — <https://github.com/BExplains/ComfyUI-RefPacks>

## What changed

The public materials describe two separate projects with similar names. BExplains RefPacks is a shared, model-collection-based format for reference bundles. AEmotionStudio RefCap is a MiniMax H3-specific capture and replay implementation.

Current RefPacks documentation covers individual assets and self-contained scene bundles. RefCap documentation covers H3-native reference replay, view sets, clips, audio and multi-RefCap packs.

## How to use this

1. Install the shared package with ComfyUI-Manager or Comfy CLI, or clone it into ComfyUI/custom\_nodes. Restart ComfyUI and refresh the browser.
  — <https://github.com/BExplains/ComfyUI-RefPacks>
2. Prepare a reference with the matching model collection. Connect its output to Save RefPack, name it and queue the workflow. The individual asset is stored in ComfyUI/models/refpacks/.
  — <https://github.com/BExplains/ComfyUI-RefPacks>
3. Load an individual pack and add a role. Connect the assembled references to the matching receiving encoder. Save the final chain as a bundle when the same scene setup will recur.
  — <https://github.com/BExplains/ComfyUI-RefPacks>
4. For MiniMax H3 RefCap, install the RefCap node package, capture the source photos once, then select the saved RefCap in the Replay workflow.
  — <https://github.com/AEmotionStudio/ComfyUI-RefCap>

## Best practices

- Keep the source media. Saved tensors do not make an asset compatible with another model family or restore detail discarded during preparation.
  — <https://github.com/BExplains/ComfyUI-RefPacks>
- Leave overwrite disabled unless replacement is intentional. Use the bundle loader rather than the individual-pack loader for saved scene files.
  — <https://github.com/BExplains/ComfyUI-RefPacks>
- For H3 RefCap, stay within the native reference-node limits of nine images, three clips and three audio references.
  — <https://github.com/AEmotionStudio/ComfyUI-RefCap>

## What practitioners say

- One practitioner reports that H3 RefPacks make prompt formatting easier and can bundle character, voice and outfit data. Another says native reference inputs are preferable when their limits are enough, because extra reference mechanisms can reduce reliability or quality. (2026-12-01)
  — <https://www.reddit.com/r/comfyui/comments/1y8nquy/has_anyone_else_tried_out_h3_refpacks_yet/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The reviewed labels combine BExplains RefPacks and AEmotionStudio RefCap, but public documentation identifies them as separate projects with different formats and scopes.
- The public repository pages inspected do not provide a reliable publication date for the cited release descriptions.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/BExplains/ComfyUI-RefPacks | BExplains RefPacks | 2026-12-02 |
| https://github.com/AEmotionStudio/ComfyUI-RefCap | ComfyUI-RefCap | 2026-12-02 |
| https://www.reddit.com/r/comfyui/comments/1y8nquy/has_anyone_else_tried_out_h3_refpacks_yet/ | Has anyone else tried out H3 refpacks yet? | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:comfyui-refpacks, thread comfyui-development, 22 dated events 2023-11-24 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
