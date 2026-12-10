---
title: "Meta FAIR Universal Brain Model"
category: "projects"
date: 2026-12-09
tags: ["meta-fair-universal-brain-model", "meta-fair-universal-brain-model-release", "project"]
aliases: ["Meta FAIR Universal Brain Model"]
---

# Meta FAIR Universal Brain Model

Meta FAIR Universal Brain Model is an open multimodal encoder for neuroscience researchers working with EEG, MEG, intracranial EEG, fMRI and fNIRS.

**Development line:** project:meta-fair-universal-brain-model · thread meta-fair-universal-brain-model-release  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: high

## What it is

Meta FAIR Universal Brain Model is a multimodal encoder for neuroscience researchers working with EEG, MEG, intracranial EEG, fMRI and fNIRS. It supplies pretrained encoders, code, tutorials and NeuralBench evaluation.

The released Base encoder has 85 million parameters. The 308 million parameter Large model is not yet released. Use it for research feature extraction or task adaptation, not for clinical decisions.

## Development line

- **2026-12-09 — Meta FAIR releases universal human brain foundation model.** Meta FAIR released a universal brain foundation model trained on 113k hours of recordings from 526 public studies (over 35k people) across EEG, MEG, intracranial EEG, fMRI and fNIRS. It reports better epilepsy seizure detection and sleep staging than prior baselines. It shows scaling behavior up to 308M parameters. Code, weights and benchmark are open.
- **2026-12-09 — Meta FAIR releases universal human brain foundation model.** On 2026-12-09, Meta FAIR released a universal brain foundation model trained on 113k hours of recordings from 526 public studies across EEG, MEG, intracranial EEG, fMRI and fNIRS. Benchmark gains over prior methods are reported, for example in seizure detection and sleep staging. An observed scaling law is reported up to 308M parameters. Code, weights and benchmark are stated as open.
- **2026-12-09 — further detail from the same date.**
  - The public release has four checkpoint sizes, from xtiny to Base. The largest released encoder is Base at 85 million parameters. The 308 million parameter Large model is described as coming soon. Released checkpoints were trained on only a subset of the pretraining studies. (2026-12-09) — <https://insidebci.com/research/2026-12-09-meta-universal-brain-model-eeg-meg-ieeg-fmri-fnirs-neuralbench-fair/>

## What changed

Code and initial checkpoints are now available for one encoder architecture across five brain-recording modalities. The release has xtiny through Base encoders, tutorials and NeuralBench integration. The reported 308 million parameter Large result is still a future checkpoint, not a download.

## How to use this

1. Install the package with Python 3.12 or later. Then pick a released model size and one supported recording modality.
  — <https://github.com/facebookresearch/universal-brain>
2. Run the matching processor on an MNE-readable recording, or on a CIFTI fMRI recording in fs\_LR space. Do this before loading the encoder for that modality.
  — <https://huggingface.co/facebook/universal-brain-base>
3. Use the encoder tokens as frozen features, or fine-tune them for classification, regression or retrieval. Pin a Hub revision so evaluation stays reproducible.
  — <https://huggingface.co/facebook/universal-brain-base>
4. Evaluate the chosen checkpoint on NeuralBench with its modality-specific model entry. Do this before comparing it with another model.
  — <https://huggingface.co/facebook/universal-brain-base>

## Best practices

- Use the supplied processor, so preprocessing matches pretraining. Do not pass unnormalised signals straight to the encoder.
  — <https://huggingface.co/facebook/universal-brain-base>
- Validate on the target population, device and task before use, because benchmark results vary across modalities and tasks.
  — <https://huggingface.co/facebook/universal-brain-base>
- Treat the release as research infrastructure. It is not a basis for diagnosis, monitoring, individual decisions or mental-state inference.
  — <https://huggingface.co/facebook/universal-brain-base>

## What practitioners say

- Users discussing the release raise privacy and consent concerns about interpreting brain data. They caution that it is not a clinically approved diagnostic system. (2026-12-10)
  — <https://www.reddit.com/r/STEW_ScTecEngWorld/comments/1yh1i02/meta_releases_one_ai_model_that_reads_five_kinds/>

## Superseded by this

- The assumption that the 308 million parameter Large model is already in the downloadable release is obsolete. The documentation marks it as coming soon.
  — <https://huggingface.co/facebook/universal-brain-base>

## Still unknown

- The two dated events share the same date and scope, and public evidence does not show a substantive difference between them.
- The release materials give no date or licence for the planned 308 million parameter Large checkpoint.
- No independently reproduced NeuralBench results were found.

## Sources

| source | title | read |
|---|---|---|
| https://aidemos.atmeta.com/universal-brain/blog/ | Universal Brain Model \| Meta FAIR | 2026-12-10 |
| https://github.com/facebookresearch/universal-brain | GitHub - facebookresearch/universal-brain: Universal Brain Model: a single foundation model for EEG, MEG, iEEG, fMRI and fNIRS | 2026-12-10 |
| https://huggingface.co/facebook/universal-brain-base | facebook/universal-brain-base · Hugging Face | 2026-12-10 |
| https://insidebci.com/research/2026-12-09-meta-universal-brain-model-eeg-meg-ieeg-fmri-fnirs-neuralbench-fair/ | Meta releases one AI model that reads five kinds of brain recordings \| Inside BCI | 2026-12-10 |
| https://www.reddit.com/r/STEW_ScTecEngWorld/comments/1yh1i02/meta_releases_one_ai_model_that_reads_five_kinds/ | Meta releases one AI model that reads five kinds of brain recordings : r/STEW\_ScTecEngWorld | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:meta-fair-universal-brain-model, thread meta-fair-universal-brain-model-release, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
