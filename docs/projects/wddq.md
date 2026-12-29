---
title: "Wddq"
category: "projects"
date: 2026-12-07
tags: ["project", "wddq", "wddq-minecraft-video-world-model"]
aliases: ["Wddq"]
---

# Wddq

WDDQ is a Minecraft video world model for researchers who simulate gameplay from a start frame and an action sequence.

**Development line:** project:wddq · thread wddq-minecraft-video-world-model  
**Last event:** 2026-12-07 · 3 dated since 2026-12-03 · **Researched:** 2026-12-08 · confidence: medium

## What it is

WDDQ is a Minecraft video world-model recipe for researchers working with action-conditioned gameplay simulation. It has three parts:

- a compressed video autoencoder
- a masked causal predictor with Gated DeltaNet
- diffusion models for latent and pixel generation

It takes a starting frame and an action sequence. The reported evidence covers only the authors' Minecraft evaluation and short rollouts.

## Development line

- **2026-12-03 — Wddq update.** The WDDQ paper was submitted to arXiv. It documents the Minecraft world-model recipe, the compressed latent autoencoder, the masked predictor and the conditional diffusion architecture.
- **2026-12-07 — WDDQ Minecraft video world model released with open weights and code.** PLAN-Lab released WDDQ, a Minecraft video world model trained in under 50 hours on a single GH200. It uses a 384x temporal-compressed latent, a masked predictor with Gated DeltaNet, and per-frame diffusion. Against the compared open baselines it reports higher action-repetition and mouse-control accuracy, and a speed of 8.81 FPS. Weights and code are open.
- **2026-12-07 — WDDQ Minecraft video world model released with open weights and code.** A Minecraft video world model named WDDQ was reported as trained from scratch in under 50 hours on a single GH200. It uses a 384x temporal-spatial latent compression, a masked predictor with Gated DeltaNet, and per-frame diffusion. The reported benchmarks show higher action-repetition accuracy and lower mouse-motion error than the cited open baselines, at 8.81 FPS at 640x360. Weights and code are open.
- **2026-12-07 — other reporting on this date.**
  - The preprint names WDDQ as a computationally efficient Minecraft world-model training recipe. It states that the recipe avoids pretrained visual-encoder distillation and game-engine geometry or position information. (2026-12-03) — <https://arxiv.org/abs/2612.06312>
  - The project page says a rollout starts from one ground-truth frame and an input-action sequence, and the model generates the following frames. It links the public code and checkpoints. (undated) — <https://plan-lab.github.io/projects/wddq/>

## What changed

2026-12-03 - the WDDQ preprint introduced the training recipe and its Minecraft evaluation. Public project materials now link the paper, code and checkpoints for the same method.

## How to use this

1. Get the code and checkpoint links from the official project page.
  — <https://plan-lab.github.io/projects/wddq/>
2. Prepare a 640x360 starting gameplay frame and the matching sequence of input actions.
  — <https://plan-lab.github.io/projects/wddq/>
3. Generate an autoregressive rollout. Treat the generated frames as a model simulation, not as game-engine output.
  — <https://plan-lab.github.io/projects/wddq/>

## Best practices

- Keep your evaluation conditions the same as the documented 640x360 rollout setup, and keep the authors' benchmark apart from independent performance evidence.
  — <https://plan-lab.github.io/projects/wddq/>
- Treat WDDQ as a research recipe for action-conditioned Minecraft video. It does not replace a game engine, and it does not prove consistency over a long horizon.
  — <https://arxiv.org/abs/2612.06312>

## What practitioners say

- One practitioner reports retraining WDDQ on a narrow Elden Ring boss-fight dataset on an RTX 4090, and finds it better than earlier small world-model work. This is an unverified individual report, not a benchmark. (2026-12-06)
  — <https://www.reddit.com/r/StableDiffusion/comments/1ye40b1/new_local_world_models_just_dropped/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The official public materials reviewed have no dated release log for code or checkpoints, so their exact publication time cannot be independently established.
- No independent replication of the reported control, video-quality or speed benchmarks was found.
- The community report is one narrow retraining experiment. It does not establish use on other games or long-horizon simulation.

## Sources

| source | title | read |
|---|---|---|
| https://plan-lab.github.io/projects/wddq/ | WDDQ: Training Expressive Video Diffusion World Models from Scratch in Under 50 GPU Hours \| PLAN Lab | 2026-12-08 |
| https://arxiv.org/abs/2612.06312 | Training Expressive Video Diffusion World Models from Scratch in Under 50 GPU Hours | 2026-12-08 |
| https://www.reddit.com/r/StableDiffusion/comments/1ye40b1/new_local_world_models_just_dropped/ | New local world models just dropped : r/StableDiffusion | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:wddq, thread wddq-minecraft-video-world-model, 3 dated events 2026-12-03 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
