---
title: RealFusion
category: projects
date: 2023-03-03
tags: [code_release, project, realfusion, realfusion-development]
aliases: ["RealFusion"]
---

# RealFusion

**Development line:** `project:realfusion` · thread `realfusion-development`  
**Last event:** 2023-03-03 · 1 dated since 2023-03-03 · **Researched:** 2026-09-04 · confidence: high

## What it is

RealFusion reconstructs a plausible 360-degree object from one masked image by combining single-image textual inversion, Stable Diffusion score distillation, and an Instant-NGP-style NeRF.

- token inversion: learns an image-specific token
- radiance field: optimizes against the input image and diffusion prior
- mesh export: exports a textured mesh optionally

Unseen geometry is inferred, not recovered; failed convergence and Janus-style duplicated faces remain documented failure modes.

Use it as a reproducibility baseline or a tunable research workflow, not as a current turnkey image-to-3D product.

## Development line

- **2023-03-03 — RealFusion code and project resources linked.** On 2023-03-03, the RealFusion development line recorded a code-release entry with links to the project's public page and GitHub repository. This establishes a dated public reference point, but no version, commit, or specific technical change is identified.

## What changed

2023-03-03 — RealFusion’s public project page and code release made the single-image textual-inversion-plus-NeRF workflow runnable outside the paper implementation. 2023-04-08 — The later reference pointed back to the 2023-03-03 release; no separate RealFusion code, model, or method update is evidenced by that link.

## How to use this

From 2023-03-03, practitioners could use the dated RealFusion project page and repository links as the starting point for locating its publicly referenced code-release resources.

1. Install the Python requirements, PyTorch separately, and the CUDA extensions; install nvdiffrast only when exporting a textured mesh.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
2. Prepare a square RGBA image containing the object and mask; use the supplied mask-extraction script when starting from an unmasked image.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
3. Run single-image textual inversion with Stable Diffusion v1.5 to create the learned object embedding.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
4. Run reconstruction with python main.py --O, the RGBA image, learned embedding, and matching Stable Diffusion checkpoint.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
5. Inspect novel views and tune camera pose, camera radii, losses, and random seeds for the specific image before accepting an output.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>

## Best practices

- Start with a clean masked object image; the documented input contract is a square RGBA image.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
- Use --O: the repository states that its CUDA raymarching path was developed and tested with that optimization bundle.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
- Match pose_angle to the camera viewpoint and set radius_rot slightly above the training radius maximum.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
- Run multiple seeds and select outputs after inspection; default parameters are explicitly not equally good for every example.
  — <https://github.com/lukemelas/realfusion/blob/main/README.md>
- Treat backsides as plausible extrapolations, and reject transparent fields, floaters, incorrect geometry, or duplicated-face outputs rather than presenting them as recovered geometry.
  — <https://arxiv.org/abs/2302.10663>

## Superseded by this

- 2023-03-03 — The public repository’s refactored release superseded reliance on the paper’s original implementation details; its maintainer states that parts differ from the paper code.
- 2023-04-08 — Treating the later reference as a separate release is obsolete: it links to the earlier 2023-03-03 item rather than documenting a new release.

## Still unknown

- No dated first-party release, checkpoint, compatibility test, or successor-method announcement was found for the 2023-04-08 reference; it appears to be a retrospective pointer to the earlier item, not a distinct development step.
- The current repository documents a CUDA-dependent research workflow but does not provide evidence of compatibility with current PyTorch, CUDA, Diffusers, or Stable Diffusion ecosystem versions.

## Sources

