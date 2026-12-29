---
title: SHELLS
category: projects

tags: [google-shells, project, shells]
aliases: ["SHELLS"]
---

# SHELLS

**Development line:** `project:google-shells` · thread `shells`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-05 · confidence: high

## What it is

SHELLS is a research method for 3D capture teams: from calibrated frames taken by several cameras, it builds a head with fixed topology and dense semantic correspondence. - DINOv2 with LoRA extracts features; - a coarse mesh guides the sampling layers along the normals; - a shared transformer predicts the final mesh. Measure: 18k vertices in 0.08 s and about 2.4 GB of claimed inference memory, compared with 20 GB for volumetric baseline methods. Verdict: this is a specification for reproducing and evaluating capture, not a ready public SDK.

## Development line

- The dated line is not written up yet; what is known stands in the sections below.

## What changed

2026-07-21 — SHELLS formalized the move from volumetric local refinement of vertices to a two-stage coarse-guided surface sampling: first a coarse mesh, then layers of points around it for one consistent 18k-vertex reconstruction.

## How to use this

As of 2026-07-21, make no practice change from this line alone: retain the SHELLS and Google GNM links as leads for later verification before relying on either project or its relationship to the other.

1. Start only with calibrated multi-camera capture: the method needs images and camera parameters for projective feature sampling.
  — <https://arxiv.org/html/2605.31283v1>
2. To reproduce it yourself, implement the described order: DINOv2 with LoRA, a sparse global graph, a coarse mesh, then point layers at ±4 mm along the normals and a shared transformer.
  — <https://arxiv.org/html/2605.31283v1>
3. Evaluate semantic correspondence V2V and geometric closeness to the P2S scan separately: these metrics can diverge.
  — <https://arxiv.org/html/2605.31283v1>
4. Do not plan to run it from the official SHELLS GitHub repository: it contains the project website code, not the model implementation or checkpoints.
  — <https://github.com/syntec-research/SHELLS>

## Best practices

- Check calibration, including intrinsics, extrinsics and lens distortion; the method uses known camera parameters rather than solving geometry from a single frame.
  — <https://arxiv.org/html/2605.31283v1>
- Do not use a single frame as the standard input: the authors call single-view reconstruction an ill-posed task; stability is shown from two views.
  — <https://arxiv.org/html/2605.31283v1>
- Do not present the mesh as a photorealistic final asset: fine wrinkles and pores are absent, and they need a separate layer of displacement maps and textures.
  — <https://arxiv.org/html/2605.31283v1>
- Test extreme articulations of the language and the external geometry of hair or beard separately: in the published limitations these cases are not reliably covered.
  — <https://arxiv.org/html/2605.31283v1>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No public code, weights, model license or reproducible inference script for SHELLS was found: the official SHELLS repository is explicitly described as the website repository.
- The two source URLs lead to different assets: SHELLS to the paper and the reconstruction website, GNM to the parametric head model. The SHELLS paper does not mention GNM, so their engineering link, beyond shared authors and Google, is not confirmed.
- The contract for preparing real input data beyond the 13-camera capture described by the authors has not been published, so transfer to arbitrary phone or uncalibrated footage is not confirmed.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/html/2605.31283v1 | Topologically Consistent Multi-view 3D Head Reconstruction via Coarse-Guided Layered Surface Sampling | 2026-09-05 |
| https://syntec-research.github.io/SHELLS/ | Topologically Consistent Multi-view 3D Head Reconstruction via Coarse-Guided Layered Surface Sampling | 2026-09-05 |
| https://github.com/syntec-research/SHELLS | GitHub - syntec-research/SHELLS: Website repository for the project SHELLS | 2026-09-05 |
| https://arxiv.org/abs/2605.31283v1 | arXiv:2605.31283v1 — Topologically Consistent Multi-view 3D Head Reconstruction via Coarse-Guided Layered Surface Sampling | 2026-09-05 |
| https://github.com/google/GNM/tree/main | GitHub - google/GNM: An open ecosystem of parametric human models and perception stacks, starting with GNM Head | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:google-shells`, thread `shells`, 0 dated events - → -.
- **Practical note:** As of 2026-07-21, make no practice change from this line alone: retain the SHELLS and Google GNM links as leads for later verification before relying on either project or its relationship to the other.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
