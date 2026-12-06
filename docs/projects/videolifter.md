---
title: VideoLifter
category: projects
date: 2025-01-22
tags: [project, videolifter]
aliases: ["VideoLifter"]
---

# VideoLifter

**Development line:** `project:videolifter` · thread `videolifter`  
**Last event:** 2025-01-22 · 2 dated since 2025-01-09 · **Researched:** 2026-09-05 · confidence: medium

## What it is

VideoLifter is an SfM-free framework for 3D reconstruction researchers: it takes uncalibrated images from a video, uses DUSt3R and MASt3R for the initial geometry, then optimizes a 3D Gaussian representation and aligns fragments into a common scene. Capabilities: pose and structure estimation, reconstruction of long videos through local windows, novel-view synthesis. Measure: the authors claim a reduction in training time of more than 82%. Verdict: worth applying in a CUDA environment with prepared Tanks and Temples or CO3D data, expecting a research pipeline with training and evaluation.

## Development line

- **2025-01-09 — VideoLifter project website referenced.** Hierarchical stereo alignment replaces precomputed cameras and traditional SfM in the move from video to 3D.
- **2025-01-22 — VideoLifter GitHub repository referenced.** On 2025-01-22, a dated record linked the VITA-Group/VideoLifter GitHub repository and an earlier related The recorded link. This establishes a public source-repository reference in the project history, but does not establish repository version, release, commit, or feature status on that date.

## What changed

2025-01-09 — the method description was published: hierarchical stereo alignment replaces precomputed cameras and traditional SfM in the move from video to 3D. 2025-01-22 — an official reproduction repository appeared, with dependencies, a pretrained MASt3R checkpoint and separate scripts for Tanks and Temples and CO3D.

## How to use this

From 2025-01-22, practitioners locating VideoLifter implementation material should begin with the linked VITA-Group/VideoLifter repository, using the 2025-01-09 website as the public project entry point and separately verifying version, license, and usage details.

1. Clone the repository with submodules and download the checkpoint MASt3R_ViTLarge_BaseDecoder_512_catmlpdpt_metric.pth into submodules/mast3r/checkpoints.
  — <https://github.com/VITA-Group/VideoLifter>
2. Create a conda environment with Python 3.10, PyTorch 2.1.0 and CUDA 11.8; then install the requirements and the two local CUDA packages.
  — <https://github.com/VITA-Group/VideoLifter>
3. Prepare the data: Tanks and Temples in data/Tanks, or the authors' CO3D preprocessing in data/co3d.
  — <https://github.com/VITA-Group/VideoLifter>
4. Run scripts/train_tt.sh for Tanks and Temples or scripts/train_co3d.sh for CO3D; the results are intended for training and evaluating 3D reconstruction.
  — <https://github.com/VITA-Group/VideoLifter>

## Best practices

- Clone with --recursive: DUSt3R and MASt3R are attached as submodules, and without them the pipeline is not reproducible.
  — <https://github.com/VITA-Group/VideoLifter>
- Use the Python, PyTorch and CUDA versions fixed by the authors, not an arbitrary modern environment.
  — <https://github.com/VITA-Group/VideoLifter>
- Compile the CUDA kernels for RoPE from CroCo: the authors mark this as optional but strongly recommended acceleration.
  — <https://github.com/VITA-Group/VideoLifter>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No dated release tag, package or model of VideoLifter after the original repository was found; the current documentation describes research reproduction and does not confirm support for arbitrary user videos as a finished product.
- For the 2025-01-22 event, the GitHub README is available, but its page does not state the date of the specific change; so the environment details should be read as the current state of the official repository, not as proof that each of them was added specifically on 22 January.

## Sources

| source | title | read |
|---|---|---|
| https://videolifter.github.io/ | VideoLifter: Lifting Videos to 3D with Fast Hierarchical Stereo Alignment | 2026-09-05 |
| https://github.com/VITA-Group/VideoLifter | VITA-Group/VideoLifter — official implementation | 2026-09-05 |
| https://arxiv.org/abs/2501.01949 | VideoLifter: Lifting Videos to 3D with Fast Hierarchical Stereo Alignment | 2026-09-05 |
| https://ece.utexas.edu/news/wenyan-cong-receives-best-paper-award-cvpr-workshop | Wenyan Cong Receives Best Paper Award at CVPR Workshop | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:videolifter`, thread `videolifter`, 2 dated events 2025-01-09 → 2025-01-22.
- **Practical note:** From 2025-01-22, practitioners locating VideoLifter implementation material should begin with the linked VITA-Group/VideoLifter repository, using the 2025-01-09 website as the public project entry point and separately verifying version, license, and usage details.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
