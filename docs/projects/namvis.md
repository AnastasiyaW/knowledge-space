---
title: "Namvis"
category: "projects"
date: 2026-12-17
tags: ["namvis", "namvis-neurips-2026", "project"]
aliases: ["Namvis"]
---

# Namvis

Namvis is an open-code framework for 3D creators, researchers and robotics teams generating new object views from one or a few posed photos.

**Development line:** project:namvis · thread namvis-neurips-2026  
**Last event:** 2026-12-17 · 1 dated since 2026-12-17 · **Researched:** 2026-12-18 · confidence: medium

## What it is

NAMVIS (Next-Scale Autoregressive Multi-View Image Synthesis) is an open-code framework for novel-view synthesis. It is for 3D content creators, researchers and robotics teams. It generates unseen object viewpoints from one or a few posed photos, without iterative diffusion denoising. Its core capabilities:

- Predicts discrete visual tokens step by step, from coarse shape to fine detail, across a small set of scale steps. All tokens within each scale are sampled in parallel, across target views too.
- Injects source and target camera transforms at every spatial resolution, using Multi-scale Projective Pose Encoding (PRoPE). It works inside target-view self-attention and source-to-target cross-attention.
- Pairs a pooled global source representation with dense geometry-aware cross-attention. This keeps fine appearance details and cross-view consistency.
- Releases training, inference and evaluation code for a 1B model, plus dataset checkpoints and video demos.

On Objaverse, Google Scanned Objects (GSO) and OmniObject3D, NAMVIS beats the evaluated diffusion baselines on PSNR, SSIM and LPIPS. It runs over 3x faster. Hardware requirements, license terms and independent practitioner benchmarks are still unverified.

It looks like a viable diffusion-free alternative for sparse-view object synthesis, if open 1B training and inference code fits your pipeline. Compute requirements and license still need checking.

## Development line

- **2026-12-17 — NAMVIS: diffusion-free scale-wise novel-view generation released with open code (NeurIPS 2026).** A Russian team announced NAMVIS, a method for generating new views of an object from one or more photos without diffusion. It builds the output scale by scale, coarse shape first and then details. It predicts each scale in a single pass and conditions every scale on camera pose. The announcement reports 0.6 s for a 256x256 frame, against 2 s for the best diffusion model (up to 28x faster). It also reports the best PSNR, SSIM and LPIPS on Objaverse, GSO and OmniObject3D. The code is open. The work is listed for NeurIPS 2026, and a 3D representation is promised for a future release.
  - Gives the full method name (Next-Scale Autoregressive Multi-View Image Synthesis). Lists the authors (Ramil Khafizov, Ilya Statsenko, Ruslan Rakhimov, Artem Komarichev, Peter Wonka, and Evgeny Burnaev, across Applied AI Institute, T-Tech and KAUST). Describes the open repository: training, inference and evaluation code for the 1B model. It narrows the inference speed advantage over the evaluated diffusion baselines on Objaverse, GSO and OmniObject3D to over 3x faster. The uncorroborated 0.6 s vs 2 s and up to 28x claims are not used. (undated) — <https://github.com/corl-team/namvis>
  - Provides the arXiv preprint record, 2610.04722. It shows how NAMVIS frames sparse-view synthesis as geometry-conditioned next-scale autoregression. Multi-scale Projective Pose Encoding (PRoPE) goes into both target-view self-attention and source-to-target cross-attention. (undated) — <https://arxiv.org/abs/2610.04722>
  - Publishes qualitative results, video demos and dataset checkpoints. It also describes the dual-path conditioning design. That design pairs a pooled global source representation with dense geometry-aware cross-attention, to keep the input appearance. (2026-12-17) — <https://corl-team.github.io/namvis/>

## What changed

NAMVIS replaced iterative diffusion denoising in sparse-view novel-view synthesis. It uses geometry-conditioned next-scale autoregression, with parallel per-scale token prediction and projective pose encoding at every resolution. The team published the paper preprint, project page demos and dataset checkpoints. It also released open training, inference and evaluation code for the 1B model.

## How to use this

1. Clone or download the training, inference and evaluation codebase for the 1B model from the corl-team/namvis GitHub repository.
  — <https://github.com/corl-team/namvis>
2. Get the dataset checkpoints. Look at the qualitative results and video demos on the NAMVIS project page.
  — <https://corl-team.github.io/namvis/>
3. Prepare one or more posed source photos of an object, plus the target camera pose transformations, for multi-view synthesis.
  — <https://arxiv.org/abs/2610.04722>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Calendar publication and commit dates for arXiv:2610.04722 (October 2026 preprint series) and the GitHub repository were not found in search summaries.
- Software license, GPU and VRAM requirements, supported image resolutions and concrete CLI usage commands for corl-team/namvis were not found in search summaries.
- The 0.6 s vs 2 s (256x256) and up to 28x speedup figures were not confirmed by public search summaries. Neither was the promised future 3D representation release. The summaries report over 3x faster inference than the evaluated diffusion baselines instead.
- OpenReview and Hugging Face paper URL paths were masked by grounding redirects in search, so they are left out of the sources.
- No independent practitioner benchmarks or community discussions turned up in English or Simplified Chinese search results.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/corl-team/namvis | corl-team/namvis | 2026-12-18 |
| https://corl-team.github.io/namvis/ | NAMVIS: Next-Scale Autoregressive Multi-View Image Synthesis (Project Page) | 2026-12-18 |
| https://arxiv.org/abs/2610.04722 | NAMVIS: Next-Scale Autoregressive Multi-View Image Synthesis (arXiv:2610.04722) | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:namvis, thread namvis-neurips-2026, 1 dated event, 2026-12-17 → 2026-12-17.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above are the authority for what is obsolete.
