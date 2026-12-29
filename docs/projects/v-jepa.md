---
title: V-JEPA
category: projects
date: 2026-03-20
tags: [project, v-jepa]
aliases: ["V-JEPA"]
---

# V-JEPA

**Development line:** `project:v-jepa` · thread `v-jepa`  
**Last event:** 2026-03-20 · 1 dated since 2026-03-20 · **Researched:** 2026-09-05 · confidence: high

## What it is

V-JEPA is Meta's family of PyTorch models for developers of video understanding and robotics. — it extracts representations from video without manual labelling; — it predicts actions and states in latent space; — V-JEPA 2-AC adds action-conditioned planning for manipulators; — V-JEPA 2.1 focuses on spatially and temporally consistent dense features. The 2.1 line: ViT-B 80M, ViT-L 300M, ViT-g 1B and ViT-G 2B parameters at 384 px. Verdict: for new segmentation, depth, tracking and video-feature tasks, start with V-JEPA 2.1; 2-AC is needed only to reproduce the research robotics pipeline.

## Development line

- **2026-03-20 — V-JEPA was linked to the V-JEPA 2 repository.** A family of dense video/image encoders with Dense Predictive Loss, deep self-supervision and multimodal tokenizers; the primary announcement in the README is dated 2026-03-16, and the article was published 2026-03-15.

## What changed

2026-03-20 — V-JEPA 2.1 was available in the V-JEPA repository: a family of dense video/image encoders with Dense Predictive Loss, deep self-supervision and multimodal tokenizers; the primary announcement in the README is dated 2026-03-16, and the article was published 2026-03-15. 2025-06-11 — Meta presented V-JEPA 2, a 1.2B-parameter video world model, and V-JEPA 2-AC: an action-conditioned variant fine-tuned on less than 62 hours of unlabelled DROID video for zero-shot pick-and-place. 2026-03-15 — the V-JEPA 2.1 article added four checkpoint sizes from 80M to 2B and claimed improvements on dense tasks, including 0.307 RMSE on NYUv2 and 77.7% on Something-Something-V2.

## How to use this

As of 2026-03-20, practitioners should treat the linked facebookresearch/vjepa2 repository as the recorded implementation reference for this V-JEPA line; the sealed evidence alone does not justify operational guidance beyond that.

1. Install PyTorch, timm and einops; for local runs a PyTorch build with CUDA is preferred.
  — <https://github.com/facebookresearch/vjepa2/blob/main/README.md>
2. Load the preprocessor and the required 2.1 backbone via torch.hub; for a smaller resource start with vjepa2_1_vit_base_384, for maximum quality with gigantic.
  — <https://github.com/facebookresearch/vjepa2/blob/main/README.md>
3. Run video through the encoder and train a light head or linear probe for your downstream task; the ready demo shows inference on video.
  — <https://github.com/facebookresearch/vjepa2/blob/main/README.md>
4. For a robotics experiment, use V-JEPA 2-AC with image goals and model-predictive control; this is a separate action-conditioned checkpoint, not an ordinary 2.1 encoder.
  — <https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/>

## Best practices

- Choose V-JEPA 2.1 for dense representations: the release specifically changes the objective and tokenizer for spatio-temporal consistency, not just increases the model size.
  — <https://arxiv.org/abs/2603.14482>
- Match the checkpoint size to the task and resources: 2.1 variants at 384 px are available in 80M, 300M, 1B and 2B.
  — <https://github.com/facebookresearch/vjepa2/blob/main/README.md>
- On macOS, replace decord in advance: the base package does not support macOS; the authors do not pin one recommended fork.
  — <https://github.com/facebookresearch/vjepa2/blob/main/README.md>

## Superseded by this

- 2026-03-15 — for new dense video/image representation tasks, the earlier V-JEPA 2 is not the preferred starting point: V-JEPA 2.1 was released specifically to improve dense and temporally consistent features.
- 2026-03-15 — V-JEPA 2.1 must not be treated as a new robotics action-conditioned checkpoint: V-JEPA 2-AC remains a separate post-training branch of V-JEPA 2.

## Still unknown

- The official repository does not publish GitHub Releases; the 2026-03-20 step is confirmed as the presence of V-JEPA 2.1 in the repository, while the primary dates of the article and the README are 2026-03-15 and 2026-03-16 respectively.
- The official instructions show PyTorch Hub for V-JEPA 2.1, but the Transformers example in the README lists only V-JEPA 2 repositories; support for 2.1 through this route is not confirmed by the README.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/facebookresearch/vjepa2 | facebookresearch/vjepa2 — official repository | 2026-09-05 |
| https://github.com/facebookresearch/vjepa2/blob/main/README.md | V-JEPA 2 repository README | 2026-09-05 |
| https://arxiv.org/abs/2603.14482 | V-JEPA 2.1: Unlocking Dense Features in Video Self-Supervised Learning | 2026-09-05 |
| https://ai.meta.com/blog/v-jepa-2-world-model-benchmarks/ | Introducing the V-JEPA 2 world model and new benchmarks for physical reasoning | 2026-09-05 |
| https://ai.meta.com/research/publications/v-jepa-2-self-supervised-video-models-enable-understanding-prediction-and-planning/ | V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:v-jepa`, thread `v-jepa`, 1 dated events 2026-03-20 → 2026-03-20.
- **Practical note:** As of 2026-03-20, practitioners should treat the linked facebookresearch/vjepa2 repository as the recorded implementation reference for this V-JEPA line; the sealed evidence alone does not justify operational guidance beyond that.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
