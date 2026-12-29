---
title: "Gemini"
category: "projects"
date: 2026-12-11
tags: ["gemini", "gemini-development", "gemini-transcribe", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash"]
---

# Gemini

**Development line:** project:gemini-transcribe · thread gemini-development  
**Last event:** 2026-12-11 · 9 dated since 2024-02-16 · **Researched:** 2026-12-12 · confidence: high

## What it is

Gemini Transcribe is a Gemini speech-to-text model line for developers and enterprises building recorded-audio workflows, captions, and voice agents.

It does:

- batch transcription
- streaming transcription
- custom vocabulary
- word timestamps
- batch speaker diarization

Batch transcription accepts up to eight hours of audio. Diarization supports up to eight speakers, and only on recordings up to 15 minutes.

Use the batch model for finished recordings and the live model for interactive audio. Then test accuracy on the languages, acoustics, and terminology of your own workflow.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** On 2024-02-16, Google linked an official Technology & AI blog item about Gemini as a next-generation model. It is a first-party announcement about model development. The link alone does not show its feature or availability scope.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** On 2024-12-12, a Google AI Studio Live page was linked for the Gemini line. It points to a live-interaction surface in the developer environment. The URL does not show the exact model, the API, or the launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** On 2026-03-03, Google AI Studio linked Gemini 3.1 Flash-Lite Preview next to official pricing documentation for that preview. For the developer model line, this is a real step in availability and pricing. The links do not show quotas, regions, or whether a final release exists.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** On 2026-04-10, Google linked an official Gemini app announcement about 3D models and charts, together with the Gemini app. It records a new capability in the app. The URLs do not show how it was built or which accounts got it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** On 2026-04-16, Google linked a Gemini page made for Mac. It records the product reaching the desktop platform. The URL does not show the supported macOS versions, the rollout scope, or the feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** On 2026-08-14, Google linked an official announcement of Gemini 3.7 Flash and an AI Studio prompt URL that selects that model. It is a model release and a developer-availability step. The links do not show the model's final status, its limits, or regional availability.
- **2026-08-26 — Gemini update.** Gemini 3.5 Transcribe introduced the earlier streaming and prerecorded-audio transcription endpoints, `gemini-3.5-transcribe-live` and `gemini-3.5-transcribe`, in public preview for developers.
- **2026-12-11 — Google releases Gemini Transcribe 1 and Transcribe Live 1 speech models.** Google introduced Gemini Transcribe 1, which processes up to eight hours of audio at once. It tells up to eight speakers apart in short recordings and takes a custom vocabulary of up to 1,000 terms. Google also introduced Gemini Transcribe Live 1 for real-time transcription that stays accurate on noisy phone lines.
- **2026-12-11 — Google releases Gemini Transcribe 1 and Gemini Transcribe Live 1 speech-to-text models.** Google introduced two new Gemini Audio speech-to-text models: the streaming Gemini Transcribe Live 1 and the batch Gemini Transcribe 1. Both are available through the Gemini API and Google AI Studio, and both support up to 1,000 custom terms. The post reports 88 languages for streaming, 93 for batch processing, and speaker diarization for up to 8 speakers.
- **2026-12-11 — other reporting on this date.**
  - The release maps to two API model IDs: `gemini-transcribe-1` for prerecorded files and `gemini-transcribe-live-1` for incremental live transcription. The live model allows up to 10 minutes per connection, with session resumption. Long batch jobs can use the Interactions API with `background=True`. (2026-12-12) — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
  - Both models are adapted from Gemini 3 Pro. The model card sets a maximum output of 256K text for batch Transcribe 1 and 8K for Transcribe Live 1. It warns that low-resource dialects, noisy audio, long diarized files, and streaming connection duration can affect results. (2026-12-10) — <https://deepmind.google/models/model-cards/gemini-transcribe-1/>
  - Google says Transcribe Live 1 is built for real-time streaming and Transcribe 1 for batch transcription. Both are available through Google AI Studio and the Gemini API. (2026-12-10) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/>

## What changed

Gemini 3.5 Transcribe split streaming and prerecorded audio into separate endpoints. It also brought smart cleanup, custom vocabulary, timestamps, and speaker attribution.

Gemini Transcribe 1 and Gemini Transcribe Live 1 keep that split under dedicated batch and live model names. They add batch diarization with a wider range and a documented custom-vocabulary limit.

## How to use this

1. Pick `gemini-transcribe-1` for prerecorded audio or `gemini-transcribe-live-1` for incremental live transcription.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
2. For a recorded file, send a synchronous GenerateContent request. For long-form work, use the Interactions API with `background=True`.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
3. Turn on word timestamps or batch diarization when you need timing or speaker labels. Keep diarized recordings within the documented 15-minute limit.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
4. For a live application, send audio through the Gemini Live API. Set automatic or manual endpointing to control turn boundaries.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>

## Best practices

- For specialized names and jargon, give custom vocabulary and explicit language codes. The documentation says the hints are followed more reliably with language codes.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
- Run long prerecorded files in the background so the client request does not time out.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
- Do not cut the automatic end-of-speech delay without testing. The documentation warns that aggressive settings can finalize a transcript before the speaker has finished.
  — <https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1>
- Test low-resource dialects and noisy recordings before production. Accuracy varies, and diarization on longer recordings can drift or split one speaker into several.
  — <https://deepmind.google/models/model-cards/gemini-transcribe-1/>

## What practitioners say

- One community benchmark post says transcript quality improved over the predecessor, but word timestamps did not improve as much. Test timestamp alignment on your own workflow. (2026-12-10)
  — <https://www.reddit.com/r/voiceagents/comments/1yhtdeo/we_benchmarked_gemini_transcribe_1_on_launch_day/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public documentation presents the current line but never says outright that Gemini 3.5 Transcribe is retired. We treat it as a predecessor, not as a confirmed discontinued model.
- The same-day reports describe one paired release, not two independent product launches.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/ | Gemini Transcribe 1: Higher-accuracy AI speech-to-text | 2026-12-12 |
| https://docs.cloud.google.com/gemini/platform/models/gemini/transcribe-1 | Gemini Transcribe 1 \| Gemini platform \| Google Cloud Documentation | 2026-12-12 |
| https://deepmind.google/models/model-cards/gemini-transcribe-1/ | Gemini Transcribe 1 & Gemini Transcribe Live 1 - Model Card — Google DeepMind | 2026-12-12 |
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-3-5-transcribe/ | Introducing Gemini 3.5 Transcribe | 2026-12-12 |
| https://www.reddit.com/r/voiceagents/comments/1yhtdeo/we_benchmarked_gemini_transcribe_1_on_launch_day/ | We benchmarked Gemini Transcribe 1 on launch day: better transcripts, but not better timestamps | 2026-12-12 |
| https://xiaohu.ai/article/gemini-transcribe-1/ | Google 发布 Gemini Transcribe 1 语音转文字模型：一次转完 8 小时录音，嘈杂电话里也能听对订单号 | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-transcribe, thread gemini-development, 9 dated events 2024-02-16 → 2026-12-11.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
