---
title: Grok Imagine Image 2.0 — Grok Imagine image generation
category: projects
date: 2026-08-10
tags: [grok, grok-imagine-image, grok-imagine-image-2-0, project]
aliases: ["Grok Imagine Image 2.0"]
---

# Grok Imagine Image 2.0 — Grok Imagine image generation

**Development line:** `project:grok-imagine-image-2-0` · thread `grok-imagine-image`  
**Last event:** 2026-08-10 · 1 dated since 2026-08-10 · **Researched:** 2026-09-05 · confidence: high

## What it is

Grok Imagine Image 2.0 is an xAI model for generating and editing images in Grok and the API. Features: text-to-image, editing by instruction, up to five references, 1K/2K and batch processing. API price: from $0.04 per image; for a repeatable result, pin the quality explicitly. Verdict: suitable for iterative mockups and compositing, but the default quality now changes both cost and result.

## Development line

- **2026-08-10 — Grok Imagine Image 2.0 was introduced through an xAI product-news entry.** The model became available as Quality Mode in Grok and as `grok-imagine-image-2.0` in the API.

## What changed

2026-08-10 — the event matches the general release, but the official announcement is dated 2026-08-07: the model became available as Quality Mode in Grok and as `grok-imagine-image-2.0` in the API. 2026-08-28 — `quality=auto` became allowed, and the default changed from `medium` to `auto`; now auto selects Low for generation and Medium for editing. The reference limit also grew from three to five, and the 21:9 and 5:2 aspect ratios were added. 2026-09-02 — the retirement of `grok-imagine-image-quality` was announced for 2026-11-02: its requests will be served by Image 2.0 with `quality=low`; Image 1.0 is not affected.

For the 2026-08-10 event date, an additional official clarification: the original release was on 2026-08-07, not 2026-08-10; the release scope is grok.com/imagine, iOS, Android and the API.

## How to use this

From 2026-08-10, practitioners evaluating Grok Imagine should treat Image 2.0 as a dated product-line milestone and consult the linked xAI and Grok pages; they must separately verify features, access, and availability before depending on it.

1. Open Grok Imagine and choose Quality Mode for interactive generation or editing.
  — <https://x.ai/news/grok-imagine-image-2>
2. For the API, create a key in the xAI Console and call the `grok-imagine-image-2.0` model.
  — <https://docs.x.ai/developers/model-capabilities/imagine>
3. For a new image, send the prompt to `POST /v1/images/generations`; set the number of results, aspect ratio and resolution.
  — <https://docs.x.ai/developers/model-capabilities/imagine>
4. For an edit, send the URL or base64 data URI of the source image to `POST /v1/images/edits` and describe the required change.
  — <https://docs.x.ai/developers/model-capabilities/imagine>
5. For compositing, pass up to five source images in one edit request.
  — <https://docs.x.ai/developers/model-capabilities/imagine>

## Best practices

- Always pass `quality=low` or `quality=medium` explicitly: `auto` became the default on 2026-08-28 and selects different quality for generation and editing.
  — <https://docs.x.ai/developers/release-notes>
- Pin the slug `grok-imagine-image-2.0` in new integrations; do not plan new work on `grok-imagine-image-quality`, which will be retired on 2026-11-02.
  — <https://docs.x.ai/developers/release-notes>
- Count input images separately: an edit charges for both the image input and the generated output.
  — <https://docs.x.ai/developers/model-capabilities/imagine>
- For large independent sets, use the Batch API supported by the model, rather than exceeding the limit of six requests per second in the real-time API.
  — <https://docs.x.ai/developers/models/grok-imagine-image-2.0>

## Superseded by this

- 2026-08-28: the earlier assumption that an omitted `quality` means `medium` is obsolete; it is now `auto`.
- 2026-09-02: for new integrations, the guidance to use `grok-imagine-image-quality` is obsolete; its retirement is set for 2026-11-02.

## Still unknown

- The official page grok.com/imagine did not return readable text during the check, so the specific prices and geographic availability of the consumer interface are not confirmed.

## Sources

| source | title | read |
|---|---|---|
| https://x.ai/news/grok-imagine-image-2 | Imagine Image 2.0 | SpaceXAI | 2026-09-05 |
| https://docs.x.ai/developers/model-capabilities/imagine | Imagine Overview | SpaceXAI Docs | 2026-09-05 |
| https://docs.x.ai/developers/models/grok-imagine-image-2.0 | Grok Imagine Image 2.0 | SpaceXAI Docs | 2026-09-05 |
| https://docs.x.ai/developers/release-notes | Release Notes | SpaceXAI Docs | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:grok-imagine-image-2-0`, thread `grok-imagine-image`, 1 dated events 2026-08-10 → 2026-08-10.
- **Practical note:** From 2026-08-10, practitioners evaluating Grok Imagine should treat Image 2.0 as a dated product-line milestone and consult the linked xAI and Grok pages; they must separately verify features, access, and availability before depending on it.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
