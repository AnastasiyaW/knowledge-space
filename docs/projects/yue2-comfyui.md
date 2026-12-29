---
title: "ComfyUI"
category: "projects"
date: 2026-12-17
tags: ["comfy-cloud-pricing", "comfyui", "comfyui-development", "comfyui_core_updates", "comfyui_desktop", "ecosystem_grants", "product_updates", "project", "yue2-comfyui"]
aliases: ["Comfy Cloud", "ComfyUI"]
---

# ComfyUI

YuE2-ComfyUI is a custom node suite for ComfyUI. It lets music creators edit open-source YuE2-3B songs node by node.

**Development line:** project:yue2-comfyui · thread comfyui-development  
**Last event:** 2026-12-17 · 20 dated events since 2023-11-24 · **Researched:** 2026-12-18 · confidence: medium

## What it is

YuE2-ComfyUI is a custom node suite by pytraveler for ComfyUI. It gives music creators interactive symbolic and track-level control over open-source YuE2-3B song generation. Use it instead of black-box one-shot audio generators or ComfyUI's minimal built-in nodes.

- Generates songs with vocals from style prompts and section-tagged lyrics, using YuE2 Generate Song and YuE2 Write Song.
- Edits ABC notation melodies and chords before rendering, with a Piano-Roll Score Editor.
- Modifies finished or imported tracks with YuE2 Edit Track (retake, cut, move, extend), YuE2 Import Audio, and Smart Replace.
- Converts reference audio or MIDI into editable scores for cover workflows, using YuE2 Transcribe / Load MIDI. It also supports LoRA adapters.

It needs dependencies from requirements.txt, such as tiktoken and optional prebuilt llama-cpp-python wheels, installed into ComfyUI's Python environment. It also needs compatible YuE2-3B weights and substantial GPU VRAM for full-precision inference.

It suits ComfyUI users who want inspectable ABC score planning, localized retakes, and word replacement in existing songs. They handle the Python wheel and weight setup by hand.

## Development line

- **2023-11-24 — ComfyUI Publishes Stable Video Diffusion Workflows.** On 2023-11-24, ComfyUI published first-party Stable Video Diffusion example workflows for image-to-video generation. The examples showed model placement and controls for frame count, motion, frame rate, and classifier-free guidance.
- **2024-06-12 — ComfyUI Core Adds SD3 Support.** On 2024-06-12, ComfyUI added SD3 support to its core engine in commit 8c4a9be. This gave the engine native support for building SD3 workflows.
- **2024-09-16 — ComfyUI Adds SD3 and Flux Inpainting ControlNet Support.** On 2024-09-16, ComfyUI added support for AliMama ControlNet models for SD3 and Flux inpainting in commit f48e390. This widened structurally conditioned inpainting for those model families.
- **2024-10-21 — ComfyUI V1 Introduces a New Interface and Desktop Beta.** On 2024-10-21, ComfyUI introduced its V1 interface and opened closed-beta Desktop packaging. The release added a bundled Manager, tabs, settings, model and workflow browsers, and model-download help. The original interface moved to a maintenance path.
- **2024-12-06 — ComfyUI Responds to the Ultralytics Package Compromise.** On 2024-12-06, ComfyUI documented its response to malicious Ultralytics 8.3.41 and 8.3.42 packages. Some custom-node dependency chains pulled them in. The project separated the compromised dependency from ComfyUI core. It added Manager warnings and version pinning.
- **2025-07-28 — ComfyUI Adds Day-Zero Wan 2.2 Support.** On 2025-07-28, ComfyUI added native day-zero support for Wan 2.2. The release shipped official mixture-of-experts text-to-video and image-to-video workflows, with model files packaged.
- **2025-08-13 — ComfyUI Expands Wan 2.2 Fun InP and Control Workflows.** On 2025-08-13, ComfyUI added Wan 2.2 Fun InP, Control, and LightX2V support. The workflows covered first-and-last-frame generation and structural controls. They also made four-step generation faster with LoRA acceleration.
- **2025-08-26 — ComfyUI Adds Native Qwen-Image DiffSynth ControlNet Support.** On 2025-08-26, ComfyUI added native Qwen-Image DiffSynth ControlNet support. The update widened controllable image generation. It also documented optional cache-based workflow acceleration.
- **2025-08-27 — ComfyUI Adds Hosted Gemini and Local Qwen-Image Control Paths.** On 2025-08-27, ComfyUI added two separate execution paths. One is Google Gemini 2.5 Flash Image through credit-billed Partner Nodes. The other is local InstantX Qwen-Image Unified ControlNet workflows. The local workflows supported canny, depth, pose, and soft-edge controls.
- **2025-08-28 — Second Comfy Challenge Expands the Community Workflow Program.** On 2025-08-28, ComfyUI expanded its community showcase and workflow-learning program with the second Comfy Challenge. This was an ecosystem and education milestone, not a core runtime release.
- **2025-09-24 — ComfyUI Adds Wan 2.2 Animate and Qwen Image Editing Workflows.** On 2025-09-24, ComfyUI added native workflows for Wan 2.2 Animate and Qwen-Image-Edit-2509. They supported performer-driven character animation and replacement, and multi-image editing.
- **2025-10-07 — ComfyUI 0.3.63 Makes Subgraphs Publishable.** On 2025-10-07, ComfyUI 0.3.63 made subgraphs publishable as reusable blueprint nodes. The release also redesigned selection tools for graph editing.
- **2025-10-09 — ComfyUI Adds Sora 2 Partner Nodes.** On 2025-10-09, ComfyUI made Sora 2 and Sora 2 Pro available through paid Partner Nodes. The integration covered text-to-video and image-to-video generation with sound.
- **2025-10-22 — ComfyUI 0.3.66 Improves Subgraph and Template Tooling.** On 2025-10-22, ComfyUI 0.3.66 added a parameter panel for subgraphs. The release also redesigned workflow-template discovery and filtering.
- **2025-11-26 — Comfy Cloud Expands Infrastructure and Feature Allowances.** On 2025-11-26, Comfy Cloud announced a move to RTX 6000 Pro infrastructure and support for personal LoRAs. It also described longer Pro runs and unified credits across Cloud GPU execution and Partner Nodes.
- **2025-12-30 — ComfyUI Begins Moving Its Canonical Repository to Comfy-Org.** On 2025-12-30, ComfyUI began moving its canonical GitHub repository from comfyanonymous/ComfyUI to Comfy-Org/ComfyUI. GitHub kept redirects in place. Users were advised to update their Git remotes.
- **2026-01-27 — ComfyUI Adds Day-Zero Z-Image Support.** On 2026-01-27, ComfyUI added day-zero support for the non-distilled Z-Image model. The release included an official workflow and sampling guidance for the model.
- **2026-02-05 — ComfyUI Ecosystem Announces an Open-Model Grant Initiative.** On 2026-02-05, the ComfyUI ecosystem announced an open-model grant initiative. It was described as a $1 million program, announced alongside the Anima launch. It was presented as funding for open model development.
- **2026-03-26 — ComfyUI Introduces Stable Dynamic VRAM Management.** On 2026-03-26, ComfyUI documented Dynamic VRAM as a stable way to reduce memory pressure and out-of-memory failures on supported Nvidia systems. The guidance said to measure total workflow time, not isolated iteration speed.
- **2026-12-17 — YuE2-ComfyUI v0.22.0 released with audio import, Smart Replace, and workflow #13.** YuE2-ComfyUI v0.22.0 was released. It adds YuE2 Import Audio for editing existing songs in ComfyUI, supporting 28-layer YuE2-3B models. It adds Smart Replace to regenerate single words while keeping vocals and sound. It adds workflow #13, which recognizes lyrics, notes, chords, and rhythm automatically before track editing. It also fixes bar selection during Retake.

