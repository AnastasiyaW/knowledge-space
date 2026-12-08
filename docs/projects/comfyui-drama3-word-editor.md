---
title: "ComfyUI"
category: "projects"
date: 2026-12-04
tags: ["comfy-cloud-pricing", "comfyui", "comfyui-development", "comfyui-drama3-word-editor", "comfyui_core_updates", "comfyui_desktop", "ecosystem_grants", "product_updates", "project"]
aliases: ["Comfy Cloud", "ComfyUI"]
---

# ComfyUI

ComfyUI Drama 3 Word Editor is a ComfyUI extension for editors who replace spoken words in video, with lip-sync.

**Development line:** project:comfyui-drama3-word-editor · thread comfyui-development  
**Last event:** 2026-12-04 · 21 dated since 2023-11-24 · **Researched:** 2026-12-08 · confidence: medium

## What it is

ComfyUI Drama 3 Word Editor is a ComfyUI extension for editors who replace spoken words in video. It does local transcription, word-level selection and Drama 3 speech infill. Lip-sync runs on MiniMax H3 plus SAM 3.1, and there is an audio-only route.

Full lip-sync needs at least 16 GB VRAM and 64 GB RAM. The lighter audio-only route is documented for 8-12 GB VRAM.

Use the audio-only workflow for sound changes. Use the H3 workflow only when mouth motion must be regenerated.

## Development line

- **2023-11-24 — ComfyUI Publishes Stable Video Diffusion Workflows.** On 2023-11-24, ComfyUI published first-party Stable Video Diffusion example workflows for image-to-video generation. The examples documented model placement and controls for frame count, motion, frame rate, and classifier-free guidance.
- **2024-06-12 — ComfyUI Core Adds SD3 Support.** On 2024-06-12, ComfyUI added SD3 support to its core engine in commit 8c4a9be. The change gave the engine native support for building SD3 workflows.
- **2024-09-16 — ComfyUI Adds SD3 and Flux Inpainting ControlNet Support.** On 2024-09-16, ComfyUI added support for AliMama ControlNet models for SD3 and Flux inpainting in commit f48e390. The change widened structurally conditioned inpainting workflows for those model families.
- **2024-10-21 — ComfyUI V1 Introduces a New Interface and Desktop Beta.** On 2024-10-21, ComfyUI introduced its V1 interface and opened closed-beta Desktop packaging. The release added a bundled Manager, tabs, settings, model and workflow browsers, and model-download assistance. The original interface moved onto a maintenance path.
- **2024-12-06 — ComfyUI Responds to the Ultralytics Package Compromise.** On 2024-12-06, ComfyUI documented its response to malicious Ultralytics 8.3.41 and 8.3.42 packages, which some custom-node dependency chains had pulled in. The project separated the compromised dependency from ComfyUI core. It added Manager warnings and version pinning.
- **2025-07-28 — ComfyUI Adds Day-Zero Wan 2.2 Support.** On 2025-07-28, ComfyUI added native day-zero support for Wan 2.2. The release came with official mixture-of-experts text-to-video and image-to-video workflows and packaged model files.
- **2025-08-13 — ComfyUI Expands Wan 2.2 Fun InP and Control Workflows.** On 2025-08-13, ComfyUI added Wan 2.2 Fun InP, Control, and LightX2V support. The workflows allow first-and-last-frame generation and structural controls. They also allow faster four-step generation with LoRA acceleration.
- **2025-08-26 — ComfyUI Adds Native Qwen-Image DiffSynth ControlNet Support.** On 2025-08-26, ComfyUI added native Qwen-Image DiffSynth ControlNet support. The update gives more control over image generation and documents optional cache-based workflow acceleration.
- **2025-08-27 — ComfyUI Adds Hosted Gemini and Local Qwen-Image Control Paths.** On 2025-08-27, ComfyUI added two distinct execution paths. One is Google Gemini 2.5 Flash Image through credit-billed Partner Nodes. The other is local InstantX Qwen-Image Unified ControlNet workflows, which support canny, depth, pose, and soft-edge controls.
- **2025-08-28 — Second Comfy Challenge Expands the Community Workflow Program.** On 2025-08-28, ComfyUI expanded its community showcase and workflow-learning program through the second Comfy Challenge. It was an ecosystem and education milestone, not a core runtime release.
- **2025-09-24 — ComfyUI Adds Wan 2.2 Animate and Qwen Image Editing Workflows.** On 2025-09-24, ComfyUI added native workflows for Wan 2.2 Animate and Qwen-Image-Edit-2509. They cover performer-driven character animation and replacement, and multi-image editing.
- **2025-10-07 — ComfyUI 0.3.63 Makes Subgraphs Publishable.** On 2025-10-07, ComfyUI 0.3.63 made subgraphs publishable as reusable blueprint nodes. The release also redesigned selection tooling for graph editing.
- **2025-10-09 — ComfyUI Adds Sora 2 Partner Nodes.** On 2025-10-09, ComfyUI made Sora 2 and Sora 2 Pro available through paid Partner Nodes. The integration covers text-to-video and image-to-video generation with sound.
- **2025-10-22 — ComfyUI 0.3.66 Improves Subgraph and Template Tooling.** On 2025-10-22, ComfyUI 0.3.66 added a parameter panel for subgraphs. The release also redesigned workflow-template discovery and filtering.
- **2025-11-26 — Comfy Cloud Expands Infrastructure and Feature Allowances.** On 2025-11-26, Comfy Cloud announced a move to RTX 6000 Pro infrastructure and support for personal LoRAs. It also described longer Pro runs and unified credits across Cloud GPU execution and Partner Nodes.
- **2025-12-30 — ComfyUI Begins Moving Its Canonical Repository to Comfy-Org.** On 2025-12-30, ComfyUI began moving its canonical GitHub repository from comfyanonymous/ComfyUI to Comfy-Org/ComfyUI. GitHub redirects were retained. Users were advised to update their Git remotes.
- **2026-01-27 — ComfyUI Adds Day-Zero Z-Image Support.** On 2026-01-27, ComfyUI added day-zero support for the non-distilled Z-Image model. The release included an official workflow and model-specific sampling guidance.
- **2026-02-05 — ComfyUI Ecosystem Announces an Open-Model Grant Initiative.** On 2026-02-05, the ComfyUI ecosystem announced an open-model grant initiative, described as a $1 million program alongside the Anima launch. It was presented as funding for open model development.
- **2026-03-26 — ComfyUI Introduces Stable Dynamic VRAM Management.** On 2026-03-26, ComfyUI documented Dynamic VRAM as a stable mechanism for reducing memory pressure and out-of-memory failures on supported Nvidia systems. Its guidance says to measure total workflow time, not isolated iteration speed.
- **2026-12-04 — ComfyUI Drama3 Word Editor v0.4.0 adds MiniMax H3 \+ SAM 3.1 lip-sync workflow.** On 2026-12-04 the author announced an update to the ComfyUI Drama3 Word Editor repository and release v0.4.0. After a word edit, the new nodes re-render only the lower face at 24 fps using MiniMax H3 with SAM 3.1. The update also adds an automatic check for Russian bilabial sounds, a legacy fast audio-only workflow, install and model download scripts, and six before/after examples. Local H3 use requires at least 16 GB VRAM and 64 GB RAM.
- **2026-12-04 — ComfyUI Drama3 Word Editor adds lip-sync nodes and releases v0.4.0.** The author announced an update to the ComfyUI Drama3 Word Editor repository and release v0.4.0. The update adds a lip-sync pass using MiniMax H3 with SAM 3.1 that redraws only the lower face region at 24 fps. It adds a Russian bilabial consonant auto-check that re-renders the phrase when the mouth fails to close, and a faster audio-only workflow. The author states that the repo includes new nodes, both workflows, a model download install setup, and six before/after examples. Local H3 use needs at least 16 GB VRAM and 64 GB RAM.
- **2026-12-04 — other reporting on this date.**
  - The v0.4.0 release names the concrete nodes: `Drama3LipSyncVideo` for the H3/SAM 3.1 path and `Drama3SaveVideoWithAudio` for audio-only output. It also includes an API template and six before/after video examples. (2026-12-04) — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor/releases/tag/v0.4.0>
  - The release says bilabial checking and retry cover Russian /m/, /b/, and /p/ sounds. It also says the full lip-sync workflow uses MiniMax H3 with SAM 3.1. (2026-12-04) — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor/releases/tag/v0.4.0>

