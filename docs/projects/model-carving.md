---
title: "Model Carving: model-carving-training-transformers — Model Carving Training Transformers"
category: "projects"
date: 2026-11-29
tags: ["model-carving", "model-carving-training-transformers", "project"]
aliases: ["Model Carving: model-carving-training-transformers"]
---

# Model Carving: model-carving-training-transformers — Model Carving Training Transformers

**Development line:** project:model-carving · thread model-carving-training-transformers  
**Last event:** 2026-11-29 · 1 dated since 2026-11-29 · **Researched:** 2026-11-30 · confidence: high

## What it is

Model Carving is research code and a pretraining method for researchers evaluating training-time architecture search in Transformers.

It learns Transformer weights and a static, pruned topology together.

- Attention and MLP sublayers can be gated.
- Gates that reach zero during training can be removed.
- The remaining graph can be compiled.
- Standard and looped Transformers are supported.

Reported experiments cover standard models from 140M to 2.7B parameters and looped models from 140M to 1.3B. The public implementation expects Python 3.11, JAX, CUDA 12, and pre-tokenized binary data.

Use it to evaluate a training-time architecture-search approach. It is not a drop-in inference optimizer for an already trained model.

## Development line

- **2026-11-29 — Model Carving: layer pruning during transformer training.** Model Carving proposes training transformers that compare each sublayer with the value of the extra training tokens its compute could buy. Sublayers are removed during training when their contribution to loss is smaller. Reported results: looped models save up to 1.71x training compute while keeping all parameters, while standard models save up to 34% inference FLOPs with little training gain over dense baselines.
  - The paper starts with an overparameterized, gated Transformer with learned residual connections. It evaluates standard 140M–2.7B and looped 140M–1.3B models. The reported up-to-1.7x compute comparison uses validation loss at equal training-compute accounting. It is not a measured reduction in wall-clock training time. (2026-11-20) — <https://arxiv.org/abs/2611.27962>

## What changed

Model Carving puts structured sublayer removal inside a single pretraining run. Learned gates are pressured using an estimate of the loss value of the training tokens their compute could buy. Zeroed sublayers are then removed, and the graph is recompiled.

The reported implementation and paper compare the resulting static model with full-depth, shallower, pruning, and distillation baselines at matched training compute.

## How to use this

1. Prepare a folder of tokenized data with `train.bin`, `val.bin`, and `byte\_lengths.npy` in the documented formats.
  — <https://github.com/KadenZheng/model-carving>
2. Install the documented Python 3.11 JAX/CUDA dependencies and choose a supplied standard or looped configuration.
  — <https://github.com/KadenZheng/model-carving>
3. Run the selected configuration as a full-depth baseline. Then rerun it with `--carving` to train with topology learning.
  — <https://github.com/KadenZheng/model-carving>
4. Inspect `metrics.jsonl` and `carved.json`. Use checkpoints and `--resume` for an interrupted run.
  — <https://github.com/KadenZheng/model-carving>

## Best practices

- Compare carved and baseline runs at the same total training-FLOP budget. The claimed loss advantage is defined under that accounting.
  — <https://arxiv.org/abs/2611.27962>
- Treat the final carved graph as a static model and measure it in the target inference setting. The paper recompiles after zeroed gates instead of relying on sparse execution at inference.
  — <https://arxiv.org/abs/2611.27962>
- Keep the baseline and carved runs under the same supplied configuration. Retain `carved.json` with the result so the kept sublayers are auditable.
  — <https://github.com/KadenZheng/model-carving>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The available public evidence is a recent paper and a one-commit research repository. It does not establish reproduction by independent users or production-scale training results.
- The sources do not establish support for adapting an already trained third-party model, changing attention-head counts or widths, or avoiding a full pretraining run.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2611.27962 | Model Carving: Training Transformers That Optimize Their Own Topology | 2026-11-30 |
| https://github.com/KadenZheng/model-carving | KadenZheng/model-carving | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:model-carving, thread model-carving-training-transformers, 1 dated events 2026-11-29 → 2026-11-29.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
