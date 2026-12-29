---
title: MaskVidExperiments
category: projects
date: 2026-08-23
tags: [maskvid-experiments, maskvidexperiments, project]
aliases: ["MaskVidExperiments"]
---

# MaskVidExperiments

**Development line:** `project:maskvidexperiments` · thread `maskvid-experiments`  
**Last event:** 2026-08-23 · 1 dated since 2026-08-23 · **Researched:** 2026-09-05 · confidence: medium

## What it is

MaskVidExperiments is a set of ComfyUI nodes for those who already have a per-frame object mask and need to inpaint or stylize the object in a video without a jittering crop. — Subject Crop/Uncrop builds a stable crop for the whole clip and pastes the processed object back with feathering. — Mask Cleanup removes short noisy areas of the mask; Mask To Latent Space converts a video mask into VAE geometry; there are separate nodes for audio latents and soft Differential Diffusion. Limit: ComfyUI >=0.15.0 and GPLv3 are declared; this is not a segmenter and not a video model. Verdict: use it for local mask editing of a video that is already annotated, not as a replacement for masks, models or a verified production workflow.

## Development line

- **2026-08-23 — MaskVidExperiments GitHub repository was publicly referenced.** The dated link points to an already existing project, v0.2.0; there is no commit on that date in the reviewed main history.

## What changed

2026-07-28: the initial commit is labelled Initial release. 2026-07-29: MVEx Differential Diffusion (Soft) was added for soft mask edges across denoising steps. 2026-08-04: masks began to be grouped by exact VAE latent boundaries; a node was added that moves the latent mask back onto pixel frames. 2026-08-08: matching to the VAE chunk cycle and GPU reduction with CPU fallback brought mask conversion closer to the video model's geometry. 2026-08-10: Frame Range Mask and Audio Mask To Latent/Debug nodes were added. 2026-08-13: crop_scale=0 became a full-frame passthrough mode for comparison with the crop pipeline. 2026-08-14: the minimum ComfyUI 0.15.0 was fixed, and automatic publication to the Registry on version bump was added. 2026-08-15: latent masks were aligned to the 2x2 token grid of MiniMax H3. 2026-08-17: project metadata was raised from 0.1.0 to 0.2.0; a negative upscale_megapixels allowed downscaling. 2026-08-23: the dated link points to an already existing project, v0.2.0; there is no commit on that date in the reviewed main history.

## How to use this

As of 2026-08-23, practitioners can use the linked MaskVidExperiments GitHub repository as a dated project source, while treating its contents and version state as unreviewed until separately verified.

1. Clone the repository into ComfyUI/custom_nodes and restart ComfyUI; the documentation states a minimum of v0.15.0 and no separate dependencies beyond ComfyUI.
  — <https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md>
2. Feed the frames and the ready mask into Mask Cleanup if there is short noise, then into Subject Crop; pass the crop through your own sampler or inpaint workflow and return it via Subject Uncrop together with the original frames, bboxes and crop masks.
  — <https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md>
3. For a video mask, connect Mask To Latent Space to the VAE, leave compression=auto if the VAE is connected, and pass the result to Set Latent Noise Mask; use manual only when the VAE geometry is known.
  — <https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md>

## Best practices

- For minimal crop movement, choose tracked; combined suits a single stationary window, and zoomed suits cases where a constant share of the object matters. Check debug, and note that pixel-exact insertion is preserved only when the crop is not resized.
  — <https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md>
- Do not feed a pixel video mask directly into Set Latent Noise Mask: use Mask To Latent Space so the mask is not blurred by trilinear resize between frames.
  — <https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md>
- Set crop_scale=0 to compare the crop pipeline with the full frame using two bypasses before deciding on a specific clip.
  — <https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md>

## Superseded by this

- 2026-08-17: project metadata 0.1.0 was changed to 0.2.0 (commit d98cc89).

## Still unknown

- A separate search in Simplified Chinese did not produce an accessible primary or implementation source; the Chinese evidence line remains uncovered.
- Upstream has no published benchmark for VRAM, speed, long clips or temporal stability quality; the graph was not run in our own environment.
- The minimum ComfyUI 0.15.0 and the support for the named VAE geometries are confirmed in the documentation, but there is no full matrix of tested ComfyUI versions, video models and hardware.
- Before production use, a pinned commit and a separate check of GPLv3 license compatibility are needed.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/drozbay/MaskVidExperiments | MaskVidExperiments — GitHub repository | 2026-09-06 |
| https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/README.md | MaskVidExperiments README at commit d98cc89 | 2026-09-06 |
| https://github.com/drozbay/MaskVidExperiments/commits/main | MaskVidExperiments main commit history | 2026-09-06 |
| https://github.com/drozbay/MaskVidExperiments/commit/d98cc899c1fac718acf81cde1735bf57281097cf | Bump version to 0.2.0 — commit d98cc89 | 2026-09-06 |
| https://github.com/drozbay/MaskVidExperiments/blob/d98cc899c1fac718acf81cde1735bf57281097cf/pyproject.toml | Project metadata at commit d98cc89 | 2026-09-06 |

## Agent brief {#agent-brief}

- **Subject:** `project:maskvidexperiments`, thread `maskvid-experiments`, 1 dated events 2026-08-23 → 2026-08-23.
- **Practical note:** As of 2026-08-23, practitioners can use the linked MaskVidExperiments GitHub repository as a dated project source, while treating its contents and version state as unreviewed until separately verified.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
