---
title: "Paint a plate (ComfyUI extension): paint-a-plate-comfyui-extension — Paint A Plate Comfyui Extension"
category: "projects"
date: 2026-11-30
tags: ["paint-a-plate", "paint-a-plate-comfyui-extension", "project"]
aliases: ["Paint a plate (ComfyUI extension): paint-a-plate-comfyui-extension"]
---

# Paint a plate \(ComfyUI extension\): paint-a-plate-comfyui-extension — Paint A Plate Comfyui Extension

Paint a plate is a local ComfyUI node pack and web interface for VFX artists. It handles shot-level edits, finishing and export.

**Development line:** project:paint-a-plate · thread paint-a-plate-comfyui-extension  
**Last event:** 2026-11-30 · 5 dated since 2026-10-30 · **Researched:** 2026-12-01 · confidence: high

## What it is

Paint a plate is a local ComfyUI node pack and web interface for VFX artists. It provides object removal, paint-ins, relighting, layered edits, fluid shots, HDR finishing and exportable ComfyUI graphs.

It requires ComfyUI 0.45.3 or newer, ComfyUI-LTXVideo, 79 GB of model storage and at least 16 GB of NVIDIA VRAM. It suits controllable shot-level work. High-resolution plates need substantially more GPU memory.

## Development line

- **2026-10-30 — Paint a plate \(ComfyUI extension\): paint-a-plate-comfyui-extension update.** The initial open-source contest entry was published as a 12-node ComfyUI pack and served web page. It supported first-frame paint-outs, additions, relighting, layers, EXR-aware export and blank-plate fluid shots.
- **2026-11-01 — Paint a plate \(ComfyUI extension\): paint-a-plate-comfyui-extension update.** ainvfx-fluid was retrained only on a published synthetic dataset. The earlier model had used stock clips whose terms did not permit training, so users of the pre-1-November file were told to replace it.
- **2026-11-10 — Paint a plate \(ComfyUI extension\): paint-a-plate-comfyui-extension update.** Paint a plate won Comfy's Open Weights Only category and the VFX Workflow Built with LTX bonus in the Open Source Higgsfield contest.
- **2026-11-30 — Paint a plate 1.12.0 released for ComfyUI.** AInVFX released version 1.12.0 of the open-source Paint a plate extension for ComfyUI. It is a local VFX compositing tool that applies edits from the first frame across a video shot. The update adds multi-layer edits, fluid simulation generation from keyframes, SDR-to-HDR conversion \(ACES2065-1\) and 4K upscaling via SeedVR2 7B. The project earlier won the Open Weights Only category in the Comfy Open Source Higgsfield contest.
- **2026-11-30 — Paint a plate 1.12.0 released for ComfyUI with local VFX compositing.** AInVFX released version 1.12.0 of the open-source Paint a plate extension for ComfyUI. It applies VFX edits from the first frame across a full video shot and runs locally on 16 GB VRAM GPUs. The release adds multi-layer edits, smoke, fire and water simulations from keyframes, SDR-to-HDR conversion \(ACES2065-1\), and 4K upscaling via SeedVR2 7B. The project earlier won the Open Weights Only category of the Comfy Open Source Higgsfield community contest.
- **2026-11-30 — other reporting on this date.**
  - The GitHub release was published on 28 November at 14:01. It identifies v1.12.0 as work accumulated since 1.11.1 and documents cache validation on page load after the required one-time hard reload. (2026-11-28) — <https://github.com/AInVFX/ainvfx-paintaplate/releases/tag/v1.12.0>

## What changed

Paint a plate 1.12.0 brings together work since 1.11.1: layered edits, blank-plate fluid generation with ainvfx-fluid, SDR-to-HDR finishing, SeedVR2 7B upscaling, and exports of compositing layers and per-stage ComfyUI graphs.

## How to use this

1. Install ComfyUI 0.45.3 or newer and ComfyUI-LTXVideo. Use ComfyUI Manager to install AInVFX Paint a plate, then restart ComfyUI.
  — <https://github.com/AInVFX/ainvfx-paintaplate>
2. Accept the terms for the four gated models and create a Hugging Face read token. Then run get\_models.py with the Python used by ComfyUI to download missing model files.
  — <https://github.com/AInVFX/ainvfx-paintaplate>
3. Open the Paint a plate page served by local ComfyUI. Load a plate or EXR sequence, paint a Clean, Paint or Light edit on the first frame, then generate the shot.
  — <https://github.com/AInVFX/ainvfx-paintaplate>
4. Choose the required export stages and enable ComfyUI graph export when the shot needs further node-level adjustment. Fluid, edits and Finish export as ordered workflows.
  — <https://github.com/AInVFX/ainvfx-paintaplate>

## Best practices

- Use ComfyUI Manager for the normal installation path. Install ComfyUI-LTXVideo alongside the extension.
  — <https://github.com/AInVFX/ainvfx-paintaplate>
- After updating to v1.12.0, reload the page once with the browser cache emptied. The browser then begins validating page files against the server.
  — <https://github.com/AInVFX/ainvfx-paintaplate/releases/tag/v1.12.0>
- For a plate above 2K on its long side, plan for a 96 GB GPU. 16 GB is the tested minimum, but it loads model families sequentially and is slower.
  — <https://github.com/AInVFX/ainvfx-paintaplate>
- Inspect and select Matte strategy for paint edits, especially when tracking does not cover enough frames. Changing it reruns only the matte and composite.
  — <https://github.com/AInVFX/ainvfx-paintaplate/releases/tag/v1.12.0>

## Superseded by this

- Do not use the ainvfx-fluid model downloaded before 1 November 2026. Its training material included stock clips whose terms did not permit training; replace it with the synthetic-data retrain.
  — <https://www.ainvfx.com/blog/paint-a-plate-in-action-a-showcase-new-features-and-an-open-dataset-for-ainvfx-fluid/>

## Still unknown

- No qualifying independent post-use practitioner report was found in the reviewed community results.
- No qualifying Simplified Chinese source about Paint a plate was found.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/AInVFX/ainvfx-paintaplate | AInVFX/ainvfx-paintaplate | 2026-12-01 |
| https://github.com/AInVFX/ainvfx-paintaplate/releases/tag/v1.12.0 | Release AInVFX Paint a plate 1.12.0 | 2026-12-01 |
| https://www.ainvfx.com/blog/ai-for-vfx-in-comfyui-paint-a-plate-1-12-and-its-one-hour-deep-dive/ | AI for VFX in ComfyUI: Paint a plate 1.12 and its one-hour deep dive | 2026-12-01 |
| https://www.ainvfx.com/blog/paint-a-plate-in-action-a-showcase-new-features-and-an-open-dataset-for-ainvfx-fluid/ | Paint a plate in action: a showcase, new features and an open dataset for ainvfx-fluid | 2026-12-01 |
| https://www.ainvfx.com/blog/paint-a-plate-wins-open-weights-only-at-open-source-higgsfield-the-comfyui-contest/ | Paint a plate wins Open Weights Only at Open Source Higgsfield, the ComfyUI contest | 2026-12-01 |
| https://www.ainvfx.com/blog/paint-a-plate-open-source-vfx-edits-in-comfyui-our-open-source-higgsfield-entry/ | Paint a plate: open-source VFX edits in ComfyUI, our Open Source Higgsfield entry | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:paint-a-plate, thread paint-a-plate-comfyui-extension, 5 dated events 2026-10-30 → 2026-11-30.
- **Practical note:** The usage and practice sections above include the sourced limits.
- **Confidence:** high. The dated superseded material above identifies what is obsolete.
