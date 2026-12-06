---
title: "Gemini 4 Live"
category: "projects"
date: 2026-12-03
tags: ["gemini", "gemini-4-live", "gemini-development", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash", "Gemini 4 Live"]
---

# Gemini 4 Live

Gemini 4 Live and Gemini 4 Live Translate are Google's real-time voice and translation model family for developers and people using Gemini products.

**Development line:** project:gemini-4-live · thread gemini-development  
**Last event:** 2026-12-03 · 9 dated since 2024-02-16 · **Researched:** 2026-12-04 · confidence: medium

## What it is

Gemini 4 Live handles real-time conversational audio. Gemini 4 Live Translate handles speech-to-speech translation. Both provide streamed voice interaction, camera- or screen-aware responses, configurable reasoning, and translation across more than 70 languages. Google reports 0.39-second time to first audio for Live and under two seconds to begin translation for Live Translate. Product and API access is rolling out by surface and customer eligibility.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** Google linked an official Technology & AI blog item about Gemini as a next-generation model. This is a first-party model-development announcement for Gemini. The supplied link alone does not establish its exact feature or availability scope.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** A Google AI Studio Live page was linked for the Gemini line. This indicates a Gemini-related live-interaction surface in the developer environment. The supplied URL does not establish the precise model, API, or launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** Google AI Studio linked Gemini 3.1 Flash-Lite Preview alongside official pricing documentation for that named preview. This is an availability-and-pricing step for the Gemini developer model line. The supplied links do not establish quotas, regions, or final-release status.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** Google linked an official Gemini app announcement about 3D models and charts, together with the Gemini app. This records a product-capability step in the Gemini application surface. The URLs alone do not establish how the capability was implemented or which accounts received it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** Google linked a Gemini page specifically for Mac. This records an expansion of the Gemini product's desktop-platform surface. The supplied URL does not establish the exact supported macOS versions, rollout scope, or feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** Google linked an official announcement introducing Gemini 3.7 Flash and an AI Studio prompt URL selecting that model. This is a model-release and developer-availability step. The supplied links do not establish the model's final status, limits, or regional availability.
- **2026-12-02 — Gemini update.** Google announced Gemini 4 Live and Gemini 4 Live Translate. Developers could use them in Google AI Studio and the Gemini Live API. Gemini 4 Live was available in Antigravity and the Gemini app, while Translate was rolling out in Google Translate and Google Meet.
- **2026-12-03 — Gemini 4 Live cuts response start to 0.39 seconds.** Google reported that Gemini 4 Live begins responding in 0.39 seconds, more than three times faster than the previous version, based on company tests. A separate live translation model reportedly starts interpreting in under two seconds and supports over 70 languages. Updates were planned across Gemini, Search, Translate, Meet, and smart glasses. All generated audio will carry a SynthID mark.
- **2026-12-03 — Google releases Gemini 4 Live and Live Translate conversational models.** Google released Gemini 4 Live, which cuts response pauses by three times versus the prior version and adds a developer mode that speaks when camera or screen content changes. Gemini 4 Live Translate performs real-time speech translation in Russian and 70 other languages, reportedly twice as fast as its predecessor. It is rolling out to Google Translate and Google Meet. API pricing is $3 per million input audio tokens and $12 per million output for Live, and $3.5 and $21 for Live Translate. Google estimates $2.20 per hour of translation.
- **2026-12-03 — additional first-party findings.**
  - The first-party announcement names Gemini 3.8 Live as the preceding model. It reports 0.39 seconds to first audio, down from more than one second previously, and a 79.6% Tau Voice v2 score at high thinking versus 65.1% for Gemini 3.8 Live. (2026-12-02) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>
  - The first-party announcement identifies Gemini 3.5 Live Translate as the prior generation. It says the initial translation wait fell from over three seconds to under two seconds and that the model uses improved echo handling for speaker and wearable use. (2026-12-02) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>

## What changed

Gemini 4 Live replaces Gemini 3.8 Live with lower reported initial audio latency, adjustable thinking levels, proactive video, and custom voice capabilities. Gemini 4 Live Translate succeeds Gemini 3.5 Live Translate with lower initial translation latency, automatic echo reduction, and rollout to Translate and Meet.

## How to use this

1. Choose Gemini 4 Live for interactive voice agents or Gemini 4 Live Translate for continuous speech translation. Then use Google AI Studio or the Gemini Live API where the rollout grants access.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>
2. For a voice agent, set the thinking level to match the turn. Favor faster responses for simple requests and raise it for multi-step tool work.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>

## Best practices

- Treat time to first audio as a responsiveness measure, not proof that a multi-step task has completed. Design the agent to acknowledge a request while background tool work proceeds.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>
- Evaluate translation quality and ongoing lag on the language pairs and audio conditions used in deployment. Google's benchmark covers 1,500 segments across 12 language pairs rather than every use case.
  — <https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=4>

## What practitioners say

- One user reported that the default thinking mode added an incorrect digit to a callback number during a trial, suggesting that voice-agent outputs still need confirmation for consequential details. (2026-12-03)
  — <https://www.reddit.com/r/GeminiAI/comments/1yb53ig/google_launches_gemini_4_live_with_faster_voice/>

## Superseded by this

- Gemini 3.8 Live is superseded by Gemini 4 Live for Google's current real-time conversational-audio generation.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>
- Gemini 3.5 Live Translate is superseded by Gemini 4 Live Translate for Google's current live speech-translation generation.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/>

## Still unknown

- The public announcement describes rollout status but does not provide a complete region-by-region availability matrix.
- The latency and benchmark results are provider measurements. No independent latency evaluation was located.
- Only one practitioner report with a concrete failure mode was located, so community evidence is limited.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/ | Introducing Gemini 4 Live and Gemini 4 Live Translate | 2026-12-04 |
| https://storage.googleapis.com/deepmind-media/gemini/gemini-4-live-translate-model-evaluation.pdf#page=4 | Gemini 4 Live Translate Evaluation Report | 2026-12-04 |
| https://www.reddit.com/r/GeminiAI/comments/1yb53ig/google_launches_gemini_4_live_with_faster_voice/ | Google launches Gemini 4 Live with faster voice and proactive video | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-4-live, thread gemini-development, 9 dated events 2024-02-16 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
