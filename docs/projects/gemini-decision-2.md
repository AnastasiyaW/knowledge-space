---
title: "Gemini"
category: "projects"
date: 2026-12-16
tags: ["gemini", "gemini-decision-2", "gemini-development", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash"]
---

# Gemini

Gemini Decision 2 is a Google DeepMind decision model for closed questions over text, PDFs, images, audio and video, used for classification and routing.

**Development line:** project:gemini-decision-2 · thread gemini-development  
**Last event:** 2026-12-16 · 12 dated since 2024-02-16 · **Researched:** 2026-12-17 · confidence: medium

## What it is

Gemini Decision 2 (model ID gemini-decision-2) is a non-generative multimodal decision model from Google DeepMind. It is built for teams that automate classification, routing, compliance and rubric-scoring pipelines. It competes directly with Fastino GLiDE v1.3, not with autoregressive text-generation models.

- Evaluates shared text, PDF, image, audio and video inputs in a single prefill pass, without generating output tokens.
- Answers up to 1,000 closed questions per request in yes/no, multiple-choice and ordered rubric formats, with calibrated probabilities and confidence scores.
- Is designed for the Gemini Decisions API to score shared context once per batch.

It takes up to 256K input tokens per request. It scores 79 on the Artificial Analysis Decision Index and runs at 120-170 ms API latency. It costs $0.10 per 1M input tokens, with $0 output fees. It suits high-throughput, low-latency closed-question evaluation over shared multimodal context. It is not for open-ended reasoning or text generation.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** On 2024-02-16, Google linked an official Technology & AI blog item about Gemini as a next-generation model. It is Google's own announcement about Gemini model development. The link does not show the exact features or availability.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** On 2024-12-12, a Google AI Studio Live page was linked for the Gemini line. It suggests a Gemini-related live-interaction surface in the developer environment. The URL does not show the exact model, API or launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** On 2026-03-03, Google AI Studio linked Gemini 3.1 Flash-Lite Preview with official pricing documentation for that named preview. This matters for availability and pricing in the Gemini developer line. The links do not show quotas, regions or final-release status.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** On 2026-04-10, Google linked an official Gemini app announcement about 3D models and charts, along with the Gemini app. It adds a capability to the Gemini app. The URLs do not show how it was built or which accounts received it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** On 2026-04-16, Google linked a Gemini page made for Mac. It extends the product to desktop. The URL does not show the supported macOS versions, rollout scope or feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** On 2026-08-14, Google linked an official announcement of Gemini 3.7 Flash and an AI Studio prompt URL that selects the model. It is a model release that makes the model available to developers. The links do not show the model's final status, limits or regional availability.
- **2026-12-16 — Google releases Gemini Decision 2 for decisions over text, video and documents.** Gemini Decision 2 analyses text, PDF, images, audio and video, then picks a decision with a confidence level. A third-party report says it shares first place with GLiDE v1.3 on Artificial Analysis. API access costs $0.10 per million input tokens.
- **2026-12-16 — Google releases Gemini Decision 2, a model for selecting among options.** On 2026-12-16, Google released Gemini Decision 2. It accepts text, PDF, image, audio and video input and picks one of a set of predefined options, with a confidence score. A third-party blog post says it tied for first place with GLiDE v1.3 in the Artificial Analysis ranking, and that Google already uses the technology in YouTube and Google Shopping recommendations. No primary source confirms either claim. The API is priced at $0.10 per million input tokens.
- **2026-12-16 — Google releases Gemini Decision 2, a closed-question model that answers with probabilities.** Gemini Decision 2 answers up to 1000 yes/no, multiple-choice or rubric questions per pass over documents, video, audio or text, and replies with probabilities. The Google blog post reports a Decision Index score of 79, API latency of 120-170 ms, up to 256K tokens per request, and $0.10 per 1M input tokens with free output.
- **2026-12-16 — Gemini Decision 2 gets its biggest gain on complex tasks.** Gemini Decision 2 shows its largest gain on complex tasks, such as analysing large texts and video. This entry has no source URL. It gives latency as 120 milliseconds, while the Google blog post gives 120-170 ms. It also gives the price as 10 cents per million input tokens. The claim that it is the only decision model with this many modalities is not confirmed.
- **2026-12-16 — Google DeepMind introduces Gemini Decision 2 for probability-based answers.** Gemini Decision 2 answers yes/no and rubric questions with probabilities instead of generated text. The post reports 79 points on the Artificial Analysis Decision Index, shared first place, and 13 points above the previous version. Input is priced at $0.10 per million tokens. This entry has no source URL, and no primary source confirms the shared first place or the 13-point gain.
- **2026-12-16 — Google DeepMind introduces Gemini Decision 2 for probability-based answers (second item).** A second item with the same title and content as the entry above. It likewise has no source URL, and the same caveat applies to the shared first place and the 13-point gain.
- **2026-12-16 — other reporting on this date.** All five items below cite the same Google blog post.
  - The Gemini Decisions API reports a Decision Index score of 79, API latency of 120-170 ms, a limit of 1,000 questions across yes/no, multiple-choice and rubric types, a 256K-token request limit, and $0 output token pricing. (2026-12-16) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
  - The blog post gives a Decision Index score of 79, 120-170 ms latency, support for up to 1,000 yes/no, multiple-choice or rubric questions per pass, up to 256K tokens per request, and free ($0) output tokens. (2026-12-16) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
  - The blog post gives the full 120-170 ms API latency range, a 1,000-question limit across yes/no, multiple-choice and rubric formats, a 256K-token per-request cap, a Decision Index score of 79, and $0 output token pricing. (2026-12-16) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
  - The blog post says the API takes up to 1,000 questions per pass over documents, video, audio and text up to 256K tokens, with 120-170 ms latency and $0 output token fees. (2026-12-16) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
  - The blog post adds the 1,000-question per-pass limit, the 256K-token request window, 120-170 ms API latency, and zero output-token fees in the Gemini Decisions API. (2026-12-16) — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>

## What changed

Gemini Decision 2 succeeds the first-generation Gemini Decision model. The research notes put its Artificial Analysis Decision Index score at 79, up from 66. The 13-point gain is not confirmed by a primary source. API latency falls to 120-170 ms, measured at around 123 ms per task. The price stays at $0.10 per million input tokens, with zero output token fees.

## How to use this

1. Send a shared input payload (text, documents, audio or video) within the 256K-token per-request limit to the Gemini Decisions API, targeting model gemini-decision-2.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
2. Attach up to 1,000 closed-ended questions per pass, in yes/no, multiple-choice or rubric formats, to that shared input.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
3. Read the returned probability metrics from the single prefill pass. You pay $0.10 per 1M input tokens, with $0 output token charges.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>

## Best practices

- Batch related closed-ended checks (up to 1,000 yes/no, multiple-choice or rubric questions) into one request over a shared context. The input is processed in one prefill pass, with zero output token charges.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>
- Use Gemini Decision 2 for deterministic classification, routing, compliance checks and rubric scoring when you need calibrated probabilities. Do not use it for open-ended generative reasoning.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/>

## Superseded by this

- Nothing is marked obsolete yet.

## Still unknown

- Exact page URLs could not be recorded for these sources: Google developer documentation (google.com), Artificial Analysis (artificialanalysis.ai), apidog.com, axentia.in, youtube.com, and Chinese-language coverage on cnbeta.com.tw, 36kr.com, tvbs.com.tw, orcarouter.ai and baidu.com.
- SDK details from summaries attributed to google.com, apidog.com and cnbeta.com.tw have not been checked against a primary doc URL. These are: exact window 262,144 tokens; Python google-genai client.decisions.create with api_version v1beta; question types noul, choice (2-255 options) and score (2-255 ordered levels); Google AI Studio free tier limits (200 RPM, 50K TPM, 10K RPD); and Vertex AI public preview availability.
- The tie for first place with Fastino GLiDE v1.3 on Artificial Analysis is not confirmed. It appears in secondary coverage and in summaries attributed to 36kr.com and tvbs.com.tw. Internal use in YouTube and Google Shopping recommendations is not confirmed either. No primary benchmark or case-study URL was found.
- No forum, Reddit, Hacker News, GitHub, Zhihu, Juejin or V2EX practitioner threads with checkable URLs were found. Real-world community failure modes and workarounds are unknown.
- The claim that Gemini Decision 2 is the only decision model with this many modalities has not been checked against competitor documentation.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/ | Google releases Gemini Decision 2, a closed-question model that answers with probabilities | 2026-12-17 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-decision-2, thread gemini-development, 12 dated events from 2024-02-16 to 2026-12-16.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated entries above decide what is obsolete.

<!-- live-update:cd9b94e2ee4774d3a2661eccbb2bbcc1d0c460d19b51f6f2a01c390fceef888f -->
## 2026-12-17 — Google introduces Gemini Decision 2 with five input modalities

Google introduced Gemini Decision 2 (gemini-decision-2), a non-generative decision and classification model for the Gemini Decisions API. It takes native text, image, audio, video and PDF inputs across a 256,000-token context window.

It returns calibrated probabilities and produces zero output tokens. End-to-end latency is 120 to 170 ms. The price is $0.10 per million input tokens, with free output.

## 2026-12-17 — Google releases Gemini Decision 2 for the Decisions API

Google released Gemini Decision 2 (gemini-decision-2) in preview across Google AI Studio and Google Cloud, through the google-genai SDK. In a single prefill pass of up to 256K tokens, the model evaluates noul, choice (up to 255 options) and score rubric questions. Latency is 120 to 170 ms. The price is $0.10 per million input tokens, with no output token fees.

### Usage and practices

- Enable access in Google AI Studio or Google Cloud. Install the google-genai SDK. [Source](https://aistudio.google.com/docs/decisions-api)
- Target gemini-decision-2. Supply shared context of text, images, audio, video or PDFs, up to 256,000 tokens, in a single prefill pass. [Source](https://aistudio.google.com/docs/decisions-api)
- Attach one or more typed questions: noul (yes/no), choice (2 to 255 options), or score (ordered rubric). Use the calibrated probabilities directly. Output is zero tokens. [Source](https://aistudio.google.com/docs/decisions-api)
- Batch related decision questions, up to 1,000 per request, against one shared multimodal input. This spreads the cost of the prefill pass. [Source](https://aistudio.google.com/docs/decisions-api)
- Use gemini-decision-2 instead of generative chat models for backend routing, classification and pre-action agent safety gates. This avoids JSON parsing failures and token-streaming latency. [Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)
- Match the question type to the task. Use noul for 0-to-1 binary probabilities, choice for 2 to 255 mutually exclusive labels, and score for ordered rubrics that need spread-aware confidence. [Source](https://aistudio.google.com/docs/decisions-api)

### Additional evidence

- 2026-12-17: Gives the exact model identifier gemini-decision-2. Covers zero-output-token single-prefill execution and the three question types: noul, choice (up to 255 options), and score with spread-aware confidence. Supports up to 1,000 questions per shared-input request. Preview integration runs through the google-genai SDK in Google AI Studio and Google Cloud. [Source](https://aistudio.google.com/docs/decisions-api)
- 2026-12-17: Adds benchmark positioning on the Artificial Analysis Decision Index, with a score of 79 reported. Batches up to 1,000 questions against a shared multimodal prefill. Preview availability in Google AI Studio and Google Cloud. Pricing matches Gemini Decision 1 at $0.10 per million input tokens. [Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

### Superseded guidance (retained for history)

- 2026-12-17: Using Gemini Decision 1 as the default model on the Decisions API. Gemini Decision 2 offers second-generation multimodal decision performance at the same $0.10 per million input tokens. [Source](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

### Limits and open questions

- Exact page URLs behind search grounding redirects on reddit.com, marktechpost.com, datacamp.com, openrouter.ai, producthunt.com and youtube.com could not be resolved without fetching URLs. Community discussions and third-party coverage therefore could not be verified or cited.
- The Chinese search results gave no verifiable Simplified Chinese primary or secondary page URL. The zh-CN lane is a gap.
- The exact release date and prior modality limits of Gemini Decision 1 were not established from the inspected pages. What is known: it launched before Gemini Decision 2, at the same $0.10 per million input tokens.
- Still unknown: Artificial Analysis Decision Index peer comparisons, independent third-party latency benchmarks, and the general availability timeline beyond preview in Google AI Studio and Google Cloud.

<!-- Retained base: 950f4df344530c9bcdc9dbb8c2ca9110277c3b25; article blob: fe6b1fd89c3c867cb394e61054d1e5f5bad9d2e8 -->