| source | title | read |
|---|---|---|
| https://lukemelas.github.io/realfusion/ | RealFusion project page | 2026-09-05 |
| https://github.com/lukemelas/realfusion | lukemelas/realfusion | 2026-09-05 |
| https://github.com/lukemelas/realfusion/blob/main/README.md | RealFusion README | 2026-09-05 |
| https://arxiv.org/abs/2302.10663 | RealFusion: 360° Reconstruction of Any Object from a Single Image | 2026-09-05 |
| https://cvpr.thecvf.com/virtual/2023/poster/21294 | CVPR 2023 poster: RealFusion: 360° Reconstruction of Any Object From a Single Image | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:realfusion`, thread `realfusion-development`, 1 dated events 2023-03-03 → 2023-03-03.
- **Practical note:** From 2023-03-03, practitioners could use the dated RealFusion project page and repository links as the starting point for locating its publicly referenced code-release resources.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:71db703a7c5c4f9194148e8a334f551b65d82f614c75710e07b342afc2d73318 -->
## 2023-03-03 — RealFusion releases a public single-image 360-degree reconstruction implementation

RealFusion released code for its diffusion-guided NeRF workflow. The release covers input preparation for an image and its mask, single-image textual inversion, reconstruction commands, examples and optional mesh export.

### Usage and practices

- Install the listed Python dependencies and CUDA extensions. Install PyTorch separately, so pip does not overwrite your environment. [Source](https://github.com/lukemelas/realfusion)
- Prepare a square RGBA input with the object and its mask. Use the supplied mask-extraction helper when you need one. [Source](https://github.com/lukemelas/realfusion)
- Run the textual-inversion script to learn an object embedding. Then run the reconstruction command with the image, the learned embedding, a text prompt and the Stable Diffusion model path. [Source](https://github.com/lukemelas/realfusion)
- Tune the input-camera pose, the losses and the CUDA acceleration settings for each image. Optionally, enable textured-mesh export after you install its optional renderer. [Source](https://github.com/lukemelas/realfusion)
- Use a clean masked object image and start from the supplied examples. The input mask is a required part of the documented data format. [Source](https://github.com/lukemelas/realfusion)
- Treat camera angle as the main per-image control. Tune it when the original view is not close to the documented default. [Source](https://github.com/lukemelas/realfusion)
- Expect some scenes to fail. Tune hyperparameters instead of assuming one default will work. The maintainers name two problems in particular: implausible geometry, and the Janus problem for faces. [Source](https://github.com/lukemelas/realfusion)

### What practitioners say

- One practitioner reported that the documented textual-inversion step failed in a Google Colab Python 3.10 environment. This suggests the older dependency stack may need compatibility work. (2023-07-24) [Source](https://github.com/lukemelas/realfusion/issues/16)
- One practitioner reported an import failure in the diffusers, accelerate and PyTorch dependency chain. It happened while running the documented reconstruction command on PyTorch 1.12.1 and CUDA 11.3. (2024-01-14) [Source](https://github.com/lukemelas/realfusion/issues/20)
- One practitioner asked whether the code could run on a CPU-only server. The question shows that GPU access is still a practical limit for deployment. (2024-04-23) [Source](https://github.com/lukemelas/realfusion/issues/21)

### Additional evidence

- 2023-03-03: The released repository was refactored for public use, so it may differ from the paper implementation. It includes the reconstruction pipeline, the textual-inversion workflow, examples, optional textured-mesh export and pretrained checkpoints. The documented textual-inversion command uses a Stable Diffusion v1.5 model name. [Source](https://github.com/lukemelas/realfusion)
- 2023-03-03: The release needs a square RGBA image with the object and its mask. The workflow first learns an object token through single-image textual inversion. Then it optimizes a NeRF with reconstruction and score-distillation objectives. [Source](https://github.com/lukemelas/realfusion)

### Subsequent developments

- 2023-02-21: The authors published the RealFusion preprint on arXiv. It introduced image-specific textual inversion and diffusion-guided radiance-field optimization. The goal was to reconstruct an object's unobserved views from one image. [Source](https://arxiv.org/abs/2302.10663)

### Limits and open questions

- The repository documents planned robustness improvements. The first-party materials inspected do not establish a later maintained release or a supported modern dependency matrix.
- The project page and repository have no dated changelog that identifies later changes beyond the original public release.

<!-- Retained base: 61d51531c08699957ab81c1fe17c9503b2814c80; article blob: d4e97745c98ee5b9cdb1bda1a99b130f91b1048d -->
