---
title: "Gemini"
category: "projects"
date: 2026-12-11
tags: ["gemini", "gemini-development", "gemini-transcribe-1", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash"]
---

# Gemini

Gemini is Google's model family; Gemini Transcribe 1 and Transcribe Live 1 are its speech-to-text models for developers.

**Development line:** project:gemini-transcribe-1 · thread gemini-development  
**Last event:** 2026-12-11 · 9 dated since 2024-02-16 · **Researched:** 2026-12-12 · confidence: high

## What it is

Gemini Transcribe 1 and Gemini Transcribe Live 1 are Google speech-to-text models for developers and businesses that handle recorded audio or live calls. Use the batch model for files and the live model for incremental captions or voice-agent input.

Abilities:

- Batch transcription: audio up to eight hours.
- Streaming transcription: live connections, with their own session limits.
- Custom vocabulary.
- Language detection.
- Timestamps.
- Speaker diarization, limited.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** On 2024-02-16, Google linked an official Technology & AI blog item about Gemini as a next-generation model. It is a first-party announcement of model development. The link alone does not show the exact features or availability.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** On 2024-12-12, a Google AI Studio Live page was linked for the Gemini line. It points to a live-interaction surface in the developer environment. The URL does not show the exact model, the API or the launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** On 2026-03-03, Google AI Studio linked Gemini 3.1 Flash-Lite Preview next to official pricing documentation for that preview. This is a real step in availability and pricing for the developer model line. The links do not show quotas, regions or final-release status.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** On 2026-04-10, Google linked an official Gemini app announcement about 3D models and charts, together with the Gemini app. It records a new capability in the app. The URLs do not show how it was built or which accounts got it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** On 2026-04-16, Google linked a Gemini page made for Mac. It extends the product to the desktop. The URL does not show the supported macOS versions, the rollout scope or the feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** On 2026-08-14, Google linked an official announcement of Gemini 3.7 Flash and an AI Studio prompt URL that selects that model. This is a model release and a step in developer availability. The links do not show the model's final status, its limits or regional availability.
- **2026-12-11 — Google releases Gemini Transcribe 1 and Transcribe Live 1 speech models.** Google announced two Gemini speech transcription models. Transcribe 1 handles long recordings: up to 8 hours, 93 languages, word-level timestamps, up to 8 speakers, a custom vocabulary of 1,000 terms. Transcribe Live 1 streams from a microphone in real time: 88 languages, 8 or 16 kHz input, interim and final text. Both are in the Gemini API and AI Studio. Google plans to bring them to YouTube captions and Google apps.
- **2026-12-11 — Google releases Gemini Transcribe 1 speech recognition model.** On December 10, Google replaced its Gemini 3.5 Transcribe and older Chirp speech recognition models with Gemini Transcribe 1, released alongside Live 1 for real-time calls. The model is described as transcribing audio up to eight hours long and telling up to eight speakers apart. The source article also covers documented limitations and pricing.
- **2026-12-11 — Google releases Gemini Transcribe 1 speech recognition model.** On December 10, Google released Gemini Transcribe 1 as a replacement for Gemini 3.5 Transcribe and older Chirp models, paired with Gemini Live 1 for real-time call audio. The model is said to transcribe up to eight hours of audio and tell up to eight speakers apart. Its documented limitations may mean splitting long meetings.
- **2026-12-11 — other reporting on this date.**
  - Google's release post says the eight-speaker feature applies only to recordings under 15 minutes, not to every recording the eight-hour batch limit accepts. It names the intended live workload as cascaded voice agents and 8 kHz telephone calls. (2026-12-10) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/>
  - The platform documentation gives the model IDs to deploy: `gemini-transcribe-1` for prerecorded audio, and `gemini-transcribe-live-1` over the Gemini Live API for incremental interim and final transcripts. (2026-12-11) — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
  - A Chinese-language report confirms availability through the Gemini API, Google AI Studio and Gemini for business. It separates 88 supported languages for Live 1 from 93 for Transcribe 1. (2026-12-11) — <https://www.ithome.com/1/040/207.htm>

## What changed

Google transcription is now split in two: a batch model for recorded audio and a streaming model for live audio. The release adds explicit model IDs and a batch path for background processing. It also adds live interim and final results, and documented limits for diarization and long-running live sessions.

## How to use this

1. Send a prerecorded file to `gemini-transcribe-1` through GenerateContent. For long-form processing, use the Interactions API with `background=True`.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
2. For microphone input, connect to the Gemini Live API with `gemini-transcribe-live-1` and stream small audio chunks. Handle interim and final transcript messages separately.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
3. Wait for the Live API `setup_complete` message before sending audio. Enable session resumption when continuous streaming must run longer than one ten-minute connection.
  — <https://docs.cloud.google.cn/gemini/platform/models/gemini/transcribe-1>

## Best practices

- Use the batch model when you need word-level timestamps or speaker diarization. Live streaming does not provide those batch-only features.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
- Keep diarization jobs to 15 minutes or less. Longer recordings can truncate, over-split speakers or drift in timestamps.
  — <https://deepmind.google/models/model-cards/gemini-transcribe-1/>
- In SMART mode for live transcription, use manual endpointing, not automatic voice activity detection, so natural pauses do not cut a spoken thought short.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>

## What practitioners say

- One practitioner reported that `gemini-transcribe-1` was available and working for them, while `gemini-transcribe-live-1` was not yet available. Check access to both model IDs in your own account before committing to the live path. (2026-12-11)
  — <https://www.reddit.com/r/spokenly/comments/1yhvapy/waiting_for_this/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The secondary source that describes the replacement of Gemini 3.5 Transcribe and Chirp could not be opened, so no deprecation or migration claim is recorded as current guidance.
- Current pricing, quotas, regional access and retirement dates for earlier transcription models were not independently verified.
- The practitioner report is a single availability anecdote. It is not evidence of general availability or of an outage.

## Sources

| source | title | read |
|---|---|---|
| https://deepmind.google/models/model-cards/gemini-transcribe-1/ | Gemini Transcribe 1 & Gemini Transcribe Live 1 - Model Card — Google DeepMind | 2026-12-12 |
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/ | Gemini Transcribe 1: Higher-accuracy AI speech-to-text | 2026-12-12 |
| https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1 | Gemini Transcribe 1 \| Gemini platform \| Google Cloud Documentation | 2026-12-12 |
| https://docs.cloud.google.cn/gemini/platform/models/gemini/transcribe-1 | Gemini Transcribe 1 \| Gemini platform \| Google Cloud Documentation | 2026-12-12 |
| https://www.ithome.com/1/040/207.htm | 谷歌发布 2 款 Gemini AI 转录模型：可处理 8 小时录音，为每个词添加时间戳 | 2026-12-12 |
| https://www.reddit.com/r/spokenly/comments/1yhvapy/waiting_for_this/ | Waiting for this... : r/spokenly | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-transcribe-1, thread gemini-development, 9 dated events 2024-02-16 → 2026-12-11.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