## What changed

YuE2-ComfyUI grew from core YuE2-3B text-to-song nodes into an interactive symbolic and audio editing suite. Song generation and local lyric writing came first. Then it added a Piano-Roll Score Editor for ABC notation melodies and chords, LoRA loading, and audio and MIDI transcription for cover workflows. It also added track-level retake, cut, move, and extend nodes. Later updates brought existing-song import for 28-layer YuE2-3B models, word-level Smart Replace, and automatic recognition of lyrics, notes, chords, and rhythm before track editing. They also fixed bar selection during retakes.

## How to use this

1. Clone https://github.com/pytraveler/YuE2-ComfyUI.git into ComfyUI/custom_nodes. Install dependencies from requirements.txt, including tiktoken and optional prebuilt wheels such as llama-cpp-python, using ComfyUI's embedded Python executable.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
2. Download compatible YuE2-3B model weights into the ComfyUI models directory. Restart ComfyUI so the YuE2 nodes load.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
3. Draft section-tagged lyrics with YuE2 Write Song, or transcribe a reference audio or MIDI input with YuE2 Transcribe / Load MIDI.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
4. Inspect and adjust the ABC notation melody and chords in the Piano-Roll Score Editor. Apply any LoRA adapters, then run YuE2 Generate Song.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
5. Refine generated songs with YuE2 Edit Track to retake, cut, move, or extend segments. You do not need a full regeneration.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
6. To edit existing songs, use YuE2 Import Audio with 28-layer YuE2-3B models. Apply Smart Replace to regenerate single words. Or load workflow #13 for automatic recognition of lyrics, notes, chords, and rhythm, then edit the track.
  — <https://github.com/pytraveler/YuE2-ComfyUI/releases/tag/v0.22.0>

## Best practices

- Install Python dependencies such as tiktoken and optional prebuilt llama-cpp-python wheels from requirements.txt into ComfyUI's embedded Python environment. Do not use a global interpreter.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
- Inspect and change the melody and chords in the Piano-Roll Score Editor before rendering audio. Use YuE2 Edit Track (retake, cut, move, extend) for local fixes, not a full regeneration.
  — <https://github.com/pytraveler/YuE2-ComfyUI>
- Structure lyrics with explicit section tags such as [Verse], [Chorus], [Bridge], and [Outro] in YuE2 Write Song, before running YuE2 Generate Song.
  — <https://github.com/pytraveler/YuE2-ComfyUI>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Exact commit-by-commit release notes, asset lists, and prior version dates for v0.22.0 and earlier releases on github.com/pytraveler/YuE2-ComfyUI/releases. I could not check them directly. I only had web search snippets, with no page fetches.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/pytraveler/YuE2-ComfyUI/releases/tag/v0.22.0 | Release v0.22.0 · pytraveler/YuE2-ComfyUI | 2026-12-18 |
| https://github.com/pytraveler/YuE2-ComfyUI | pytraveler/YuE2-ComfyUI | 2026-12-18 |
| https://github.com/pytraveler/YuE2-ComfyUI/releases | pytraveler/YuE2-ComfyUI Releases page on GitHub | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:yue2-comfyui, thread comfyui-development, 20 dated events from 2023-11-24 to 2026-12-17.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
