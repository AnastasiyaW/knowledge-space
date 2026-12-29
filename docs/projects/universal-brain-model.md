---
title: "Universal Brain Model"
category: "projects"
date: 2026-12-09
tags: ["meta-fair-universal-brain-model", "project", "universal-brain-model"]
aliases: ["Universal Brain Model"]
---

# Universal Brain Model

**Development line:** project:universal-brain-model · thread meta-fair-universal-brain-model  
**Last event:** 2026-12-09 · 1 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Universal Brain Model is a pretrained research encoder for neuroscience practitioners who work with EEG, MEG, iEEG, fMRI or fNIRS recordings. It offers:

- modality-specific input processing
- shared neural representations
- tutorial decoding tasks

Released encoder sizes run from 1.6M to 85M parameters. The 308M Large model is not released yet. It is a reproducible research component, not evidence for clinical decision-making.

## Development line

- **2026-12-09 — Universal Brain Model XTiny released for multi-sensor brain signal decoding.** On 2026-12-09 the Universal Brain Model (XTiny) was announced. It is a unified masked-autoencoder encoder pretrained on 113,000 hours of public neural recordings, and it decodes EEG, MEG, iEEG, fMRI and fNIRS signals. XTiny has 6 layers, width 128 and 1.6M encoder parameters. The larger family version reportedly achieved the top overall score on five NeuralBench device benchmarks. Weights, code and a paper are linked.
  - The release has four v0.1 checkpoint sizes, not XTiny alone: XTiny, Tiny, Small and Base. The released checkpoints were trained on a subset of the pretraining studies. The 308M-parameter Large model was not available. (2026-12-09) — <https://insidebci.com/research/2026-12-09-meta-universal-brain-model-eeg-meg-ieeg-fmri-fnirs-neuralbench-fair/>

## What changed

The public v0.1 package now has XTiny, Tiny, Small and Base checkpoints, code, tutorials and a technical report. The published checkpoints were trained on only a subset of the stated pretraining studies. The Large checkpoint is still to come.

## How to use this

1. Install Python 3.12 or later, then install the package with `pip install universal-brain`.
  — <https://github.com/facebookresearch/universal-brain>
2. Pick a released model size and the recording modality, then load its processor and encoder.
  — <https://github.com/facebookresearch/universal-brain>
3. Process recordings with the documented sampling, filtering, scaling, windowing and channel metadata for that modality. Do this before producing embeddings or training a downstream probe.
  — <https://github.com/facebookresearch/universal-brain>
4. Start with the provided notebooks, or evaluate a chosen checkpoint through NeuralBench on held-out data that fits the intended task.
  — <https://github.com/facebookresearch/universal-brain>

## Best practices

- Pin the Hugging Face revision when reproducing an experiment, and record the exact checkpoint size and modality.
  — <https://github.com/facebookresearch/universal-brain>
- Follow the documented preprocessing and spatial metadata requirements for each modality. Do not pass raw tensors as if the modalities were interchangeable.
  — <https://github.com/facebookresearch/universal-brain>
- Keep the released v0.1 checkpoints apart from the unreleased Large benchmark model. Do not present the benchmark result as independent validation.
  — <https://insidebci.com/research/2026-12-09-meta-universal-brain-model-eeg-meg-ieeg-fmri-fnirs-neuralbench-fair/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independently published replication or practitioner report was found for the released checkpoints.
- The share of the training hours behind the released v0.1 checkpoints is not disclosed.
- The release date and license terms for Universal Brain Model Large are not disclosed.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/facebookresearch/universal-brain | GitHub - facebookresearch/universal-brain: Universal Brain Model: a single foundation model for EEG, MEG, iEEG, fMRI and fNIRS | 2026-12-10 |
| https://insidebci.com/research/2026-12-09-meta-universal-brain-model-eeg-meg-ieeg-fmri-fnirs-neuralbench-fair/ | Meta releases one AI model that reads five kinds of brain recordings | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:universal-brain-model, thread meta-fair-universal-brain-model, 1 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
