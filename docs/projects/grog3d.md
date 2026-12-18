---
title: "Grog3D"
category: "projects"
date: 2026-12-11
tags: ["grog3d", "grog3d-release", "project"]
aliases: ["Grog3D"]
---

# Grog3D

Grog3D is a Meta research model that builds full 3D scenes from one or more unposed photos. Made for noncommercial research, and needs a 48 GB+ GPU.

**Development line:** project:grog3d · thread grog3d-release  
**Last event:** 2026-12-11 · 3 dated since 2026-12-11 · **Researched:** 2026-12-18 · confidence: medium

## What it is

Grog3D is a sparse-view 3D scene reconstruction and generation model for researchers. It sits between two kinds of tools.

Pure feed-forward reconstructors leave holes in occluded regions. Single-object image-to-3D generators, such as standalone TRELLIS.2, handle one object at a time.

Grog3D does the following:

- Estimates camera poses and visible point clouds from one or more unposed RGB images or video frames, using VGGT-Omega.
- Aggregates point geometry into sparse voxels with a local cross-attention point-to-voxel encoder.
- Completes occluded scene structure and optional PBR materials with three flow-matching transformers: ss_flow, geo_flow and tex_flow.
- Exports .ply meshes in the first camera frame, and optional PBR-textured .glb assets.

It is released strictly under the FAIR Noncommercial Research License, and its multi-transformer weights are heavy.

Useful for noncommercial research on complete 3D scene synthesis from sparse photos. Blocked for commercial production, and constrained on consumer GPUs.

## Development line

