---
title: Marionette — Public project release
category: projects
date: 2026-08-18
tags: [alayalab/marionette, marionette, project, public-project-release]
aliases: ["Marionette"]
---

# Marionette — Public project release

**Development line:** `project:marionette` · thread `public-project-release`  
**Last event:** 2026-08-18 · 1 dated since 2026-08-18 · **Researched:** 2026-09-05 · confidence: high

## What it is

Marionette is Alaya Lab's pipeline for world-model researchers: ActionGPT and PoseGPT predict a 276-dimensional articulated state, a deterministic bridge renders the geometry, and a fine-tuned Wan2.2-Fun-5B-Control produces the RGB video.

- control: substitution of an action token or trajectory root at the state level;
- launch: two Python environments, one for stage 1 and one for stage 2;
- limits: one monster appearance, scans of specific locations, and a non-commercial research license.

Measure: the published observation checkpoint weighs 10.0 GB, and the required third-party base model is about 23 GB.

Verdict: this is a reproducible research pipeline, not a universal game engine or a ready-made video generation service.

## Development line

- **2026-08-18 — Marionette public project resources were linked.** On 2026-08-18, the Marionette development line was represented by links to its project page, source repository, Hugging Face model page, and hosted world-model space. This is a material public-project milestone because it connects the project’s documentation, code, model distribution, and runnable demonstration.

## What changed

2026-08-13 — the project page, inference code, runtime assets and controllability demos were published; the full three-stage pipeline became available for local launch. 2026-08-14 — the paper "Marionette: Predicting World States, Rendering Geometry, Painting Appearance" was published on arXiv; it recorded the architecture and the claimed state-control results. 2026-08-18 — the project materials, repository, Hugging Face weights and demo were assembled into one release; the weights card specifies the exact name of the base model, checkpoint sizes, inference settings and limitations.

## How to use this

From 2026-08-18, practitioners should use the linked project page, repository, Hugging Face model page, and hosted space as the starting set for evaluating Marionette; capabilities, licensing, and reproduction steps still require source research before adoption.

1. Clone the repository, download the Marionette weights and the third-party base model, then run `bash run_demo.sh`.
  — <https://huggingface.co/AlayaLab/Marionette>
2. For a separate launch, create a render environment for stage 1 and a Wan environment for stage 2; run `run_stage1_render.sh`, then `run_stage2_wan.sh`.
  — <https://github.com/AlayaLab/Marionette>
3. Keep the observation checkpoint and its prompt as one pair; the published settings are 704×1280, 40 steps, guidance 6.0, 81-frame chunks, 30 fps.
  — <https://huggingface.co/AlayaLab/Marionette>

## Best practices

- Do not merge stage 1 and stage 2 into one environment: rendering needs Python 3.12 and EGL, while the diffusion stage requires torch, diffusers and decord.
  — <https://github.com/AlayaLab/Marionette>
- Fix `TORCH_SEED` for reproducibility of the dynamics stage; compare results on one machine by equality of reproducible artifacts, not by a portable video hash.
  — <https://github.com/AlayaLab/Marionette>
- Do not transfer action IDs between checkpoints: their meaning is defined by the vocabulary of the specific training set.
  — <https://huggingface.co/AlayaLab/Marionette>
- Do not apply the model to new geometry without a new terrain scan, and do not interpret it as a general character-motion model.
  — <https://huggingface.co/AlayaLab/Marionette>

## Superseded by this

- 2026-08-13 — the roadmap status "pretrained weights uploading" is outdated: the AlayaLab/Marionette model card now lists the published checkpoints and upload instructions.

## Still unknown

- Hugging Face Space `hugging-apps/marionette-world-model` returned an internal error during verification, so its live behaviour and maintenance status are unverified.

## Sources

| source | title | read |
|---|---|---|
| https://alayalab.github.io/Marionette/ | Marionette — Predicting World States, Rendering Geometry, Painting Appearance | 2026-09-05 |
| https://github.com/AlayaLab/Marionette | AlayaLab/Marionette repository | 2026-09-05 |
| https://huggingface.co/AlayaLab/Marionette | AlayaLab/Marionette — weights model card | 2026-09-05 |
| https://arxiv.org/abs/2608.14530 | Marionette: Predicting World States, Rendering Geometry, Painting Appearance | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:marionette`, thread `public-project-release`, 1 dated events 2026-08-18 → 2026-08-18.
- **Practical note:** From 2026-08-18, practitioners should use the linked project page, repository, Hugging Face model page, and hosted space as the starting set for evaluating Marionette; capabilities, licensing, and reproduction steps still require source research before adoption.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
