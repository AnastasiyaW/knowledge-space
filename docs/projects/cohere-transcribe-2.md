---
title: "Cohere Transcribe"
category: "projects"
date: 2026-12-07
tags: ["cohere-transcribe", "cohere-transcribe-2", "project"]
aliases: ["Cohere Transcribe"]
---

# Cohere Transcribe

Cohere Transcribe 2 is an open-weight speech-to-text family in 2B and 450M Nano sizes, for transcription, word timing and language detection.

**Development line:** project:cohere-transcribe-2 · thread cohere-transcribe  
**Last event:** 2026-12-07 · 3 dated since 2026-03-27 · **Researched:** 2026-12-08 · confidence: high

## What it is

Cohere Transcribe 2 is a two-model speech-recognition family for teams that need speech-to-text, word timing, language detection or forced alignment. It comes as a 2B full model and a 450M Nano model.

- 14 languages
- verbatim and clean transcript modes
- Apache-2.0 weights

Neither model streams token by token, and neither takes a custom vocabulary prompt. It works as a self-hosted or API option when the language coverage fits and the audio is processed offline.

## Development line

- **2026-03-27 — Cohere publishes Cohere Transcribe model resources.** On 2026-03-27, Cohere published a blog page, a Hugging Face model repository and a demonstration space. The linked Model Vault page also places the project within Cohere's model-access offering.
- **2026-12-07 — Cohere releases Transcribe 2 open-weight speech recognition models.** Cohere released two open-weight speech recognition models, Transcribe 2 and Transcribe 2 Nano. They reportedly top open-weight speech recognition benchmarks.
- **2026-12-07 — Cohere releases Transcribe 2 speech-to-text models.** The Transcribe 2 family has a full-sized model and a nano variant, both under the Apache 2.0 license. Simon Willison published a web app built with Claude that runs both models. It adds live transcription by re-processing audio up to a 20-second cap.
- **2026-12-07 — other reporting on this date.**
  - The released checkpoints are `cohere-transcribe-2.0` (2B parameters) and `cohere-transcribe-2.0-nano` (450M parameters). Both cover 14 languages under Apache-2.0. Cohere's model card reports 4.39% WER for the full model across seven public Open ASR Leaderboard English sets. (2026-12-07) — <https://huggingface.co/CohereLabs/cohere-transcribe-2.0>
  - The local web app takes uploaded or microphone audio and can compare either checkpoint or both. Its live mode is an app-level workaround: it detects pauses and repeatedly transcribes a growing clip capped at 20 seconds. Earlier words can therefore be revised. (2026-12-07) — <https://simonwillison.net/2026/Dec/7/transcribe-2/>

## What changed

Cohere Transcribe 2 replaced the earlier Cohere Transcribe generation with full and Nano checkpoints. It adds:

- word-level timestamps
- automatic language detection
- clean or verbatim transcript modes
- forced alignment

## How to use this

1. Hosted: send an audio file to Cohere's Audio Transcriptions API with `cohere-transcribe-2.0` or `cohere-transcribe-2.0-nano`. Request `verbose_json` and word timestamps when you need timing.
  — <https://docs.cohere.com/changelog/transcribe-2>
2. Local inference: load `CohereLabs/cohere-transcribe-2.0` through the documented Transformers ASR pipeline, then pass audio to the pipeline.
  — <https://huggingface.co/CohereLabs/cohere-transcribe-2.0>
3. Local comparison interface on macOS: install the demonstration app's documented Python and ffmpeg dependencies, then run it with either checkpoint.
  — <https://github.com/simonw/cohere-transcribe-ui>

## Best practices

- Pass a known language for clips shorter than four seconds. Use automatic detection for longer clips, or when code-switching or dialect variation is expected.
  — <https://huggingface.co/CohereLabs/cohere-transcribe-2.0>
- Use the full model for frequent code-switching or maximum accuracy. Evaluate Nano where lower compute demand matters.
  — <https://huggingface.co/CohereLabs/cohere-transcribe-2.0>
- Treat live transcription as segmented offline processing, unless the serving stack adds voice-activity-detection segmentation over WebSockets.
  — <https://huggingface.co/CohereLabs/cohere-transcribe-2.0>

## What practitioners say

- One practitioner found the local interface useful for comparing both models. The rolling-window live mode can revise earlier words as more audio arrives. (2026-12-07)
  — <https://simonwillison.net/2026/Dec/7/transcribe-2/>

## Superseded by this

- Guidance to use `cohere-transcribe-03-2026` for general Cohere transcription is superseded. Switch the model parameter to either Transcribe 2 checkpoint; existing request shapes stay compatible.
  — <https://docs.cohere.com/changelog/transcribe-2>
- Using a dedicated Cohere Arabic transcription model for premium Arabic performance is superseded by Transcribe 2 or Nano, according to Cohere's published leaderboard comparison.
  — <https://docs.cohere.com/changelog/transcribe-2>

## Still unknown

- The release material does not establish production accuracy for every domain, accent, audio quality or deployment stack. Reproduce the benchmarks on representative audio.
- The model card documents no native streaming, diarization, free-form prompting or custom vocabulary lists. External components may be needed for those.

## Sources

| source | title | read |
|---|---|---|
| https://docs.cohere.com/changelog/transcribe-2 | Announcing Cohere Transcribe 2 and Transcribe 2 Nano | 2026-12-08 |
| https://cohere.com/blog/transcribe-2 | Cohere Transcribe 2: Open-Weight Speech Recognition | 2026-12-08 |
| https://huggingface.co/CohereLabs/cohere-transcribe-2.0 | CohereLabs/cohere-transcribe-2.0 | 2026-12-08 |
| https://simonwillison.net/2026/Dec/7/transcribe-2/ | A web app for running live transcription through Cohere Transcribe 2 | 2026-12-08 |
| https://github.com/simonw/cohere-transcribe-ui | simonw/cohere-transcribe-ui | 2026-12-08 |
| https://www.unite.ai/zh-cn/cohere-releases-open-weight-transcribe-2-models-with-word-timestamps/ | Cohere 发布带有词级时间戳的开放权重 Transcribe 2 模型 | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:cohere-transcribe-2, thread cohere-transcribe, 3 dated events 2026-03-27 → 2026-12-07.
- **Practical note:** see the usage and practice sections above, including their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
