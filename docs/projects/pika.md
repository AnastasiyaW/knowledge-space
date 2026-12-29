---
title: Pika
category: projects
date: 2025-02-07
tags: [pika, pika-product-development, pika_camera_control, pikadditions, project]
aliases: ["Pika", "Pika AI Selves"]
---

# Pika

**Development line:** `project:pika` · thread `pika-product-development`  
**Last event:** 2025-02-07 · 2 dated since 2023-09-12 · **Researched:** 2026-09-04 · confidence: medium

## What it is

Pika: a cloud platform for short-video authors, competing with Runway in text-to-video, image-to-video and video-to-video. Capabilities: Pika 2.5, Pikaframes, Pikascenes, Pikadditions, Pikaswaps, Pikatwists and Pikaffects. Limit in the current pricing grid: main clips are 5 or 10 seconds, Pikaframes up to 25 seconds. Verdict: suitable for quick generations and striking transformations, but does not replace frame-by-frame compositing or long editing.

## Development line

- **2023-09-12 — Pika camera-control development was recorded.** Zoom, pan and rotate; pan directions can be combined, but movement types cannot.
- **2025-02-07 — Pika Additions entered Pika's product line.** On 2025-02-07, an official Pika URL identified a named capability, Pika Additions. The dated link does not establish its mechanics, availability, or rollout scope, so this event records the appearance of that named capability only.

## What changed

2023-09-12 — the Discord version gained the -camera parameter: zoom, pan and rotate; pan directions can be combined, but movement types cannot. 2023-11-29 — Pika 1.0 moved the product from a Discord bot to a new web interface and a new model for generating and editing video in 3D animation, anime, cartoon and cinematic styles. 2025-02-07 — Pikadditions added video-to-video insertion of a person or object into an existing clip; an independent dated source records the launch on 6 February 2025. 2026-02-28 — the content of the linked X post could not be checked: the page did not return text. A specific model or release cannot be reliably linked to this date. 2025-04-10 — Pikaframes received transitions and transformations between up to five frames, with a total length of up to 25 seconds. 2025-04-24 — Pikatwists appeared for describing a clip transformation in text. 2025-05-01 — new Pikaffects appeared; video input support is noted in the app history on 9 May 2025. 2026-01-26 — the app history recorded Pika 2.5; the current pricing page lists it as an available model for text-to-video and image-to-video.

## How to use this

From 2023-09-12 and 2025-02-07, practitioners should track camera control and Pika Additions as separate Pika capability areas, and verify current behavior and access before relying on either in a production workflow.

1. Log in to Pika and choose a mode: text-to-video, image-to-video, Pikaframes, Pikadditions, Pikaswaps, Pikatwists or Pikaffects.
  — <https://pika.art/pricing>
2. For Pikadditions, upload the source video, if needed a reference image of the object, and describe the addition in text; the API accepts 720p or 1080p and a duration of 5 or 10 seconds.
  — <https://mcp.pika.art/models/pika/pikadditions/video-to-video>
3. For the API, first upload the local media file via presigned upload, then pass the returned URL into the generation request.
  — <https://mcp.pika.art/models/pika/pikadditions/video-to-video>
4. Save the asynchronous task identifier, poll it until completed or failed, and only then request the result URL.
  — <https://mcp.pika.art/models/pika/pikadditions/video-to-video>

## Best practices

- For controlled motion in the historical Discord mode, put -camera with no space before the hyphen; use zoom, pan or rotate and do not combine incompatible movement types.
  — <https://mmmnote.com/article/7e7/11/article-41241b98282aa08c.shtml>
- For the API, set an Idempotency-Key for a repeatable request, and do not change the request body when the key is reused.
  — <https://mcp.pika.art/models/pika/pikadditions/video-to-video>
- Do not treat queued or running as a finished clip: handle completed and failed as terminal states, and handle 429 with Retry-After.
  — <https://mcp.pika.art/models/pika/pikadditions/video-to-video>
- Do not choose Pikadditions for frame-by-frame rotoscoping, pixel-exact compositing or feature-length video; the documentation explicitly lists these tasks as unsuitable.
  — <https://mcp.pika.art/models/pika/pikadditions/video-to-video>

## Superseded by this

- 2023-09-12 — the former Discord syntax -camera is historical, not a description of the current web product.
- 2023-11-29 — Pika 1.0 and its earlier web experience have been replaced by later lines, including Pika 2.5 in the current pricing grid.
- 2025-02-07 — the early description of Pikadditions as the only novelty is outdated: the current line also includes Pikascenes, Pikaswaps, Pikatwists, Pikaffects and Pikaframes.

## Still unknown

- The X post of 2026-02-28 returned no text when checked; its content, exact model and scale of the change are unknown.
- The 2023 links to Discord and The source were not available for independent reading; camera control and Pika 1.0 are confirmed by dated secondary sources.
- The Pika AI Selves topic is not confirmed by available sources as a separate product or feature of Pika; it may be a separate name in the source messages.

## Sources