- **2026-12-11 — Meta releases open-source Grog3D multi-photo 3D scene generation model.** On 2026-12-11 Grog3D was announced as an open 3D scene generation model from Meta. It builds a 3D mesh of a whole scene from one or more uncalibrated photos. It combines the VGGT-Omega reconstructor, a TRELLIS.2-based voxel generator, and DINOv3 ViT-L/16 features, with three 1.35B-parameter flow-matching transformers. Reported result: HA-F1 0.862 vs 0.796 for InfiniSplat v3 on Tanks & Temples at 16 views. Weights are under a FAIR noncommercial research license. The model needs a GPU with at least 48 GB VRAM.
- **2026-12-11 — Meta releases Grog3D for 3D scene reconstruction from images.** The 2026-12-11 entry presents Grog3D as a Meta project that reconstructs full 3D scenes from one or more uncalibrated photos. Output is .ply, and optionally GLB with PBR textures. It combines VGGT-Omega, TRELLIS.2 and DINOv3 components, with three 1.35B-parameter flow models. Reported Tanks & Temples score: 0.862 vs 0.796 for InfiniSplat v3 at 16 frames. It requires Linux, CUDA 12.8, a 48 GB+ GPU and about 25 GB of weights, under a non-commercial license.
- **2026-12-11 — Meta releases Grog3D for 3D scene reconstruction from photos.** Meta's Grog3D reconstructs full 3D scenes from one or several uncalibrated photos. It outputs .ply, and optionally GLB files with PBR textures. It combines VGGT-Omega, TRELLIS.2 and DINOv3 components, and uses three 1.35B-parameter flow models. Reported Tanks & Temples score: 0.862 vs 0.796 for InfiniSplat v3 at 16 frames. It requires Linux, CUDA 12.8, a 48 GB+ GPU and about 25 GB of weights, under a non-commercial license.
- **2026-12-11 — other reporting on this date.**
  - The full paper title, "Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views", and the authors Chinmay Talegaonkar, Roman Shapovalov, Andrea Vedaldi and Tom Monnier, across Meta Reality Labs and UC San Diego. (2026-12-11) — [arXiv paper](https://arxiv.org/abs/2612.16782)
  - The three 1.35B flow-matching transformers: sparse structure (ss_flow), surface geometry (geo_flow) and optional PBR texture (tex_flow). The .ply output sits in the first input image's camera coordinate frame. Optional .glb output includes base color, metallic and roughness PBR maps. (2026-12-11) — [model page](https://huggingface.co/facebook/grog3d)
  - An interactive web demo, published on Hugging Face Spaces alongside the model weights and code repository. (2026-12-11) — [Hugging Face Space](https://huggingface.co/spaces/facebook/grog3d)
  - Grog3D was trained exclusively on synthetic data, yet it generalizes to real-world indoor and outdoor captures. Evaluation covers SCRREAM and ScanNet++ as well as Tanks & Temples. (2026-12-11) — [project page](https://chinmay0301.github.io/grog3d/)
  - The project page explains the mechanism. A point-to-voxel encoder with local cross-attention aggregates VGGT-Omega point-cloud geometry into sparse voxels. Those voxels condition the TRELLIS.2-based generator. It bridges feed-forward reconstruction and single-object 3D generation. (2026-12-11) — [project page](https://chinmay0301.github.io/grog3d/)

## What changed

Grog3D was released as an open-weight research implementation. It spans a paper, a project page, a GitHub codebase, Hugging Face weights, and a live Hugging Face Space demo. No later separate development updates were observed.

## How to use this

1. Try the pipeline in the browser with the official [Hugging Face Space demo](https://huggingface.co/spaces/facebook/grog3d) before you set up local hardware.
2. Clone the official [GitHub repository](https://github.com/facebookresearch/grog3d) and set up the Python environment on Linux, following the repository instructions.
3. Download the Grog3D weights from the [Hugging Face model page](https://huggingface.co/facebook/grog3d). That includes ss_flow, geo_flow, optional tex_flow, and frozen VGGT-Omega and TRELLIS.2 components. Use them under the FAIR Noncommercial Research License.
4. Give it one or more unposed RGB images or video frames. VGGT-Omega estimates camera poses and point clouds. The output is a .ply mesh in the first camera frame, or an optional PBR-textured .glb file. Details are on the [model page](https://huggingface.co/facebook/grog3d).

## Best practices

- Use the hosted [Hugging Face Space demo](https://huggingface.co/spaces/facebook/grog3d) to check scene-completion quality on sample views. Do this before you set up local high-VRAM GPUs.
- Use RGB images or video frames at a consistent resolution, of bounded indoor or medium-scale scenes. That gives the most reliable point-cloud grounding. Unbounded outdoor scenes with sky or distant backgrounds have no geometric anchors. See the [project page](https://chinmay0301.github.io/grog3d/).
- Check license compliance under the FAIR Noncommercial Research License before you put the weights or generated assets into any workflow. See the [model page](https://huggingface.co/facebook/grog3d).

## Superseded by this

- Nothing is marked obsolete yet.

## Still unknown

- Exact publication timestamps for the GitHub, Hugging Face, arXiv and project pages were not in the search summaries. The source dates match the known release date.
- Exact Tanks & Temples HA-F1 comparisons against InfiniSplat v3, and exact VRAM, CUDA and CLI settings (--chunks, --drop-floaters, --cull-radius, 200-400s H100 runtime, 48 GB VRAM, CUDA 12.8), appear only in unverified secondary summaries. Those pages could not be inspected directly.
- No separate dated updates after the release, or earlier dated milestones, were seen in the search results.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2612.16782 | Grog3D: 3D Grounded Generation of Complete Scenes from Sparse Views (arXiv:2612.16782) | 2026-12-18 |
| https://chinmay0301.github.io/grog3d/ | Grog3D Project Page | 2026-12-18 |
| https://github.com/facebookresearch/grog3d | facebookresearch/grog3d GitHub Repository | 2026-12-18 |
| https://huggingface.co/facebook/grog3d | facebook/grog3d on Hugging Face | 2026-12-18 |
| https://huggingface.co/spaces/facebook/grog3d | facebook/grog3d Hugging Face Space | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:grog3d, thread grog3d-release, 3 dated events 2026-12-11 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
