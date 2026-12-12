---
title: "LISA interpretable brain-signal decoder"
category: "projects"
date: 2026-12-11
tags: ["lisa-interpretable-brain-decoder", "lisa-interpretable-brain-decoder-research", "project"]
aliases: ["LISA interpretable brain-signal decoder"]
---

# LISA interpretable brain-signal decoder

LISA interpretable brain-signal decoder is a compact MEG-to-audio retrieval model for researchers studying perceived speech.

**Development line:** project:lisa-interpretable-brain-decoder · thread lisa-interpretable-brain-decoder-research  
**Last event:** 2026-12-11 · 2 dated since 2026-12-11 · **Researched:** 2026-12-12 · confidence: high

## What it is

LISA is built for neuroscience researchers who study perceived speech. It extracts interpretable spatial and temporal filters and retrieves a matching audio segment. It then tests stimulus-associated information with paired occlusion.

The reference result uses 3-second, 208-channel MEG windows and a 1,005-segment retrieval set. It is a reproducible research instrument for speech-perception analysis, not a general-purpose brain-computer-interface product.

## Development line

- **2026-12-11 — LISA: interpretability study of a brain-signal speech decoding network published in NeuroImage.** The neuro-interfaces group of AIRI and the HSE Center for Bioelectric Interfaces reported an interpretability study of a neural network that decodes heard speech from brain activity. The study identifies which acoustic properties drive its predictions. It was published in the journal NeuroImage.
- **2026-12-11 — LISA interpretability study of a brain-activity speech decoder published in NeuroImage.** Researchers from HSE's Center for Bioelectric Interfaces and AIRI's neural interfaces group analysed LISA, a network that decodes heard speech from brain activity. They identify which signal features and acoustic properties drive its predictions. The work was published in the journal NeuroImage.
- **2026-12-11 — other reporting on this date.**
  - The official project describes the task as retrieval from 3-second, 208-channel MEG segments, with 25 interpretable spatiotemporal branches and two residual convolutional blocks. It reports 39.75 \+/- 0.34% Top-1 and 70.4% Top-10 retrieval among 1,005 candidate speech segments. These are retrieval metrics, not free-form speech transcription accuracy. (2026) — <https://ivsemenkov.github.io/LISA/>
  - The official project reports that paired MEG occlusion found significant positive effects for 15 of 19 tested stimulus features. Silence, sound intensity, vowels and acoustic onsets are among the largest. Effect sizes cannot be compared directly as encoding strength, because the feature masks differ in duration and coverage. (2026) — <https://ivsemenkov.github.io/LISA/>

## What changed

LISA now has an interpretable MEG-to-audio retrieval study. It links decoder predictions to source-space patterns, temporal filters and tested acoustic features, and it is published in NeuroImage.

## How to use this

1. Install the documented LISA environment and download MEG-MASC with its ICA solutions. Align the story audio and transcripts, and prepare normalized MEG and Wav2Vec2 inputs. Then train the reference 25-branch, two-block model with lisa-train.
  — <https://github.com/ivsemenkov/LISA>
2. For a new experiment, start with the synthetic classification notebook. Or supply dataset-specific sensor coordinates, temporal settings that fit the sampling rate, subject indices where applicable, and a task-specific loss.
  — <https://github.com/ivsemenkov/LISA/blob/main/documentation/ADAPTING.md>

## Best practices

- Use the cleaned-data preparation path to reproduce the results. The raw-recording path was not used for the reported experiments and has not been tested end to end on the complete dataset.
  — <https://github.com/ivsemenkov/LISA>
- Keep the preprocessing scaler sidecar when interpreting physiology or source patterns, because the analysis restores physical sensor scaling from it.
  — <https://github.com/ivsemenkov/LISA>
- Plan for the preparation peak of about 300 GB, and for the split between CPU-only use and GPU-assisted training, before reproducing the full study.
  — <https://github.com/ivsemenkov/LISA>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independently verified practitioner discussion, issue report or comparison with alternatives was found.
- The public materials do not establish clinical validity, real-time use, or applicability to imagined or internally generated speech.
- The two reviewed entries appear to describe the same same-day publication, not separate developments.

## Sources

| source | title | read |
|---|---|---|
| https://ivsemenkov.github.io/LISA/ | Interpretable MEG Decoding of Perceived Speech: Source-Space Patterns and the Stimulus Features That Drive Retrieval \| LISA | 2026-12-12 |
| https://github.com/ivsemenkov/LISA | GitHub - ivsemenkov/LISA: Compact and interpretable MEG-to-audio retrieval with explicit spatial and temporal filters. | 2026-12-12 |
| https://github.com/ivsemenkov/LISA/blob/main/documentation/ADAPTING.md | LISA/documentation/ADAPTING.md at main · ivsemenkov/LISA · GitHub | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:lisa-interpretable-brain-decoder, thread lisa-interpretable-brain-decoder-research, 2 dated events 2026-12-11 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