| source | title | read |
|---|---|---|
| https://mmmnote.com/article/7e7/11/article-41241b98282aa08c.shtml | Pika Labs推出影像控制新功能,-camera提升视觉丰富度 | 2026-09-05 |
| https://petapixel.com/2023/11/28/generative-video-startup-pika-labs-launches-version-1-0-raises-55-million-in-funding/ | Generative Video Startup Pika Labs Launches Version 1.0, Raises $55 Million in Funding | 2026-09-05 |
| https://pika.art/blog | Blog | Pika | 2026-09-05 |
| https://pika.art/pikadditions | Pika | 2026-09-05 |
| https://www.tomsguide.com/ai/ai-image-video/pika-labs-launches-pikadditions-to-add-anything-and-anyone-to-any-video-heres-how | Pika Labs launches 'Pikadditions' to add anything and anyone to any video — here's how | 2026-09-05 |
| https://mcp.pika.art/models/pika/pikadditions/video-to-video | Pikadditions | Pika API | 2026-09-05 |
| https://pika.art/pricing | Subscription Pricing | Pika | 2026-09-05 |
| https://apps.apple.com/us/app/pika-ai-video/id6680155400?platform=vision | Pika - AI Video App - App Store | 2026-09-05 |
| https://x.com/pika_labs/status/2027549433261658534 | x.com | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:pika`, thread `pika-product-development`, 2 dated events 2023-09-12 → 2025-02-07.
- **Practical note:** From 2023-09-12 and 2025-02-07, practitioners should track camera control and Pika Additions as separate Pika capability areas, and verify current behavior and access before relying on either in a production workflow.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:06c7c10844b7ed72ed62dccaa822bdae7f792ba53f257a054730ad1d38182839 -->
## 2026-09-17 — Pika introduces a new multi-model creative platform

Pika launched a creative platform. The pricing covers Pika and partner models through pooled credits.

## 2026-09-19 — Pika’s relaunch adds third-party video models

Archived pricing shows third-party video models in Pika’s September relaunch, including Wan 3.0 and Seedance 2.5. Nobody verified the intake label’s full model list independently.

## 2026-09-19 — Pika’s relaunch updates Fancy-plan credits

Archived pricing puts the Fancy plan at 8,550 monthly credits after the September relaunch, under a wider multi-model system.

### Usage and practices

- Check the plan table and credit burn per run for your chosen model, resolution, and duration. [Source](https://pika.art/pricing?interval=month&plan=standard)
- Pick a model and generate or edit in Pika Create. Use a paid plan if you need commercial rights. [Source](https://pika.art/pricing?interval=month&plan=standard)
- Attach the source image and describe the exact change for image edits. Keep only essential references and name each reference’s role. [Source](https://create.pika.art/apps/nano-banana?tab=all-apps)
- Pick the output format after generation in Nano Banana. PNG is default, while JPEG and WEBP are available. [Source](https://create.pika.art/apps/nano-banana?tab=all-apps)
- Budget by finished clips, not credits. Per-model burn rates mean more credits can yield fewer finished outputs. [Source](https://www.strategyoffinance.com/essays/pika-repriced-without-changing-its-prices/)
- Limit reference images and state the role of each one so composition stays consistent. [Source](https://create.pika.art/apps/nano-banana?tab=all-apps)
- Pass exact target text for translated image copy, then check the spelling yourself. [Source](https://create.pika.art/apps/nano-banana?tab=all-apps)

### What practitioners say

- One independent pricing analyst noted on 2026-10-13 that September’s credit boost did not lower final video costs, because partner models burned more credits than earlier baselines. [Source](https://www.strategyoffinance.com/essays/pika-repriced-without-changing-its-prices/)

### Additional evidence

- 2026-09-17: Pika’s official launch video introduces a new creative platform. Current pricing confirms all plans include every model, covering Google, OpenAI, Kling, Pika, Grok, and Seedance. [Source](https://www.youtube.com/watch?v=zIyjTj2dk10)
- 2026-09-19: An analysis of archived pricing dates the relaunch between September 13 and 21. It documents third-party video models like Wan 3.0 and Seedance 2.5 in the credit table, but does not verify MiniMax H3 or GPT Image 2.5 for that September record. [Source](https://www.strategyoffinance.com/essays/pika-repriced-without-changing-its-prices/)
- 2026-09-19: Archived pricing records Fancy at 8,550 monthly credits after relaunch, not 8,500. It notes a slider up to $880 monthly; official pricing now lists Fancy from 8,550 credits at $95 per month. [Source](https://www.strategyoffinance.com/essays/pika-repriced-without-changing-its-prices/)

### Subsequent developments

- 2026-10-16: Pika announced an official ChatGPT extension to bring its tools and library into ChatGPT, offering a 250-credit trial. [Source](https://www.youtube.com/watch?v=HU_AfpToV_E)

### Superseded guidance (retained for history)

- 2026-09-21: The September 2026 pricing structure replaced previous plans: Standard had 700 credits, Pro had 2,300, and Fancy had 6,000. [Source](https://www.strategyoffinance.com/essays/pika-repriced-without-changing-its-prices/)
- 2026-09-21: A free tier requiring credit packs replaced the older free tier with monthly video credits. [Source](https://www.strategyoffinance.com/essays/pika-repriced-without-changing-its-prices/)

### Limits and open questions

- No dated first-party source confirms the claimed 8,500-credit giveaway; archived pricing records Fancy at 8,550 monthly credits instead.
- No public dated source verifies MiniMax H3 in the September 2026 launch roster.
- The two September 19 records overlap heavily, and public research did not clarify whether they cover separate announcements.
- Live product changes can alter current model availability and credit pricing.

<!-- Retained base: 13a85a61e6ba4f53f96a9c36f253b66b2e90e6d8; article blob: 5f5f05a66640753fe54645cae30dd235bbafc836 -->
