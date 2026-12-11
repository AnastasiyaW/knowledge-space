---
title: "Banana3 25D Parallax"
category: "projects"
date: 2026-12-10
tags: ["banana3-25d-parallax", "banana3-25d-parallax-release", "project"]
aliases: ["Banana3 25D Parallax"]
---

# Banana3 25D Parallax

Banana3 25D Parallax is an open-source Antigravity skill that turns a still image into a short 2.5D parallax video.

**Development line:** project:banana3-25d-parallax · thread banana3-25d-parallax-release  
**Last event:** 2026-12-10 · 3 dated since 2026-12-10 · **Researched:** 2026-12-11 · confidence: medium

## What it is

Banana3 25D Parallax is an open-source skill for Antigravity users who make short 2.5D animation from a still image. It does five things:

- plans 3–6 depth layers
- extracts transparent RGBA PNGs through Nano Banana 3
- inpaints occluded areas
- renders camera movement
- creates QA assets

It needs Python 3.10\+, FFmpeg and an Agent Skills-compatible runner. It is a workflow around Nano Banana 3 and local rendering, not a standalone video model.

## Development line

- **2026-12-10 — Open-source 2.5D parallax image-to-video skill released.** The skill is built with Nano Banana 3. It turns a static image into a short 60 FPS parallax video with 2.5D depth. It uses transparent layers, so facial features and art style stay consistent. It installs into Antigravity, and its source code is published on GitHub.
- **2026-12-10 — Open-source 2.5D parallax skill released for Nano Banana 3.** On 2026-12-10 an open-source skill was announced that turns a static image into a 60 FPS parallax video with 2.5D depth, using transparent layers. It installs in Antigravity. Source code and usage instructions are on GitHub.
- **2026-12-10 — GitHub tool converts a single image into 3D camera-motion video.** A GitHub project was reported that uses AI to split a static image into 3-6 layers, inpaint hidden areas and assemble a 3D scene. It supports adjustable depth, object motion, and effects such as rain or particles. It renders video at 60 FPS.
- **2026-12-10 — other reporting on this date.**
  - The release documentation specifies adaptive decomposition into 3–6 layers. Output is transparent four-channel PNG, with automatic reconstruction of the occluded background. It is an Antigravity Agent Skill, not a standalone image-to-video model. (2026-12-10) — <https://github.com/maobao-ai/banana3-25d-parallax>
  - The published workflow requires Python 3.10\+ and FFmpeg. It can be installed globally or per workspace. Layer-generation work is queued in batches of no more than three concurrent calls, to reduce throttling risk. (2026-12-10) — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>
  - The project documents a scene configuration with camera, Z-depth, per-layer micro-motion and particle effects. It also documents an alpha-composite QA image and a four-frame video QA sheet. The 60 FPS figure describes the intended encoded output, not an independent quality benchmark. (2026-12-10) — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>

## What changed

The release packages a complete Antigravity workflow. It covers layer planning and extraction, prompt preservation, alpha-composite QA, and configurable depth and motion. Rendering goes through OpenCV and FFmpeg to a 60 FPS H.264 MP4.

## How to use this

1. Install Python 3.10\+ and FFmpeg, then install the listed Python dependencies and put FFmpeg on PATH.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>
2. Clone the skill into Antigravity's global skills directory, or into a workspace-local .agents/skills directory.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>
3. Attach a flat image in Antigravity and ask the skill to turn it into a 2.5D parallax video.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>
4. Review the generated RGBA-layer composite and the video QA frames. Then adjust scene\_config.json for camera, depth, micro-motion or effects before using the MP4.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>

## Best practices

- Let the workflow choose the layer count from the scene structure, so layers are not forced. The documentation lists borders, watermarks, reflections, rain streaks and foreground occlusion as cases to inspect.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>
- Keep layer-generation requests to no more than three concurrent calls. Preserve the generated prompts, so individual layers can be recreated if quota limits interrupt a run.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>
- Treat the composite and the four-frame QA sheets as gates before delivery. This matters most after changing depth, camera motion or atmospheric effects.
  — <https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The repository has no dated release or changelog entry that separates the three same-day entries into distinct implementation changes.
- The repository claims 60 FPS output and zero image redrawing. No independent benchmark or practitioner reproduction was found.
- No qualifying dated community discussion, issue report or practitioner review was found in the researched results.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/maobao-ai/banana3-25d-parallax | maobao-ai/banana3-25d-parallax | 2026-12-11 |
| https://github.com/maobao-ai/banana3-25d-parallax/blob/main/README_en.md | banana3-25d-parallax/README\_en.md at main | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:banana3-25d-parallax, thread banana3-25d-parallax-release, 3 dated events 2026-12-10 → 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
