---
title: "Gemini"
category: "projects"
date: 2026-12-09
tags: ["gemini", "gemini-4-carbon", "gemini-development", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash"]
---

# Gemini

Gemini is Google's model family and app. This page follows Gemini 4 Carbon, its model for coding, research and agent work.

**Development line:** project:gemini-4-carbon · thread gemini-development  
**Last event:** 2026-12-09 · 9 dated since 2024-02-16 · **Researched:** 2026-12-10 · confidence: high

## What it is

Gemini 4 Carbon is Google's Gemini 4 model for developers and enterprises running complex coding, research, cybersecurity and knowledge-work agents. It takes text, images, audio and video, returns text, and has a combined 1M-token context window. Higher thinking settings can be slower and use more tokens, and the model can hallucinate. Use it when deeper multi-step verification matters more than latency and cost.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** On 2024-02-16 Google linked an official Technology & AI blog item about Gemini as a next-generation model. It is a first-party announcement about model development. The link alone does not show its exact features or availability.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** On 2024-12-12 a Google AI Studio Live page was linked for the Gemini line. It points to a live-interaction surface in the developer environment. The URL does not show the exact model, API or launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** On 2026-03-03 Google AI Studio linked Gemini 3.1 Flash-Lite Preview next to official pricing documentation for that preview. It is a step in availability and pricing for the developer model line. The links do not show quotas, regions or final-release status.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** On 2026-04-10 Google linked an official Gemini app announcement about 3D models and charts, along with the Gemini app. It adds a capability to the app. The URLs do not show how it was built or which accounts received it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** On 2026-04-16 Google linked a Gemini page made for Mac. It extends Gemini on the desktop. The URL does not show the supported macOS versions, the rollout scope or the feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** On 2026-08-14 Google linked an official announcement of Gemini 3.7 Flash, plus an AI Studio prompt URL that selects that model. It is a model release and a developer-availability step. The links do not show the model's final status, limits or regional availability.
- **2026-11-10 — Gemini 4 Carbon becomes available to paying API developers and enterprises.** Google made Gemini 4 Carbon available to paying API developers and enterprises. It is rolling out to Google AI Ultra users in Antigravity, the Gemini app and AI Mode in Search. Google positioned it above Gemini 4 Argon for demanding multi-step coding, debugging and research.
- **2026-12-07 — Google support says Gemini 4 Argon is deprecated and will route to Carbon.** Google developer support said Gemini 4 Argon was deprecated. It will route to Gemini 4 Carbon automatically from 2026-12-15 at the same Standard and Batch rates. Support recommended updating integrations to the Carbon model ID.
- **2026-12-09 — Gemini 4 Carbon shows practice-based gains on Earthborne Rangers.** Epoch AI reports that Gemini 4 Carbon completed 7.2 additional objectives after eight practice rounds of the board game Earthborne Rangers. That is about 80 percent of the human learning gain. The source notes that the test mainly measures accumulated factual knowledge, not real game skill.
  - Epoch AI says its default EBR-bench sample is ten playthroughs: eight for learning, then two scored. The better scored result is the topline score. The benchmark tests improvement through repeated attempts and note-taking, not general task competence. (December 2026) — <https://epoch.ai/benchmarks/ebr-bench>
  - A Chinese secondary report attributes the gain to models recording objectives, strong cards and rewards between runs. It also warns that Carbon already completed 15 to 18 of 21 objectives before practice, so the result does not show general autonomous learning. (2026-12-10) — <https://alishui.com/news/8113/gemini-4-carbon-lian-xi-hou-zai-earthborne-rangers-ji-zhun-zhong-duo-wan-cheng-7-2-xiang-mu-biao.html>

## What changed

Gemini 4 Carbon is a public model release built on Gemini 4 Argon, with paid API access and selected consumer and enterprise access. The Earthborne Rangers result is an outside learning test, not a new Carbon release.

## How to use this

1. Get paid Gemini API or Gemini for business access, then select Gemini 4 Carbon where that channel offers it.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/>
2. Create an API key in Google AI Studio, install a supported SDK or use REST, and send a first authenticated Gemini API request.
  — <https://ai.google.dev/gemini-api/docs/get-started?%3Bauthuser=51&lang=node>
3. Use the gemini-4-carbon model ID for complex multi-step work. Set the thinking level to fit the latency and cost the task can take.
  — <https://deepmind.google/models/model-cards/gemini-4-carbon/>

## Best practices

- Keep Carbon for work that needs deep reasoning and extended verification. Use a faster model when speed matters more than reasoning depth.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/>
- Expect hallucinations, possible timeouts and higher token use at higher thinking levels. Check consequential outputs independently.
  — <https://deepmind.google/models/model-cards/gemini-4-carbon/>
- Do not build production flows that need logprobs from Gemini 4 models. Google forum support says logprobs are unsupported.
  — <https://discuss.ai.google.dev/t/logprobs-turned-off-without-notice-for-gemini-4-hydrogen-argon-carbon-and-neon/203009>

## What practitioners say

- One practitioner reported inconsistent response metadata: a request started as Carbon, but its final streamed event named Flash Lite. The report says this does not prove an intentional model switch. (2026-11-12)
  — <https://discuss.ai.google.dev/t/gemini-4-carbon-changes-modelversion-to-flash-lite-at-stop-native-https-repro/199710>
- A developer reported that logprob requests returned INVALID\_ARGUMENT for Gemini 4 models. A Google forum responder said the unsupported behavior is intentional. (2026-11-20)
  — <https://discuss.ai.google.dev/t/logprobs-turned-off-without-notice-for-gemini-4-hydrogen-argon-carbon-and-neon/203009>

## Superseded by this

- **Obsolete since 2026-12-15:** the advice that Gemini 4 Argon should remain the model ID for long-lived integrations. Google developer support said Argon is deprecated and routes to Gemini 4 Carbon from 2026-12-15, and recommended moving to the Carbon model ID.
  — <https://discuss.ai.google.dev/t/gemini-batch-api-thinking-does-not-work/205249>

## Still unknown

- Epoch AI's benchmark page gives the protocol and the broad conclusion. In the material checked, it shows no dated table for the exact 7.2-objective figure.
- Availability, quotas and pricing of Carbon vary by channel, subscription, geography and account entitlement.

## Sources

| source | title | read |
|---|---|---|
| https://epoch.ai/benchmarks/ebr-bench | Earthborne Rangers \(EBR-bench\) \| Epoch AI | 2026-12-10 |
| https://alishui.com/news/8113/gemini-4-carbon-lian-xi-hou-zai-earthborne-rangers-ji-zhun-zhong-duo-wan-cheng-7-2-xiang-mu-biao.html | Gemini 4 Carbon练习后在Earthborne Rangers基准中多完成7.2项目标 | 2026-12-10 |
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ | Gemini 4 Carbon is now available | 2026-12-10 |
| https://deepmind.google/models/model-cards/gemini-4-carbon/ | Gemini 4 Carbon - Model Card — Google DeepMind | 2026-12-10 |
| https://ai.google.dev/gemini-api/docs/get-started?%3Bauthuser=51&lang=node | Getting started \| Gemini API \| Google AI for Developers | 2026-12-10 |
| https://discuss.ai.google.dev/t/gemini-batch-api-thinking-does-not-work/205249 | Gemini batch API - thinking does not work | 2026-12-10 |
| https://discuss.ai.google.dev/t/gemini-4-carbon-changes-modelversion-to-flash-lite-at-stop-native-https-repro/199710 | Gemini-4-carbon changes modelVersion to Flash Lite at STOP \(native HTTPS repro\) | 2026-12-10 |
| https://discuss.ai.google.dev/t/logprobs-turned-off-without-notice-for-gemini-4-hydrogen-argon-carbon-and-neon/203009 | Logprobs turned off without notice for gemini-4-hydrogen, argon, carbon and neon | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-4-carbon, thread gemini-development, 9 dated events 2024-02-16 → 2026-12-09.
- **Practical note:** Use the gemini-4-carbon model ID for complex multi-step work, set the thinking level to fit latency and cost, check consequential outputs independently, and do not build production flows that need logprobs. Do not keep Gemini 4 Argon as the model ID for long-lived integrations: it is obsolete since 2026-12-15.
- **Confidence:** high. The one entry under "Superseded by this" is obsolete since 2026-12-15: the advice to keep Gemini 4 Argon as the model ID for long-lived integrations.
