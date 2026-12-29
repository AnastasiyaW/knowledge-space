---
title: "Gaudi"
category: "projects"
date: 2022-08-05
tags: ["apple-gaudi-3d-scene-generation", "gaudi", "project"]
aliases: ["Gaudi"]
---

# Gaudi

**Development line:** project:gaudi · thread apple-gaudi-3d-scene-generation  
**Last event:** 2022-08-05 · 1 dated since 2022-08-05 · **Researched:** 2026-12-12 · confidence: high

## What it is

GAUDI is an Apple research model for generating 3D scenes and rendering novel views, built for researchers.

- unconditional generation of scenes
- conditioning on text or sparse RGB observations
- camera-path generation
- latent interpolation between scenes

The public GitHub project holds visualizations and says source code will follow. There is no runnable implementation. Use the paper and videos to judge the method, because it is not a ready-to-run tool today.

## Development line

- **2022-08-05 — Apple unveils GAUDI neural 3D scene generator.** Apple showed GAUDI, a neural architect for immersive 3D scene generation. It creates 3D scenes from text or input images and interpolates between scenes through a latent space.
  - The paper names the model GAUDI and describes two stages. First it jointly optimizes disentangled radiance-field and camera-pose latents. Then a denoising diffusion model learns their distribution. Reported evaluations cover VizDoom, Replica, VLN-CE and ARKitScenes. Text conditioning uses VLN-CE navigation descriptions. (2022-07-27) — <https://arxiv.org/abs/2207.13751>

## What changed

GAUDI introduced a two-stage generative method. It separates radiance fields from camera poses, then learns a score-based latent-space model. The public project still has no runnable source code, so no later implementation release was found.

## How to use this

1. Read the paper to see whether its radiance-field-plus-camera-pose representation fits your research task. Then watch the project videos for unconditional, text-conditioned, image-conditioned and interpolation outputs.
  — <https://github.com/apple/ml-gaudi>
2. Do not plan a reproduction around a released code package. The project says source code will be available in following weeks and exposes only visualization assets.
  — <https://github.com/apple/ml-gaudi>

## Best practices

- Treat GAUDI as a paper to reproduce or a baseline to compare against, not as a supported dependency. Apple AI/ML Research says its repositories are reference implementations that may not receive ongoing feature development. This project also lacks its promised source code.
  — <https://github.com/apple-aiml-research>
- Keep scene and camera-pose latents paired when reproducing the method. The paper reports substantially worse FID and SwAV-FID once those pairings are randomized.
  — <https://arxiv.org/abs/2207.13751>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Public materials do not show that source code, checkpoints or a supported reproduction path were ever released after the promise that code would follow.
- No practitioner report of hands-on use was found. The one Reddit result only repeated the research announcement.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/apple/ml-gaudi | GitHub - apple-aiml-research/ml-gaudi | 2026-12-12 |
| https://arxiv.org/abs/2207.13751 | GAUDI: A Neural Architect for Immersive 3D Scene Generation | 2026-12-12 |
| https://machinelearning.apple.com/research/gaudi | GAUDI: A Neural Architect for Immersive 3D Scene Generation - Apple Machine Learning Research | 2026-12-12 |
| https://github.com/apple-aiml-research | Apple AI/ML Research | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:gaudi, thread apple-gaudi-3d-scene-generation, 1 dated events 2022-08-05 → 2022-08-05.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
