---
title: "LTX AlphaGen"
category: "projects"
date: 2026-12-17
tags: ["ltx-alphagen", "ltx-alphagen-v2-release", "project"]
aliases: ["LTX AlphaGen"]
---

# LTX AlphaGen

**Development line:** project:ltx-alphagen · thread ltx-alphagen-v2-release  
**Last event:** 2026-12-17 · 1 dated since 2026-12-17 · **Researched:** 2026-12-18 · confidence: medium

## What it is

LTX AlphaGen is a video-matting tool for Foundry Nuke, built on LTX-2.5. It is for compositors who replace manual rotoscoping or green-screen keying.

Abilities:

- Targets specific subjects with a rough SAM mask or keyframe outlines.
- Processes a region on its own with a Crop node.
- Extracts fine edges, including hair, smoke, glass and motion blur, into grayscale alpha channels or pre-multiplied EXR sequences.
- Runs locally and free through ComfyUI, or remotely through AlphaGen Cloud via the LTX API, with no local GPU needed.

Limits and measures: AlphaGen Cloud costs roughly 10 to 20 cents per short HD shot. Local ComfyUI execution needs the LTX-2.5 Alpha-Gen IC-LoRA stack on compatible hardware.

Suited to Nuke compositors who automate rotoscoping in ACEScg pipelines. They can pay per shot in the cloud, or process for free locally in ComfyUI.

## Development line

- **2026-12-17 — LTX AlphaGen v2 released as free Nuke matting node.** On 2026-12-17 the LTX AlphaGen project announced version 2 of its free Nuke node for video matting, based on LTX-2.5. The release adds object targeting with a rough SAM mask or keyframe outlines. It adds a Crop node that processes a region separately. It has two run modes. AlphaGen Cloud runs through the LTX API, with no GPU needed, at about 10-20 cents per short HD shot. AlphaGen Local runs through ComfyUI and is free. The first version ran only locally on Linux and could not target specific objects.
  - English search results covering the Nuke GitHub integration and ComfyUI backend note that the LTX-2.5 matting pipeline relies on specialized Alpha-Gen IC-LoRAs. They say it outputs grayscale alpha channels or pre-multiplied EXR sequences for hair, smoke, glass and motion blur. They also say it supports Foundry Nuke ACEScg compositing pipelines. (2026-12-17) — <https://github.com/petermercell/LTX-AlphaGen-for-Nuke>

## What changed

The first release ran only locally on Linux. It used unguided segmentation with no object targeting.

Version 2 broadened where and how it runs. Rough SAM masks or keyframe outlines now isolate specific subjects. A Crop node processes single regions separately. Execution splits into two modes: AlphaGen Cloud through the LTX API, for runs without a GPU, and AlphaGen Local through ComfyUI.

## How to use this

1. Install the LTX AlphaGen v2 Nuke node integration for Foundry Nuke, and load the source plate. ACEScg workflows are supported.
  — <https://github.com/petermercell/LTX-AlphaGen-for-Nuke>
2. Give a rough SAM mask or keyframe outlines to target a specific object. Optionally insert the Crop node to process a sub-region on its own.
  — <https://vfxassets.com/a/alphagen>
3. Choose AlphaGen Cloud to process through the LTX API without a local GPU. Or choose AlphaGen Local to run the LTX-2.5 Alpha-Gen IC-LoRA through ComfyUI.
  — <https://github.com/petermercell/LTX-AlphaGen-for-Nuke>
4. Pull the grayscale alpha channel or pre-multiplied EXR output into Nuke's node graph to composite.
  — <https://github.com/petermercell/LTX-AlphaGen-for-Nuke>

## Best practices

- Use a rough SAM mask or keyframe outlines to isolate the foreground subject. Skip unguided segmentation in crowded scenes.
  — <https://vfxassets.com/a/alphagen>
- Use the Crop node for localized sub-regions. Do not run full-frame matting when only part of the plate needs extraction.
  — <https://vfxassets.com/a/alphagen>
- Match Nuke's color pipeline, such as ACEScg, when you exchange plates and alpha or EXR outputs with the ComfyUI or LTX API backend.
  — <https://github.com/petermercell/LTX-AlphaGen-for-Nuke>

## Superseded by this

- LTX AlphaGen runs only locally on Linux and cannot target specific objects.
  — <https://vfxassets.com/a/alphagen>

## Still unknown

- Page contents, release tags and exact HTML titles for https://vfxassets.com/a/alphagen, https://github.com/petermercell/LTX-AlphaGen-for-Nuke and https://youtube.com/watch?v=DuHqGLV1dxA could not be inspected. URL fetching was disabled for this task.
- Search results for ltx.io, orcarouter.ai, runcomfy.com, reddit.com, comfy.org and huggingface.co returned grounding redirect URLs. Their exact destination paths and publication dates are not visible, so none can be cited as exact URLs.
- The release date and full feature scope of LTX AlphaGen v1 are not verified, beyond running locally on Linux without object targeting.
- Practitioner feedback, benchmarks and GitHub Issues on v2 are not verified. The community thread URLs were masked behind search redirects.
- Simplified-Chinese search results describe LTX-2.5 Alpha-Gen IC-LoRA parameters in ComfyUI and Nuke, such as LTX-2.5-22B, ComfyUI-LTXVideo, and frame and resolution limits. They lack verifiable non-redirect Chinese page URLs, so the zh-CN source remains a gap.

## Sources

| source | title | read |
|---|---|---|
| https://vfxassets.com/a/alphagen | LTX AlphaGen - vfxassets | 2026-12-18 |
| https://github.com/petermercell/LTX-AlphaGen-for-Nuke | petermercell/LTX-AlphaGen-for-Nuke | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:ltx-alphagen, thread ltx-alphagen-v2-release, 1 dated event, 2026-12-17 → 2026-12-17.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
