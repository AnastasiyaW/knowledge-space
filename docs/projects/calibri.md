---
title: Calibri
category: projects
date: 2026-03-29
tags: [calibri, project]
aliases: ["Calibri"]
---

# Calibri

**Development line:** `project:calibri` · thread `calibri`  
**Last event:** 2026-03-29 · 1 dated since 2026-03-29 · **Researched:** 2026-09-05 · confidence: high

## What it is

Calibri: an open-source Diffusion Transformer calibration method for developers of text-to-image pipelines. — adds coefficients on the outputs of DiT blocks; — fits them with CMA-ES against a reward model; — supports FLUX.1-dev, Stable Diffusion 3.5 and Qwen-Image. Limit: ready weights are published only for FLUX.1-dev and Qwen-Image; there is no official hosted inference. Conclusion: this is a tool for accelerating and tuning an existing DiT model, not a new base model.

## Development line

- **2026-03-29 — Calibri project resources became publicly discoverable.** 12B `v-gen-ai/flux-calibri-gates` and 20B `v-gen-ai/qwen-calibri`; the paper was first submitted to arXiv on 2026-03-25.

## What changed

2026-03-29 — two ready BF16 Calibri models appeared: 12B `v-gen-ai/flux-calibri-gates` and 20B `v-gen-ai/qwen-calibri`; the paper was first submitted to arXiv on 2026-03-25. 2026-04-13 — open calibration weights for FLUX.1-dev and Qwen-Image were published. 2026-07-29 — the paper was updated to arXiv v2; the repository does not describe a separate new runtime release for this revision.

## How to use this

From 2026-03-29, practitioners should use the linked project page, repository, and Hugging Face collection as the starting points for evaluating Calibri; exact version and usage guidance remain unverified.

1. For ready-made generation with FLUX, load `v-gen-ai/flux-calibri-gates` via Diffusers in BF16 on CUDA and use 15 steps, guidance scale 3.5 and a base resolution of 512×512.
  — <https://huggingface.co/v-gen-ai/flux-calibri-gates>
2. For ready-made generation with Qwen, use `v-gen-ai/qwen-calibri` with the custom pipeline specified in the model card; the starting parameters are 15 steps, `true_cfg_scale=4.0`, 512×512.
  — <https://huggingface.co/v-gen-ai/qwen-calibri>
3. For your own calibration, clone the repository, create the environment via `uv sync`, start the required reward server and launch CMA-ES via Accelerate with the configuration from `configs/calibri.py`.
  — <https://github.com/v-gen-ai/Calibri>

## Best practices

- Start from the published weights and their standard parameters, not from training: for FLUX the card sets 15 steps, guidance scale 3.5 and 512×512.
  — <https://huggingface.co/v-gen-ai/flux-calibri-gates>
- When training, first start the HPSv3 or Q-Align reward server; the main training script without the chosen reward service is not a reproducible run.
  — <https://github.com/v-gen-ai/Calibri>
- Choose the search granularity by task: block scaling about 57 parameters, layer scaling about 76, gate scaling about 114.
  — <https://github.com/v-gen-ai/Calibri>
- Check the calibration on your own validation dataset: running inference without `--prompt` generates validation images and computes reward metrics.
  — <https://github.com/v-gen-ai/Calibri>

## Superseded by this

- 2026-04-13 — for FLUX.1-dev and Qwen-Image, the assumption that Calibri can only be obtained through your own CMA-ES calibration is outdated: ready calibration weights have been published.
- 2026-07-29 — arXiv v1 of 2026-03-25 was replaced by revision v2; the content of changes between versions is not disclosed in the sources reviewed.

## Still unknown

- 2026-03-29 — the Hugging Face collection, updated 2026-03-27, clarifies that the release consisted of `v-gen-ai/flux-calibri-gates` (12B) and `v-gen-ai/qwen-calibri` (20B); arXiv v1 is dated 2026-03-25. Sources: https://huggingface.co/collections/v-gen-ai/calibri-models; https://arxiv.org/abs/2603.24800.
- 2026-04-13 — open calibration weights for FLUX.1-dev and Qwen-Image. Source: https://github.com/v-gen-ai/Calibri.
- 2026-07-29 — arXiv v2 updated the paper; the reviewed record gives no list of substantive differences from v1. Source: https://arxiv.org/abs/2603.24800.
- The auto-generated Diffusers snippet in the Qwen card differs from the separate Guide to run section: the second specifies `makriot/qwen-calibri`, `custom_pipeline` and `trust_remote_code=True`. It cannot be confirmed from the reviewed sources which of the two paths is currently canonical.

## Sources

| source | title | read |
|---|---|---|
| https://v-gen-ai.github.io/Calibri-page/ | Calibri: Parameter-Efficient Calibration of Diffusion Transformers | 2026-09-05 |
| https://github.com/v-gen-ai/Calibri | v-gen-ai/Calibri — official implementation and README | 2026-09-05 |
| https://huggingface.co/collections/v-gen-ai/calibri-models | Calibri models — v-gen-ai Collection | 2026-09-05 |
| https://huggingface.co/v-gen-ai/flux-calibri-gates | v-gen-ai/flux-calibri-gates model card | 2026-09-05 |
| https://huggingface.co/v-gen-ai/qwen-calibri | v-gen-ai/qwen-calibri model card | 2026-09-05 |
| https://arxiv.org/abs/2603.24800 | Calibri: Enhancing Diffusion Transformers via Parameter-Efficient Calibration | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:calibri`, thread `calibri`, 1 dated events 2026-03-29 → 2026-03-29.
- **Practical note:** From 2026-03-29, practitioners should use the linked project page, repository, and Hugging Face collection as the starting points for evaluating Calibri; exact version and usage guidance remain unverified.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
