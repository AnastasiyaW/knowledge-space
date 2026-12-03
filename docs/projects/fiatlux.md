---
title: "Fiatlux: fiatlux-video-relighting — Fiatlux Video Relighting"
category: "projects"
date: 2026-12-02
tags: ["fiatlux", "fiatlux-video-relighting", "project"]
aliases: ["Fiatlux: fiatlux-video-relighting"]
---

# Fiatlux: fiatlux-video-relighting — Fiatlux Video Relighting

FiatLux is an interactive video-relighting research system for creators and researchers who need to edit lighting after capture.

**Development line:** project:fiatlux · thread fiatlux-video-relighting  
**Last event:** 2026-12-02 · 4 dated since 2026-11-26 · **Researched:** 2026-12-03 · confidence: high

## What it is

FiatLux lets users work with point, spot, directional, and area lights. It also supports animated light trajectories, light replacement, extraction, addition, and subtraction.

Published processing uses clips up to 158 frames, about 6.6 seconds. The public page offers demo contact rather than code or weights.

Treat it as a controlled research workflow, not a self-hosted production tool.

## Development line

- **2026-11-26 — FiatLux update.** The FiatLux preprint was posted to arXiv. It documents Lightgram-based interactive relighting, interleaved RoPE alignment, and reciprocal illumination learning.
- **2026-12-01 — FiatLux research system documented.** The accompanying preprint describes FiatLux as an interactive system built around Lightgram, a pixel-aligned direct-lighting representation rendered on a screen-space proxy. It specifies point, spot, directional, and area lights, including dynamic 3D trajectories. (2026-11-26) — <https://arxiv.org/abs/2611.35735>
- **2026-12-02 — FiatLux research details.** The preprint names an H3 Omni Transformer based on MiniMax H3. It uses Video Depth Anything for depth and NormalCrafter for normals, with a three-stage curriculum: synthetic grounding, incremental edits, then adaptation to real video. (2026-11-26) — <https://arxiv.org/abs/2611.35735>
- **2026-12-02 — FiatLux demo access.** The public project page supplies an email route for a custom demo or collaboration. It links no repository, weights, or downloadable application, so the available access path is a demo request. (2026) — <https://jasongzy.github.io/FiatLux/>
- **2026-12-02 — other reporting on this date.**
  - The preprint describes Lightgrams, Video Depth Anything depth estimates, an H3 Omni Transformer based on MiniMax H3, and a three-stage training progression from synthetic pairs to real-world video. (undated) — <https://borowiecki.dev/pdf/2611.35735#page=5>
  - The project page states that lighting is placed on a screen-space proxy, conditions an in-context video Transformer, and is learned through a three-stage curriculum from synthetic pairs to real-world videos. (undated) — <https://jasongzy.github.io/FiatLux/>

## What changed

FiatLux's public research record establishes Lightgram-based screen-space control, reciprocal illumination learning, and a demo-request path. The project page links no public code or model release.

## How to use this

1. Review the project demonstrations to see whether the supported light types and shot examples fit the intended edit.
   — <https://jasongzy.github.io/FiatLux/>
2. Request a custom relighting demo through the contact route on the project page. No public install workflow is provided.
   — <https://jasongzy.github.io/FiatLux/>

## Best practices

- Use the real-time proxy preview to iterate on light placement and motion. Treat it as a qualitative guide, not the final relit result, because captured illumination still affects it.
  — <https://arxiv.org/abs/2611.35735>
- Keep early evaluations within the documented clip budget of up to 158 frames at 24 fps, about 6.6 seconds.
  — <https://arxiv.org/abs/2611.35735>

## Superseded by this

- No item is marked obsolete.

## Still unknown

- The public project page does not state a license, pricing, availability terms, or whether a code or weights release is planned.
- No public practitioner discussion meeting the requested community-source standard was found.
- The project page gives only the year 2026 rather than a full publication date.

## Sources

| source | title | read |
|---|---|---|
| https://jasongzy.github.io/FiatLux/ | FiatLux — Video Relighting with Lightgrams and Reciprocal Illumination Learning | 2026-12-03 |
| https://arxiv.org/abs/2611.35735 | FiatLux: Video Relighting with Lightgrams and Reciprocal Illumination Learning | 2026-12-03 |
| https://aimap.page/zh-hans/learn/papers/2611.35735/ | FiatLux: Video Relighting with Lightgrams and Reciprocal Illumination Learning | 2026-12-03 |
| https://borowiecki.dev/pdf/2611.35735#page=5 | FiatLux: Video Relighting with Lightgrams and Reciprocal Illumination Learning | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:fiatlux, thread fiatlux-video-relighting, 4 dated events 2026-11-26 → 2026-12-02.
- **Confidence:** high.
