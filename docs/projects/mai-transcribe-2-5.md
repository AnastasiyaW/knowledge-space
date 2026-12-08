---
title: "MAI Transcribe 2.5"
category: "projects"
date: 2026-12-07
tags: ["mai-transcribe-2-5", "mai-transcribe-speech-model-line", "project"]
aliases: ["MAI Transcribe 2.5"]
---

# MAI Transcribe 2.5

MAI Transcribe 2.5 is a Microsoft speech-to-text model for captions, meetings, call analysis and voice agents.

**Development line:** project:mai-transcribe-2-5 · thread mai-transcribe-speech-model-line  
**Last event:** 2026-12-07 · 1 dated since 2026-12-07 · **Researched:** 2026-12-08 · confidence: high

## What it is

MAI Transcribe 2.5 is a Microsoft speech-to-text model for captioning, meetings, call analysis, accessibility tools and voice agents. It fits recorded audio when Azure Speech Fast Transcription and its supported regions suit the deployment.

Abilities:

- Transcription in 65 languages
- Automatic language detection
- Speaker diarization
- Word timestamps
- Keyword biasing, up to 10,000 terms per request in MAI-Transcribe-2.5
- Clean or verbatim transcript styles

## Development line

- **2026-12-07 — Microsoft releases MAI Transcribe 2.5 speech-to-text model.** Microsoft announced MAI Transcribe 2.5, a speech-recognition model with 65 languages, speaker diarization, per-word timestamps and noisy-audio recognition. Microsoft reports it runs 8.7x faster than GPT-Transcribe and 7.5x faster than ElevenLabs Scribe v3. The price is $0.10 per hour of audio.
  - The Azure Speech documentation gives the exact API model value as "MAI-Transcribe-2.5". It also documents configurable transcript styles, up to 10,000 keyword-biasing terms, optional diarization, optional word timestamps and nine supported Azure regions. (2026-12-03) — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>

## What changed

MAI Transcribe 2.5 is the current MAI transcription generation. It goes from the prior model's 60 languages to 65 and adds a 10,000-term keyword-biasing limit. Configurable diarization and word timestamps stay.

## How to use this

1. Create an Azure subscription and a Microsoft Foundry Speech resource in a region that supports MAI-Transcribe-2.5. Then get its key and region.
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>
2. Send audio to the Azure Speech Fast Transcription endpoint. Set enhancedMode.enabled to true and enhancedMode.model to "MAI-Transcribe-2.5".
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>
3. Enable diarization when the recording has several speakers. Enable word timestamps when search, navigation, alignment or editing downstream needs timings.
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>
4. Pick verbatim output to keep the spoken wording, or clean output for readable captions and notes. Add a phrase list when specialized terms matter.
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>

## Best practices

- Leave locales unspecified so the language is detected automatically. Set one language only when you are certain of the recording language and automatic detection does not work.
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>
- Use diarization for multi-speaker recordings. Use word timestamps only where speaker attribution or precise timing is needed.
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>
- Use a phrase list for specialized vocabulary. Do not assume general transcription will get names, abbreviations or domain terms right.
  — <https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe>

## What practitioners say

- One phone-agent practitioner tested 453 turns and found stronger recognition of numbers, addresses and spelled-out letters than MAI-Transcribe-2. The same test showed errors on short replies and one unintended switch to Hindi for English speech. (2026-12-03)
  — <https://thunderphone.com/blog/mai-transcribe-2-5-on-phone-calls>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The reviewed event is dated 2026-12-07. The first-party release article, the implementation documentation and the partner availability notice are dated 2026-12-03. The evidence supports one release, but it does not explain the three-day gap.
- Microsoft Foundry's catalog labels the model generally available. A Microsoft Community Hub post calls it public preview. We assign neither status.
- No independent benchmark dataset or model-card methodology was reviewed. The vendor's speed comparisons are therefore not used as operational guidance.

## Sources

| source | title | read |
|---|---|---|
| https://microsoft.ai/news/mai-transcribe-2-5/ | MAI Transcribe 2.5: The new frontier of speech recognition | 2026-12-08 |
| https://learn.microsoft.com/en-us/azure/ai-services/speech-service/mai-transcribe | MAI-Transcribe - Speech Service - Foundry Tools | 2026-12-08 |
| https://ai.azure.com/catalog/models/MAI-Transcribe-2.5 | MAI-Transcribe-2.5 \| Model Catalog \| Microsoft Foundry | 2026-12-08 |
| https://vercel.com/changelog/mai-transcribe-2-5-now-available-on-ai-gateway | MAI-Transcribe-2.5 now available on AI Gateway | 2026-12-08 |
| https://thunderphone.com/blog/mai-transcribe-2-5-on-phone-calls | What did MAI-Transcribe-2.5 learn, and what did it forget? | 2026-12-08 |
| https://learn.microsoft.com/zh-cn/azure/ai-services/speech-service/mai-transcribe | MAI-Transcribe - 语音服务 - Foundry Tools | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:mai-transcribe-2-5, thread mai-transcribe-speech-model-line, 1 dated events 2026-12-07 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
