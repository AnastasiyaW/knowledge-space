---
title: "Gemini 4 Neon"
category: "projects"
date: 2026-12-01
tags: ["gemini", "gemini-4-neon", "gemini-development", "project"]
aliases: ["Gemini", "Gemini 1.5", "Gemini 3.7 Flash", "Gemini 4 Neon"]
---

# Gemini 4 Neon

Gemini 4 Neon is Google's model for developers and teams doing coding, agents, and multimodal knowledge work.

**Development line:** project:gemini-4-neon · thread gemini-development  
**Last event:** 2026-12-01 · 9 dated since 2024-02-16 · **Researched:** 2026-12-02 · confidence: medium

## What it is

Gemini 4 Neon is Google's Gemini 4 model for developers and teams handling coding, agents, and multimodal knowledge work.

Its abilities are:

- Multi-file code work.
- Tool use.
- Long-running agents.
- Text, image, audio, and video inputs.

It has a 1M-token unified context window. Default synchronous output is up to 64K tokens. Use it for paid, tool-heavy workflows when its supported Google surfaces fit the task.

## Development line

- **2024-02-16 — Google publishes a Gemini model-development announcement.** Google linked an official Technology & AI blog item about Gemini as a next-generation model. This is a first-party model-development announcement for Gemini. The supplied link alone does not establish its exact feature or availability scope.
- **2024-12-12 — Gemini-related Live interface appears in Google AI Studio.** A Google AI Studio Live page was linked for the Gemini line. This indicates a Gemini-related live-interaction surface in the developer environment. The supplied URL does not establish the precise model, API, or launch status.
- **2026-03-03 — Gemini 3.1 Flash-Lite Preview appears with pricing documentation.** Google AI Studio linked Gemini 3.1 Flash-Lite Preview alongside official pricing documentation for that named preview. This is a material availability-and-pricing step for the Gemini developer model line. The supplied links do not establish quotas, regions, or final-release status.
- **2026-04-10 — Gemini app announces 3D-model and chart capabilities.** Google linked an official Gemini app announcement about 3D models and charts, together with the Gemini app. This records a product-capability step in the Gemini application surface. The URLs alone do not establish how the capability was implemented or which accounts received it.
- **2026-04-16 — Gemini gains a Mac-specific product surface.** Google linked a Gemini page specifically for Mac. This records an expansion of the Gemini product's desktop-platform surface. The supplied URL does not establish the exact supported macOS versions, rollout scope, or feature set.
- **2026-08-14 — Google introduces Gemini 3.7 Flash for AI Studio.** Google linked an official announcement introducing Gemini 3.7 Flash and an AI Studio prompt URL selecting that model. This is a material model-release and developer-availability step. The supplied links do not establish the model's final status, limits, or regional availability.
- **2026-11-18 — Gemini update.** Google announced Gemini 4 Neon, positioning it between Gemini 4 Hydrogen for faster everyday work and Gemini 4 Carbon for deeper long-horizon work. Rollout covered the paid Gemini API, Gemini for business, eligible Google Antigravity users, and eligible Gemini app subscribers. (found in research)
- **2026-12-01 — Users report doubling Gemini 4 Neon usage limits via app split.** Users of Gemini 4 Neon reported a workaround to double usage limits within one subscription. They ran Gemini app and Antigravity in parallel with Google Drive folder sync. The post notes that Drive sync does not support code work, so both environments cannot be used simultaneously. The Gemini app cannot delete files.
- **2026-12-01 — Gemini 4 Neon drives Google past Anthropic in OpenRouter daily spend.** The recorded link dated 2026-12-01 reports, citing OpenRouter statistics, that Google's models passed Anthropic's full lineup in daily spend and API usage for the first time in 2026. The post attributes the surge mainly to Gemini 4 Neon, released 18 November. It lists the model at $3/$15 per 1M input/output tokens ($1.50/$7.50 batch) on OpenRouter with a 1M-token context. The post also says part of the peak volume reflects a testing wave after the release.
- **2026-12-01 — other reporting on this date.**
  - Google's published rollout places Gemini 4 Neon in the Gemini app and Google Antigravity for eligible paid subscribers. A community workflow is therefore not evidence that access or quotas are universal. The model card specifies a 1M-token unified context window and up to 64K default synchronous output tokens. (2026-11-18) — <https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf#page=6>
  - The OpenRouter page identifies Gemini 4 Neon as a Google model and lists it at 11.1% of implementation spend in the displayed rankings. The page's weekly request-share table lists Google at 15.6% and Anthropic at 5.8%. It does not establish a first-ever daily-spend crossover or attribute all Google activity to Neon. (2026-12-01) — <https://openrouter.ai/rankings>

