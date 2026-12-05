---
title: "Clef Flash: clef-flash-gpt-model-hub-listing — Clef Flash Gpt Model Hub Listing"
category: "projects"
date: 2026-12-04
tags: ["clef-flash", "clef-flash-gpt-model-hub-listing", "project"]
aliases: ["Clef Flash: clef-flash-gpt-model-hub-listing"]
---

# Clef Flash: clef-flash-gpt-model-hub-listing — Clef Flash Gpt Model Hub Listing

Clef Flash is Cloudflare's 9B decision model for routing, classification and yes/no checks, on Workers AI and MWS GPT Model Hub.

**Development line:** project:clef-flash · thread clef-flash-gpt-model-hub-listing  
**Last event:** 2026-12-04 · 4 dated since 2026-10-01 · **Researched:** 2026-12-05 · confidence: high

## What it is

Clef Flash is a 9B decision model from Cloudflare. It suits teams that need routing, classification, yes/no checks or rubric scores rather than generated prose.

It accepts text, JSON and images. It returns typed probabilities for choice, binary and score questions. It runs on Workers AI and as a Preview model in MWS GPT Model Hub.

The MWS catalog lists a 16K-token context. Cloudflare Workers AI lists 24,576 tokens for its hosted service. The model fits bounded decisions where the application controls the actions. It does not fit open-ended generation or deterministic rules.

## Development line

- **2026-10-01 — Clef Flash: clef-flash-gpt-model-hub-listing update.** Cloudflare released Clef Flash on Workers AI as an open-weight Apache-2.0 decision model. The model identifier is `@cf/cloudflare/clef-flash`.
- **2026-10-09 — Clef Flash: clef-flash-gpt-model-hub-listing update.** Cloudflare cut the hosted Workers AI price from US$0.090 to US$0.038 per million input tokens. It also cut the hosted context window from 64K to 24K tokens. The self-hosted weights did not change.
- **2026-12-04 — Clef-flash added to GPT Model Hub as first decision model.** MWS announced on 2026-12-04 that Clef-flash was added to the GPT Model Hub API catalog on MWS Cloud Platform. It is the first decision-model entry there. The model has 9 billion parameters and was originally built by Cloudflare to reduce LLM calls for routine decisions.
- **2026-12-04 — Clef-flash added to GPT Model Hub as first decision model.** MWS announced that Clef-flash, a 9-billion-parameter decision model originally built by Cloudflare to reduce LLM calls for routine decisions, was added to the GPT Model Hub catalog. It is reachable via API within MWS Cloud Platform.
- **2026-12-04 — other reporting on this date.**
  - The MWS announcement describes the interface. An application submits text, JSON or an image plus up to 64 typed questions. It receives probabilities for the allowed answers. Application code then routes, escalates or calls a larger model. The MWS offering is free while in Preview. It uses platform IAM, quotas and billing, and does not store requests or responses for training. (2026-12-04) — <https://habr.com/ru/companies/mws/articles/1115828/>
  - The MWS announcement names Clef Flash as a Qwen3.5-9B-based, 9B-parameter model with Apache-2.0 weights and Jev-compatible API semantics. The two reviewed references cite the same announcement. Public evidence therefore supports one catalog addition, not two separate releases. (2026-12-04) — <https://habr.com/ru/companies/mws/articles/1115828/>

## What changed

2026-10-01 — Cloudflare released Clef Flash on Workers AI and published its weights under Apache 2.0. 2026-10-09 — Cloudflare cut the Workers AI hosted price to US$0.038 per million input tokens and cut that hosted context window from 64K to 24K tokens. The self-hosted weights stayed the same. MWS now also lists Clef Flash as a Preview decision model in GPT Model Hub.

## How to use this

1. Use Clef Flash only where the next result is a predefined choice, a yes/no condition or an ordered score. Use a generative model for open-ended content. Use ordinary application code for exact deterministic rules.
  — <https://developers.cloudflare.com/workers-ai/concepts/decision-models/>
2. Send the state to evaluate as text or structured JSON. Define named `noul`, `choice` or `score` questions with instructions and, where relevant, options or score levels.
  — <https://developers.cloudflare.com/workers-ai/concepts/decision-models/>
3. Read the per-question probabilities and confidence. Then make the side-effecting decision in application code: route, request review or escalate.
  — <https://developers.cloudflare.com/workers-ai/concepts/decision-models/>
4. For GPT Model Hub, select Clef Flash from the API catalog. Provision access through the platform's IAM, quotas and billing controls. Availability is Preview.
  — <https://habr.com/ru/companies/mws/articles/1115828/>

## Best practices

- Keep a fallback such as `other` or human review for inputs outside the intended categories. A fallback option does not by itself make abstention safe.
  — <https://developers.cloudflare.com/workers-ai/concepts/decision-models/>
- Structured probabilities give a predictable interface. They do not prove the classification is correct, so validate thresholds and outcomes on the task's own data.
  — <https://developers.cloudflare.com/workers-ai/concepts/decision-models/>
- Measure end-to-end latency in your own deployment before relying on vendor timing figures. Client network, TLS and queueing add time.
  — <https://habr.com/ru/companies/mws/articles/1115828/>

## Superseded by this

- The original Workers AI hosted configuration of US$0.090 per million input tokens with a 64K context window is obsolete for Clef Flash on Workers AI.
  — <https://developers.cloudflare.com/changelog/post/2026-10-09-clef-omni-workers-ai/>

## Still unknown

- MWS documentation lists a 16K-token context for its Preview offering. Cloudflare documents 24,576 tokens for Workers AI. No MWS model card was found that explains the difference.
- The two 2026-12-04 references share one public URL and may be duplicate entries for a single catalog announcement.
- No dated practitioner report on production use of Clef Flash was found that met the community-view requirement.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/companies/mws/articles/1115828/ | Clef-flash in GPT Model Hub: how the 9B decision model works and what it is for | 2026-12-05 |
| https://mws.ru/docs/cloud-platform/gpt/general/gpt-models.html | Available models | 2026-12-05 |
| https://developers.cloudflare.com/changelog/post/2026-10-01-clef-workers-ai/ | Introducing Clef: Cloudflare's first open-source decision models, now on Workers AI | 2026-12-05 |
| https://developers.cloudflare.com/changelog/post/2026-10-09-clef-omni-workers-ai/ | Clef-omni adds audio and video input, Clef-flash is now cheaper, and Clef is faster | 2026-12-05 |
| https://developers.cloudflare.com/workers-ai/models/clef-flash/ | clef-flash \(Cloudflare\) | 2026-12-05 |
| https://developers.cloudflare.com/workers-ai/concepts/decision-models/ | Decision models | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:clef-flash, thread clef-flash-gpt-model-hub-listing, 4 dated events 2026-10-01 → 2026-12-04.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