## What changed

v0.4.0 added `Drama3LipSyncVideo`, a 24-fps lower-face rendering path using MiniMax H3 and SAM 3.1. It also added lip-artifact retry and a separate `Drama3SaveVideoWithAudio` workflow that avoids video re-encoding.

## How to use this

1. Install the extension with the Drama 3 dependency. Install the two H3 extensions and the lip-sync requirements only for the full lip-sync workflow.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>
2. Load `workflow_infill_video.json` for word replacement with lip-sync. Load `workflows/workflow_video_audio_only.json` to keep the original video stream.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>
3. Load a video and transcribe it. Find and replace words in Word Editor, then adjust the selected phrase boundaries in Timeline when needed.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>
4. For lip-sync, set the selected speaker centre coordinates and run Replace. Take the MP4 and FLAC from `output/Drama3_T8/`.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>

## Best practices

- With H3 lip-sync, use a single-speaker shot without abrupt cuts in the phrase being replaced.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>
- Prefer 1.0-3.5 second replacements with a similar syllable count. For an edit inside a longer monologue, use Word context with 1-3 seconds of surrounding context.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>
- For repeated heavy H3 jobs, unload models between jobs. Or restart ComfyUI after one or two heavy clips, so tiled-VAE runs out of memory less often.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor>

## Superseded by this

- Audio-only replacement is no longer the only documented workflow. The release adds an H3/SAM 3.1 lip-sync path for edits that need regenerated mouth motion.
  — <https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor/releases/tag/v0.4.0>

## Still unknown

- The project has no publicly indexed English or Simplified-Chinese search results and no open GitHub issues. Independent practitioner feedback and post-release development evidence were not found.
- The README is mostly in Russian. English-language support coverage, and validation beyond the supplied examples, are not documented.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor | GitHub - jimmorisedu-boop/ComfyUI-Drama3-Word-Editor: ComfyUI Russian/multilingual Word Editor with GigaAM v4 ASR, Drama 3 speech infill, and MiniMax H3 \+ SAM3 lip-sync \(24 fps\) | 2026-12-08 |
| https://github.com/jimmorisedu-boop/ComfyUI-Drama3-Word-Editor/releases/tag/v0.4.0 | Release v0.4.0 — Word Editor \+ MiniMax H3 Lip Sync \(24 fps\) · jimmorisedu-boop/ComfyUI-Drama3-Word-Editor · GitHub | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:comfyui-drama3-word-editor, thread comfyui-development, 21 dated events 2023-11-24 → 2026-12-04.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