## What changed

2026-11-18 — Google began rolling out Gemini 4 Neon in the Gemini API, Gemini for business, Google Antigravity, and the Gemini app for eligible paid subscribers. 2026-12-01 — Public OpenRouter data showed Gemini 4 Neon among the platform's highest-ranked models by implementation spend, while a community workflow described separate Gemini app and Antigravity usage pools.

## How to use this

1. Use the paid Gemini API or Google AI Studio to select Gemini 4 Neon for developer workloads.
  — <https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/?type=AI>
2. In Google Antigravity, select Neon for repository-level coding, debugging, refactoring, and multi-step agent tasks.
  — <https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301>
3. For higher-reasoning Antigravity work, select the xhigh Neon model or set effort to xhigh.
  — <https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301>

## Best practices

- Use Neon for planning, review, and complex tool-heavy work. Choose its thinking level deliberately because higher reasoning can consume more of the shared context and budget.
  — <https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf#page=6>
- If using the Gemini app and Antigravity against one synchronized project, avoid simultaneous edits. Keep app-produced revisions as separate files until they are reviewed and applied.
  — <https://www.reddit.com/r/GeminiAI/comments/1y9hka3/how_to_double_your_gemini_4_neon_usage_limits/>

## What practitioners say

- One practitioner reports that Gemini app Tasks suit research, documentation, and planning, while Antigravity better suits code changes and terminal work. They warn that parallel edits through Drive sync can create conflicts. (2026-12-01)
  — <https://www.reddit.com/r/GeminiAI/comments/1y9hka3/how_to_double_your_gemini_4_neon_usage_limits/>
- One Antigravity user reports that Neon access can appear, disappear, and return in the Gemini web app during rollout. Account availability may therefore be unstable. (2026-11-19)
  — <https://www.reddit.com/r/GeminiAI/comments/1xzqa6u/4_neon_is_live_gemini_app/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Google's public materials establish access categories but do not publish a universal Gemini app or Antigravity request-limit number for Neon.
- The reported doubling of limits is a single community account. It may vary by plan, region, rollout state, and product accounting.
- The rankings page supports the displayed model and provider shares. It does not support the claim that Google first exceeded Anthropic's entire lineup in daily spend during 2026, nor the attribution of all Google volume to Neon.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/?type=AI | Introducing Gemini 4 Neon | 2026-12-02 |
| https://storage.googleapis.com/deepmind-media/Model-Cards/Gemini-4-Neon-Model-Card.pdf#page=6 | Gemini 4 Neon Model Card | 2026-12-02 |
| https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301 | Gemini 4 Neon and Orchestrator \(Neon\) are now available in Google Antigravity | 2026-12-02 |
| https://openrouter.ai/rankings | LLM Rankings \| OpenRouter | 2026-12-02 |
| https://www.reddit.com/r/GeminiAI/comments/1y9hka3/how_to_double_your_gemini_4_neon_usage_limits/ | How to double your Gemini 4 Neon usage limits \(without breaking any rules\) | 2026-12-02 |
| https://www.reddit.com/r/GeminiAI/comments/1xzqa6u/4_neon_is_live_gemini_app/ | 4 Neon is live \(Gemini App\) | 2026-12-02 |
| https://china.googleblog.com/2026/ | Google 黑板报: 2026 | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:gemini-4-neon, thread gemini-development, 9 dated events 2024-02-16 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.