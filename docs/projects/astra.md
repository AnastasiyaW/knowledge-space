---
title: Topaz Labs Astra — Astra development
category: projects

tags: [astra, astra-development, project, topaz-labs:astra]
aliases: ["Topaz Labs Astra"]
---

# Topaz Labs Astra — Astra development

**Development line:** `project:astra` · thread `astra-development`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-05 · confidence: medium

## What it is

Topaz Labs Astra is a cloud tool for AI video creators and restoration.
It runs two modes: Creative draws in new details, and Precise keeps the original structure.
Current models and rendering are already inside Topaz for Web.
The standalone Astra interface closes on 2026-09-30.
Pick Precise for controlled restoration, pick Creative for deliberate generative rework, and check every result.

## Development line

- The dated line is not written up yet; what is known stands in the sections below.

## What changed

- 2025-06-25 — Astra operated as a separate subscription web app, not as a Topaz Video feature. Its focus was generative creative upscale to build new visual material. Community posts from that day show a split workflow: local Starlight Mini for base work, and Astra for fragments needing creative reconstruction. This does not verify the public launch date.
- 2025-12-24 — The Realism Update added Starlight Precise 2, Scene Controls, and batch rendering to Astra.
- 2026-02-20 — The Local Update added cloud Starlight Fast 2, Scene Controls, and Batch Rendering to Astra.
- 2026-03-31 — The Precision Update added cloud Starlight Precise 2.5 for cleaner faces, fabric, and text when upscaling AI video to 4K.
- 2026-05-19 — The Workflows Update added the Hyperion 2 SDR-to-HDR model to Astra.
- 2026-09-03 — Topaz moved Astra models and libraries into Topaz for Web. Subscriptions, credits, and processing costs carry over. The Astra interface shuts down 2026-09-30.

## How to use this

No practitioner workflow change is proposed as of 2025-06-25: the dated link alone establishes no verified product-development fact.

1. Open Topaz for Web and sign in with your Topaz account; files and credits already transferred from Astra.
  — <https://www.topazlabs.com/web/faq>
2. Upload an H.264 MP4 video; run CFR conversion first if the frame rate is variable.
  — <https://docs.topazlabs.com/astra/quick-start>
3. Choose Precise to keep original footage, or Creative to rework details. In Astra 2, set Creativity and Sharpness from 1 to 5 and write a descriptive prompt instead of commands.
  — <https://docs.topazlabs.com/astra/modes-and-models>
4. Set render parameters and range, start processing, wait for completion, and download the output.
  — <https://docs.topazlabs.com/astra/quick-start>

## Best practices

- Split tasks by goal: Precise restores original footage, Creative generates new detail.
  — <https://www.topazlabs.com/astra>
- Check faces, small text, and background subjects frame by frame: user tests from 2025-06-25 showed distortion on distant faces and text after creative reconstruction.
  — <https://community.topazlabs.com/t/starlight-mini-astra/92744>
- Test a short clip before a full render: early user tests showed Astra spent credits even on brief previews.
  — <https://community.topazlabs.com/t/topaz-video-ai-and-astra/92566>

## Superseded by this

- 2025-06-25: treating Astra as a desktop Topaz Video feature is obsolete; it was a separate subscription web app.
- 2026-09-03: instructions to work only through Astra are obsolete; models, library, and credits are now in Topaz for Web, and the Astra interface closes 2026-09-30.

## Still unknown

- The source post text from 2025-06-25 is not available to automated inspection, so we cannot verify whether it was a launch announcement, a review, or a link to an active service.
- No dated primary announcement confirms a public launch on 2025-06-25; a Topaz staff reply that day confirms only the separate subscription web app.

## Sources

