---
title: "NeuMan (Apple ml-neuman)"
category: "projects"
date: 2022-08-17
tags: ["neuman-apple-ml-neuman", "neuman-apple-ml-neuman-release", "project"]
aliases: ["NeuMan (Apple ml-neuman)"]
---

# NeuMan \(Apple ml-neuman\)

NeuMan (Apple ml-neuman) is research code that builds a human NeRF and a scene NeRF from one phone video, for people reproducing the paper.

**Development line:** project:neuman-apple-ml-neuman · thread neuman-apple-ml-neuman-release  
**Last event:** 2022-08-17 · 2 dated since 2022-03-23 · **Researched:** 2026-12-12 · confidence: high

## What it is

NeuMan is research code for reproducing human-and-scene NeRF reconstruction from a single video. It builds separate human and background NeRFs, renders novel views, and drives novel poses.

- Dataset: six single-person mobile-phone videos, each about 10–20 seconds
- Environment: Python 3.7, PyTorch 1.8.0, CUDA 10.2/11.1

That stack suits reproduction work, not a current drop-in pipeline.

## Development line

- **2022-03-23 — NeuMan \(Apple ml-neuman\) update.** NeuMan appeared as an arXiv preprint. It defines the task: reconstruct an animatable person and a static scene from one in-the-wild moving-camera video.
- **2022-08-17 — Apple releases NeuMan neural video synthesis model with code and weights.** Apple published the ml-neuman model. It learns from a video of a person and synthesizes new-viewpoint videos of that person performing different actions. Code and weights went up on GitHub, and the recorded link is dated 2022-08-17.
  - The release is a reference implementation, not only model code. Its README links the NeuMan dataset and pretrained models, and documents optional AMASS motion data for reposing. (2022) — <https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1>
  - The method models the person and the background separately, with human and scene NeRFs. The paper names the six mobile-phone sequences as Seattle, Citron, Parking, Bike, Jogging, and Lab. (2022) — <https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136920400.pdf>

## What changed

NeuMan — 2022-03-23: the preprint described a two-NeRF method for novel-view and novel-pose rendering from a single moving-camera video.

NeuMan — 2022-08-17: the public reference implementation made the method reproducible, with code, a six-sequence dataset, and pretrained models.

## How to use this

1. Create the documented Conda environment, or reproduce its pinned Python, PyTorch, CUDA, PyTorch3D, and supporting packages.
  — <https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1>
2. Get the required SMPL UV map and neutral SMPL model. Put them in the documented data/smplx layout.
  — <https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1>
3. Download the NeuMan dataset and pretrained models with the supplied setup script or the linked archives.
  — <https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1>
4. For novel-pose rendering, add the documented AMASS SFU mocap subset and run the repository's reposing renderer.
  — <https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1>

## Best practices

- Keep the documented PyTorch and PyTorch3D pairing. The repository warns that PyTorch3D requires its specified PyTorch 1.8.0.
  — <https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1>
- Shoot a single person with a moving camera, with enough motion for multiview reconstruction. The published dataset uses 10–20-second mobile-phone walking sequences.
  — <https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136920400.pdf>
- Keep the geometry-correction stages when you reproduce training. The paper credits offline and online SMPL correction, plus the error-correction network, for the sharper canonical human detail.
  — <https://arxiv.org/abs/2203.12575>

## What practitioners say

- One practitioner's technical reading calls NeuMan a preprocessing-heavy workflow. Before training the separate human and background NeRFs, you estimate pose, shape, masks, camera pose, sparse scene, and depth. (2022-08-24)
  — <https://jyzhu.top/blog/Reading-NeuMan-Neural-Human-Radiance-Field-from-a-Single-Video/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No current maintenance, compatibility, or supported-hardware policy was found in the primary materials reviewed. Test the legacy dependency stack in your own environment.
- The public materials reviewed do not establish whether the 2022 pretrained assets can still be downloaded.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/apple/ml-neuman | apple/ml-neuman | 2026-12-12 |
| https://github.com/apple-aiml-research/ml-neuman/blob/main/README.md?plain=1 | ml-neuman/README.md at main · apple-aiml-research/ml-neuman · GitHub | 2026-12-12 |
| https://machinelearning.apple.com/research/neural-human-radiance-field | NeuMan: Neural Human Radiance Field from a Single Video - Apple Machine Learning Research | 2026-12-12 |
| https://www.ecva.net/papers/eccv_2022/papers_ECCV/papers/136920400.pdf | NeuMan: Neural Human Radiance Field from a Single Video | 2026-12-12 |
| https://arxiv.org/abs/2203.12575 | NeuMan: Neural Human Radiance Field from a Single Video | 2026-12-12 |
| https://jyzhu.top/blog/Reading-NeuMan-Neural-Human-Radiance-Field-from-a-Single-Video/ | Reading NeuMan: Neural Human Radiance Field from a Single Video | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:neuman-apple-ml-neuman, thread neuman-apple-ml-neuman-release, 2 dated events 2022-03-23 → 2022-08-17.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
