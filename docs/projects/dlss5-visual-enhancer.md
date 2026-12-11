---
title: "Dlss5 Visual Enhancer"
category: "projects"
date: 2026-09-11
tags: ["dlss5-visual-enhancer", "project"]
aliases: ["Dlss5 Visual Enhancer"]
---

# Dlss5 Visual Enhancer

Dlss5 Visual Enhancer is a Windows app for upscaling, HDR conversion and frame generation of images and video, for creators with an RTX GPU.

**Development line:** project:dlss5-visual-enhancer · thread dlss5-visual-enhancer  
**Last event:** 2026-09-11 · 2 dated since 2026-09-06 · **Researched:** 2026-12-11 · confidence: medium

## What it is

Dlss5 Visual Enhancer is a Windows desktop app for creators who process images and video. Effects supported by NVIDIA need a compatible RTX GPU.

What it does:

- neural rendering
- upscaling
- HDR conversion
- frame generation
- color controls
- batch processing

Check a preview with a single effect enabled before a full export.

## Development line

- **2026-09-06 — dlss5-visual-enhancer v7.0 released.** Version 7.0 was released on GitHub.
  - The release page dates v7.0 to 2026-09-05. Its scope: RTX Video Super Resolution Upscale for images and video, RTX Video HDR with controls up to 2000 nits, and combined VSR and HDR processing. It also adds 1x to 4x or custom sizing and batch processing. A universal RTX runtime removed the manual DLSS architecture selection. (2026-09-05) — <https://github.com/Merserk/dlss5-visual-enhancer/releases/tag/v7.0>
- **2026-09-11 — Dlss5 Visual Enhancer update.** v8.0 introduced the Neuroframe Engine and one-to-four-pass neural rendering. It also added custom masks, shimmer suppression, and expanded preview and GPU-resident processing paths.

## What changed

v7.0 added these:

- an RTX Video Super Resolution Upscale workflow for images and video
- RTX Video HDR conversion
- flexible output sizing
- batch support
- a universal DLSS Neural Rendering runtime across supported RTX GPUs

## How to use this

1. Download the current release and extract it to a writable folder, keeping the app directory intact. Run Visual Enhancer.exe.
  — <https://github.com/Merserk/dlss5-visual-enhancer/wiki/Getting-Started>
2. Choose Image or Video and add one representative input. Enable one effect and check its preview before adding more processing.
  — <https://github.com/Merserk/dlss5-visual-enhancer/wiki/Getting-Started>
3. Choose export settings and render to the selected destination. Use the default output folder or pick another.
  — <https://github.com/Merserk/dlss5-visual-enhancer/wiki/Getting-Started>

## Best practices

- Start with Automatic GPU selection unless you need a specific adapter. On multi-GPU systems, pick a compatible RTX GPU with enough free memory.
  — <https://github.com/Merserk/dlss5-visual-enhancer/wiki/Settings-Explained>
- Export a JSON preset before updating, then import it into the new installation. Keep finished media and external references separately.
  — <https://github.com/Merserk/dlss5-visual-enhancer/wiki/Getting-Started>

## What practitioners say

- One practitioner kept both v7 and v9. For some material v7 gave better results at average settings, but it was slower. Later versions needed more tuning for each kind of content. (2026-09-21)
  — <https://github.com/Merserk/dlss5-visual-enhancer/discussions/68>

## Superseded by this

- Manual DLSS Architecture selection is obsolete. v7.0 replaced it with a universal DLSS Neural Rendering runtime for supported RTX GPUs.
  — <https://github.com/Merserk/dlss5-visual-enhancer/releases/tag/v7.0>
- Legacy Neural Rendering and DLSS model preset controls are obsolete. v8.0 removed them, and the release says the engine did not apply them.
  — <https://github.com/Merserk/dlss5-visual-enhancer/releases/tag/v8.0>

## Still unknown

- The executed query found no useful Simplified Chinese-language source.
- The current documentation describes later releases, so its installation and settings guidance may differ from v7.0-specific behavior.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Merserk/dlss5-visual-enhancer | GitHub - Merserk/dlss5-visual-enhancer: DLSS 5 Neural Rendering for Images & Video with Frame Generation, RTX Video Super Resolution, HDR, and Color Grading | 2026-12-11 |
| https://github.com/Merserk/dlss5-visual-enhancer/releases/tag/v7.0 | Release DLSS 5 Visual Enhancer v7.0 · Merserk/dlss5-visual-enhancer · GitHub | 2026-12-11 |
| https://github.com/Merserk/dlss5-visual-enhancer/releases/tag/v8.0 | Release DLSS 5 Visual Enhancer v8.0 · Merserk/dlss5-visual-enhancer · GitHub | 2026-12-11 |
| https://github.com/Merserk/dlss5-visual-enhancer/wiki/Getting-Started | Getting Started · Merserk/dlss5-visual-enhancer Wiki · GitHub | 2026-12-11 |
| https://github.com/Merserk/dlss5-visual-enhancer/wiki/Settings-Explained | Settings Explained · Merserk/dlss5-visual-enhancer Wiki · GitHub | 2026-12-11 |
| https://github.com/Merserk/dlss5-visual-enhancer/discussions/68 | . · Merserk/dlss5-visual-enhancer · Discussion \#68 · GitHub | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:dlss5-visual-enhancer, thread dlss5-visual-enhancer, 2 dated events 2026-09-06 → 2026-09-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