| source | title | read |
|---|---|---|
| https://community.topazlabs.com/t/topaz-video-ai-and-astra/92566 | Topaz Video AI and Astra | 2026-09-05 |
| https://community.topazlabs.com/t/starlight-mini-astra/92744 | Starlight Mini + Astra | 2026-09-05 |
| https://docs.topazlabs.com/astra/quick-start | Quick Start | 2026-09-05 |
| https://docs.topazlabs.com/astra/modes-and-models | Modes and Models | 2026-09-05 |
| https://www.topazlabs.com/astra | Astra - Creative Video Upscaling for AI Videos up to 4K Quality | 2026-09-05 |
| https://www.topazlabs.com/updates | Topaz Labs | Updates | 2026-09-05 |
| https://www.topazlabs.com/updates/realism | Topaz Labs | Realism Update | 2026-09-05 |
| https://www.topazlabs.com/updates/local | Topaz Labs | Local Update | 2026-09-05 |
| https://www.topazlabs.com/updates/precision | Topaz Labs | Precision Update | 2026-09-05 |
| https://www.topazlabs.com/web/faq | Astra to Web | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:astra`, thread `astra-development`, 0 dated events - → -.
- **Practical note:** No practitioner workflow change is proposed as of 2025-06-25: the dated link alone establishes no verified product-development fact.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:293bb74ff73ab748c1645a1f9c361f514d19d94231848ffd56ae19ab2b08d246 -->
## 2026-12-12 — OpenAI Astra 6.3 adds native audio-video understanding and Persistent Mode

OpenAI API documentation covers native audio-and-frame video understanding through the video_read tool, with configurable fps, modalities, compression and crop. It also covers an experimental Persistent Mode with a 24-hour runtime deadline. This is Astra 6.3 (OpenAI GPT-6.3 Astra), not Topaz Labs Astra.

## 2026-12-12 — Astra 6.3 (OpenAI GPT-6.3 Astra) native audio-video understanding and 24-hour Persistent Mode

Astra 6.3 (OpenAI GPT-6.3 Astra) is a multimodal reasoning and coding model. It is distinct from Topaz Labs Astra video upscaling. The OpenAI API Docs cover native joint audio-and-video understanding through the video_read tool. They also cover experimental Persistent Mode across Codex and the API, with a 24-hour continuous deadline.

## 2026-12-12 — Astra 6.3 interactive 3D residential tour test (unverified)

An entry describes a test of Astra 6.3 building an interactive 3D tour for a residential complex. No verified source confirms the output. Nothing verified connects it to Topaz Labs Astra rather than OpenAI Astra 6.3.

### Usage and practices

- Call the video_read API tool for native audio-and-frame video understanding. Set fps, modalities, compression and crop as needed. [Source](https://developers.openai.com/api/docs/guides/tools-video-understanding)
- Turn on experimental Persistent Mode in the OpenAI API for autonomous multi-step reasoning or coding tasks. The maximum runtime deadline is 24 hours. [Source](https://developers.openai.com/api/docs/guides/persistent-reasoning)

### Limits and open questions

- Subject collision: the entry labels this subject as Topaz Labs Astra (astra-release). Every event in the release describes Astra 6.3. English and Chinese search results identified it as OpenAI GPT-6.3 Astra, a multimodal LLM with native audio-video understanding, video_read, and Codex/API Persistent Mode. Topaz Labs Astra / Astra 2 is an unrelated video super-resolution platform. It upscales AI-generated and standard footage to 4K/8K.
- Redirect links, no page paths: English and Chinese web searches returned grounding redirects (vertexaisearch.cloud.google.com/grounding-api-redirect/...) for openai.com, chatgpt.com, topazlabs.com, mindstudio.ai, openai-hub.com, youtube.com, uied.cn, sohu.com, and aliyun.com. The redirects did not show exact page paths, and direct page reading was not allowed. Exact announcement URLs, publication dates, pricing, and Topaz Labs Astra documentation URLs remain unverified and uncited.
- Unverified guide internals and unconfirmed tests: direct page fetching was not allowed. The exact API request and response schemas inside the two cited developers.openai.com guides remain unverified. So do the exact release timestamps, the improved website design generation claims, and the interactive 3D residential complex tour test.

<!-- Retained base: 61618aae34b1674024089d11144c5fdb9c7da936; article blob: e4c599fc71b260935a7e57ed494876ea5e1cdafe -->
