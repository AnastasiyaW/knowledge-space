---
title: "Muse"
category: "projects"
date: 2026-12-10
tags: ["muse", "muse-ember-1-1", "muse-image-video-msl", "project"]
aliases: ["Muse"]
---

# Muse

Muse is a Meta project; Muse Ember 1.1 is its model for repeated coding and agent tasks, succeeding Muse Ember 1.0.

**Development line:** project:muse-ember-1-1 · thread muse-image-video-msl  
**Last event:** 2026-12-10 · 5 dated since 2026-07-08 · **Researched:** 2026-12-11 · confidence: high

## What it is

Muse Ember 1.1 is Meta's model for teams running repeated agent tasks: coding subtasks, tool calls, routing, extraction, and document processing. It takes multimodal input through Meta's API, returns text, and has a 1,048,576-token context limit. Use it for bounded execution under a stronger planning model. Provider capabilities vary.

## Development line

- **2026-07-08 — Muse Image, Muse Video, and MSL announcement.** On 2026-07-08, Meta AI published a Muse-related announcement whose linked URL names Muse Image, Muse Video, and MSL. They appear to be named components of the Muse project. Their capabilities, availability, and technical specifications are not established.
- **2026-12-07 — Muse update.** Meta introduced Muse Ember 1.1 in Muse Code and Meta Model API. It succeeds Muse Ember 1.0 for repeated coding and agent workflows.
- **2026-12-08 — Muse update.** Google Cloud listed `meta/muse-ember-1.1` as a globally available Preview partner model. OpenRouter listed its free route with the same release date.
- **2026-12-10 — Meta releases Muse Ember 1.1 multimodal agent model.** Meta announced Muse Ember 1.1, a multimodal model for everyday agentic work: targeted code edits, tool calls, and document parsing. It uses sparse attention for long inputs and costs 7 cents per million input tokens and 35 cents per million output tokens. Access is free until 15 December inclusive through Muse Code tiers, the API, and several cloud and router platforms.
- **2026-12-10 — Muse Ember 1.1 multimodal agent model launched by Meta.** Meta released Muse Ember 1.1, a multimodal model for everyday agentic work such as targeted code edits, tool calls, and document analysis. It costs 7 cents per million input tokens and 35 cents per million output tokens, with cheaper cache pricing. It is free through December 15 in Muse Code plans, via API, and on Google Cloud, OpenCode, OpenRouter, Oracle, and Vercel.
- **2026-12-10 — other details on this date.**
  - Official Meta documentation names the API model `muse-ember-1.1`. List prices are $0.07 per million input tokens, $0.35 per million output tokens, and $0.002 per million cached input tokens. The free offer runs through December 15. (2026-12-07) — <https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1>
  - Google Cloud documents `meta/muse-ember-1.1` as a Preview partner model. It takes text and image input, returns text, and has a 1,048,576-token input limit and a 524,288-token output limit. The documented release date is December 8. (2026-12-10) — <https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1>
  - Google Cloud lists meta/muse-ember-1.1 as a Preview model with text and image input, text output, function calling, structured output, and reasoning. (2026-12-09) — <https://docs.cloud.google.cn/gemini/platform/models/partner-models/meta/muse-ember-1-1?hl=zh-cn>

## What changed

Muse Ember 1.1 succeeds Muse Ember 1.0. Token prices are lower, Meta Model API has no long-context premium, and agentic, coding, document, and image work improved. Meta recommends 1.1 for new work.

## How to use this

1. For Meta Model API, send a Responses API request with `model` set to `muse-ember-1.1`.
  — <https://dev.meta.ai/docs/muse-ember>
2. For Google Cloud, use the global Responses endpoint and put the bare model ID `muse-ember-1.1` in the model field.
  — <https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1>
3. For OpenRouter, use its OpenAI-compatible API and select `meta/muse-ember-1.1:free` while that route stays available.
  — <https://openrouter.ai/meta/muse-ember-1.1:free>

## Best practices

- Give it repeated, bounded work: focused coding tasks, tool calls, routing, or extraction. Use a larger Muse model for planning and hard open-ended work.
  — <https://dev.meta.ai/docs/muse-ember>
- On Google Cloud, treat the integration as Preview and expect platform limits: no audio, video, PDF, Chat Completions, or batch predictions.
  — <https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1>
- For agentic and coding workloads on Google Cloud, use `xhigh` or `max` reasoning effort. `max` is the documented default.
  — <https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1>

## Superseded by this

- Muse Ember 1.0 is no longer Meta's recommended default for new work. Use Muse Ember 1.1 when its capabilities fit the workload.
  — <https://dev.meta.ai/docs/muse-ember>

## Still unknown

- Meta announced on December 7, while Google Cloud and OpenRouter give December 8 as the release date. The public documentation does not say whether that is staggered availability or a date-labeling convention.
- The reviewed December 10 records appear to describe the same launch, not two separate product developments.
- The free period and the provider coverage are time-limited. Recheck both after December 15, 2026.

## Sources

| source | title | read |
|---|---|---|
| https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1 | Build for everyday coding and agent workflows with Muse Ember 1.1 | 2026-12-11 |
| https://dev.meta.ai/docs/muse-ember | Muse Ember - Meta Model API | 2026-12-11 |
| https://docs.cloud.google.com/gemini/platform/models/partner-models/meta/muse-ember-1-1 | Muse Ember 1.1 \| Gemini platform \| Google Cloud Documentation | 2026-12-11 |
| https://docs.cloud.google.cn/gemini/platform/models/partner-models/meta/muse-ember-1-1?hl=zh-cn | Muse Ember 1.1 \| Gemini platform \| Google Cloud Documentation | 2026-12-11 |
| https://openrouter.ai/meta/muse-ember-1.1:free | Muse Ember 1.1 \(free\) - API Pricing & Providers \| OpenRouter | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:muse-ember-1-1, thread muse-image-video-msl, 5 dated events 2026-07-08 → 2026-12-10.
- **Practical note:** The usage and practice sections above give the steps and their limits.
- **Confidence:** high. The dated supersedes above say what is obsolete.
