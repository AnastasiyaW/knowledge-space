---
title: "Gemini"
category: "projects"
date: 2026-12-07
tags: ["gemini", "gemini-4", "gemini-development", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash"]
---

# Gemini

Gemini is Google's model line; Gemini 4 comes in Argon, Carbon, Hydrogen and Neon variants for apps and agents.

**Development line:** project:gemini-4 · thread gemini-development  
**Last event:** 2026-12-07 · 10 dated since 2024-02-16 · **Researched:** 2026-12-08 · confidence: medium

## What it is

Gemini 4 is a Google API model line with Argon, Carbon, Hydrogen and Neon variants for application and agent workloads. The documented API supports calls through SDKs and REST, text generation, multimodal input, tools, structured output and background execution.

Global standard rates run from $1.50/$7.50 for Hydrogen to $4/$20 for Carbon and Argon, input/output per million tokens. Cache, endpoint region and service tier change the bill.

Pick a specific model and billing path. "Gemini 4" is not one priced service.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** On 2024-02-16, Google linked an official Technology & AI blog item about Gemini as a next-generation model. It is a first-party announcement. The link alone does not show its exact feature or availability scope.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** On 2024-12-12, a Google AI Studio Live page was linked for the Gemini line. It points to a live-interaction surface in the developer environment. The URL does not show the precise model, API or launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** On 2026-03-03, Google AI Studio linked Gemini 3.1 Flash-Lite Preview next to official pricing documentation for that preview. This is a real step in availability and pricing for the developer model line. The links do not show quotas, regions or final-release status.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** On 2026-04-10, Google linked an official Gemini app announcement about 3D models and charts, together with the Gemini app. It records a new capability in the app. The URLs do not show how it was built or which accounts received it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** On 2026-04-16, Google linked a Gemini page made for Mac. It records an expansion to the desktop. The URL does not show supported macOS versions, rollout scope or feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** On 2026-08-14, Google linked an official announcement of Gemini 3.7 Flash and an AI Studio prompt URL that selects the model. This is a model release and a developer-availability step. The links do not show final status, limits or regional availability.
- **2026-11-13 — Gemini update.** Google's Model Garden pricing policy began charging for retrievable Gemini 4 token usage above a 32,000-token completion, even when the request ends in a client or server timeout.
- **2026-12-01 — Gemini update.** Google's listed global standard rates for Gemini 4 Carbon and Gemini 4 Argon changed from the promotional $2/$10 to $4/$20 per million input/output tokens. Their cache-read rate is listed as $0.20 per million tokens.
- **2026-12-07 — Gemini 4 API prices vary about 20x across eight services.** A review of public API price lists from eight services as of December 7 found that the highest and lowest Gemini 4 prices differ roughly 20 times. It names four pricing pitfalls: cache-read prices shown prominently, slow-tier pricing at the top of pages, dollar prices converted above the central bank rate at checkout, and fluctuating discounts. It included no benchmarks.
- **2026-12-07 — Gemini 4 API prices vary about 20x across eight services.** A review of public API price lists from eight services as of 7 December 2026 found that Gemini 4 list prices differ by roughly 20 times between the highest and lowest providers. Google's own listed rate is $3 per million input tokens and $15 per million output tokens. The review also noted details that cause miscalculated costs: cache-read prices, tier placement, currency conversion and variable discounts.
- **2026-12-07 — other reporting on this date.**
  - Google's Model Garden price page lists the cited $3 input and $15 output rate as Gemini 4 Neon global-standard pricing. It lists Carbon and Argon at $4 input and $20 output per million tokens from December 1, so the rate cannot describe every Gemini 4 variant. (2026-12-01) — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>

## What changed

Provider-rate comparison: the reported $3/$15 Google rate is the global standard rate for Gemini 4 Neon, not a general Gemini 4 rate. Google lists tariffs per model, with separate cache, regional and priority-tier terms.

## How to use this

1. Create or select a Google AI Studio project and API key. Keep the key in the application's environment, not in its source code.
  — <https://aistudio.google.com/docs/get-started>
2. Install the Google Gen AI SDK for Python or JavaScript, or use the REST API.
  — <https://aistudio.google.com/docs/get-started>
3. Call the Interactions API with a specific model ID, such as gemini-4-carbon, and send the task as input.
  — <https://aistudio.google.com/docs>
4. Record input, output, cache, endpoint-region and tier usage against the selected model's current tariff before scaling traffic.
  — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>

## Best practices

- Budget by exact model ID, with input, output, cache-read and cache-write rates kept separate. A headline input rate alone does not estimate deployment cost.
  — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>
- Check whether a workload uses global or non-global endpoints, and Standard, Priority or Deferred service. The published rates differ.
  — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>
- Set completion limits and timeout handling on purpose. For Gemini 4 completions over 32,000 tokens, retrievable usage can stay billable after a client or server timeout.
  — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>

## What practitioners say

- One practitioner reported that the Carbon price change was a tariff change, not a shutdown. They cautioned readers to separate continued API availability from the new per-token cost. (2026-12-01)
  — <https://www.reddit.com/r/GoogleGeminiAI/comments/1ya0i4n/gemini_4_carbon_now_costs_more_per_token_than/>

## Superseded by this

- Treating the $3/$15 Google tariff as the price of Gemini 4 generally.
  — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>
- Using the $2/$10 promotional global rates for Gemini 4 Carbon and Gemini 4 Argon in a current estimate.
  — <https://cloud.google.com/model-garden/pricing?hl=zh-cn>

## Still unknown

- The roughly 20-fold spread across eight providers was not independently checked against each provider's dated public price list.
- The two reviewed records describe the same same-day price comparison. They are not two distinct Gemini 4 development events.
- Google's public price pages show model-specific tariffs. They do not confirm a common product-wide price called simply "Gemini 4."

## Sources

| source | title | read |
|---|---|---|
| https://cloud.google.com/model-garden/pricing?hl=zh-cn | Agent Platform 价格 \| Google Cloud | 2026-12-08 |
| https://ai.google.dev/gemini-api/docs/pricing?frmapp=yes | Gemini Developer API pricing \| Gemini API \| Google AI for Developers | 2026-12-08 |
| https://aistudio.google.com/docs | Welcome to Gemini API | 2026-12-08 |
| https://aistudio.google.com/docs/get-started | Getting started | 2026-12-08 |
| https://www.reddit.com/r/GoogleGeminiAI/comments/1ya0i4n/gemini_4_carbon_now_costs_more_per_token_than/ | Gemini 4 Carbon now costs more per token than Neon in the API | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-4, thread gemini-development, 10 dated events 2024-02-16 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
