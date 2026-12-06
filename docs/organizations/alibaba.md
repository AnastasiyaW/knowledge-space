---
title: Alibaba — Generative-model research
category: organizations
tags: [alibaba, alibaba:mofusion, alibaba_latent_to_pixel, generative-model-research, humanomniv2, organization]
aliases: ["Alibaba"]
---

# Alibaba — Generative-model research

**Development line:** `organization:alibaba` · thread `generative-model-research`  
**Events:** 3 dated, 2022-12-11 → 2026-08-23 · **Researched:** 2026-09-03 · confidence: medium

## What it is

Alibaba is not a single AI tool but a set of research results for R&D teams: — MoFusion — a diffusion model for text-to-motion, motion completion and blending of control signals. — HumanOmniV2 — an open-weight model for reasoning over images, video and audio with full context taken into account. — Latent-to-pixel — a training recipe for a text-to-image model: first latent space, then pixel space. Limit: of these three works, only HumanOmniV2 has published code, weights and an evaluation workflow; the card lists 9B BF16 and no hosted inference provider. Verdict: HumanOmniV2 can be taken for a local research run; the other two works serve as research foundations, not as a ready replacement for a production tool.

## Development line

- **2022-12-11 — Alibaba development line recorded the MoFusion project.** On 2022-12-11, the Alibaba development line recorded a link to the MoFusion project. This is treated as a material research-development checkpoint because the sealed evidence identifies a named project artifact. The supplied evidence does not establish the original post's wording, authorship, or deployment status.
- **2025-07-09 — Alibaba development line recorded HumanOmniV2 research resources.** On 2025-07-09, the Alibaba development line recorded links to HumanOmniV2 research resources, including a paper page and source repository. This is treated as a material checkpoint because the dated links identify a named research artifact with associated code. The sealed evidence does not establish the original post's wording, authorship, technical claims, or release status.
- **2026-08-23 — Alibaba development line recorded a Latent-to-Pixel paper.** On 2026-08-23, the Alibaba development line recorded a link to a Latent-to-Pixel paper. This is treated as a material research checkpoint in the generative-model line, rather than as a product-release claim. The supplied evidence does not establish the original post's wording, authorship, technical claims, or availability.

## What changed

Alibaba — the lines develop in parallel, not as sequential versions of one product. — 2022-12-11: MoFusion proposed a single pretrained diffusion Transformer for motion synthesis tasks, with cross-attention for different controls and a skeleton adapter. — 2025-07-09: HumanOmniV2 added context-first omni-modal reasoning: contextual and logical rewards, IntentBench, and an open research stack for video/audio/image tasks. — 2026-08-23: work on pixel-space diffusion showed that direct large-scale pre-training in pixels converges more slowly; a latent-to-pixel transition during post-training was proposed, with a claimed end-to-end inference speed-up of 3.18–4.75 times. — Found today, 2026-09-03: the MoFusion repository is archived and read-only; HumanOmniV2 publishes weights, code and data; for paper 2608.16887, no model, dataset or Space was linked at the time of checking.

## How to use this

As of 2026-08-23, practitioners tracking Alibaba should treat the dated MoFusion, HumanOmniV2, and Latent-to-Pixel artifacts as a research lineage and verify each paper or repository directly before using it as implementation or deployment guidance.

1. If you need a working artifact from this line, start with HumanOmniV2: clone the author's repository and get the weights via its links to Hugging Face or ModelScope.
  — <https://github.com/HumanMLLM/HumanOmniV2>
2. For reproducible evaluation, download IntentBench, Daily-Omni and WorldSense, specify the video paths and run the supplied distributed evaluation; the example uses 8 processes.
  — <https://github.com/HumanMLLM/HumanOmniV2>
3. For training, download the long-CoT data and the named sets, set the JSON and video paths in the YAML configs, then run SFT, Stage 1 RL and Stage 2 RL in the documented order.
  — <https://github.com/HumanMLLM/HumanOmniV2>
4. For new text-to-image R&D, use latent-space pre-training, then adapt the model to pixel space separately; this is a training recipe, not a published ready inference endpoint.
  — <https://arxiv.org/pdf/2608.16887>

## Best practices

- For video/audio reasoning, first form the full multimodal context, then answer: the work specifically targets missed visual and audio signals.
  — <https://arxiv.org/pdf/2506.21277>
- Do not evaluate HumanOmniV2 on one convenient example: use IntentBench together with Daily-Omni and WorldSense, after checking the video paths in advance.
  — <https://github.com/HumanMLLM/HumanOmniV2>
- Separate the rights to code, weights and video: code and model are declared under Apache-2.0, while self-assembled videos carry CC BY-NC-SA 4.0.
  — <https://huggingface.co/PhilipC/HumanOmniV2>
- Treat IntentBench as a separate non-commercial/no-derivatives set and check the permissibility of use before training or commercial application.
  — <https://huggingface.co/datasets/PhilipC/IntentBench>
- For latent-to-pixel, do not carry the noise scale over as a theoretical constant: the authors got the best result at gamma=2 in their setup and explicitly require empirical calibration.
  — <https://arxiv.org/pdf/2608.16887>

## Superseded by this

- 2023-02-28 — the assumption that MoFusion is an actively supported official implementation path is obsolete: the repository is archived and read-only.
- 2025-07-01 — the state of HumanOmniV2 as "only the paper and part of the code" was replaced by published training and evaluation code, weights, IntentBench and training data.
- It is not established that MoFusion, HumanOmniV2 and the latent-to-pixel work replace each other: these are different tasks and modalities, so migration between them is not an upgrade path.

## Still unknown

- MoFusion, HumanOmniV2 and the pixel-space work are linked by a common Alibaba affiliation, but the primary sources show no single model, API or product roadmap connecting them.
- For paper 2608.16887, no official code, weights, dataset or serving endpoint was found; practical reproducibility requires independent implementation.
- HumanOmniV2 has a published training and evaluation workflow, but no author end-user inference quickstart; the generic Transformers snippet on Hugging Face was not independently run.
- The current compatibility of the archived MoFusion with modern dependencies and its suitability for production are not confirmed.

## Sources

| source | title | read |
|---|---|---|
| https://ofa-sys.github.io/MoFusion/ | MoFusion: Pretrained Diffusion Models for Unified Human Motion Synthesis | 2026-09-03 |
| https://github.com/OFA-Sys/MoFusion | OFA-Sys/MoFusion | 2026-09-03 |
| https://arxiv.org/pdf/2212.02837 | Pretrained Diffusion Models for Unified Human Motion Synthesis | 2026-09-03 |
| https://huggingface.co/papers/2506.21277 | Paper page — HumanOmniV2: From Understanding to Omni-Modal Reasoning with Context | 2026-09-03 |
| https://arxiv.org/pdf/2506.21277 | HumanOmniV2: From Understanding to Omni-Modal Reasoning with Context | 2026-09-03 |
| https://github.com/HumanMLLM/HumanOmniV2 | HumanMLLM/HumanOmniV2 | 2026-09-03 |
| https://huggingface.co/PhilipC/HumanOmniV2 | PhilipC/HumanOmniV2 | 2026-09-03 |
| https://huggingface.co/datasets/PhilipC/IntentBench | PhilipC/IntentBench | 2026-09-03 |
| https://huggingface.co/papers/2608.16887 | Paper page — An Empirical Study of Training Pixel-Space Text-to-Image Diffusion Models | 2026-09-03 |
| https://arxiv.org/pdf/2608.16887 | An Empirical Study of Training Pixel-Space Text-to-Image Diffusion Models | 2026-09-03 |

## Agent brief {#agent-brief}

- **Subject:** `organization:alibaba`, thread `generative-model-research`, 3 dated events 2022-12-11 → 2026-08-23.
- **Practical note:** As of 2026-08-23, practitioners tracking Alibaba should treat the dated MoFusion, HumanOmniV2, and Latent-to-Pixel artifacts as a research lineage and verify each paper or repository directly before using it as implementation or deployment guidance.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
