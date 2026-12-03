---
title: "VEED Fabric H3: veed-fabric-h3-avatar-model — Veed Fabric H3 Avatar Model"
category: "projects"
date: 2026-12-02
tags: ["fabric", "project", "veed-fabric-h3", "veed-fabric-h3-avatar-model"]
aliases: ["FABRIC", "VEED Fabric H3: veed-fabric-h3-avatar-model"]
---

# VEED Fabric H3: veed-fabric-h3-avatar-model — Veed Fabric H3 Avatar Model

VEED Fabric H3 is a talking-avatar API for developers who turn one image and a speech recording into a lip-synced video.

**Development line:** project:veed-fabric-h3 · thread veed-fabric-h3-avatar-model  
**Last event:** 2026-12-02 · 3 dated since 2026-12-01 · **Researched:** 2026-12-03 · confidence: medium

## What it is

VEED Fabric H3 takes an image URL, a speech-audio URL, and an optional performance prompt. The prompt controls emotion, gestures, object handling, and camera direction.

Speech audio must be 0.25–14 seconds long. The native render is 768p; 1080p and 2K are upscales.

It is a short-form, prompt-directed avatar endpoint, not a replacement for longer talking-video workflows.

## Development line

- **2026-12-01 — VEED Fabric H3: veed-fabric-h3-avatar-model update.** VEED made Fabric H3 available on its API platform to all API users after early access. The model adds text-prompt control over avatar performance in image-and-audio talking-video generation. (found in research)
- **2026-12-02 — VEED launches Fabric H3 avatar model API.** VEED launched an API for Fabric H3 that turns a photo, audio, and prompt into a talking-head video. Reported specs include native 768p resolution and a maximum audio length of 14 seconds. VEED cited an internal benchmark with a 58.8% win rate; the post questions the test's small sample and the model's similarity to MiniMax H3.
- **2026-12-02 — VEED launches Fabric H3 avatar model API.** VEED released an API for Fabric H3 that turns a photo, audio, and prompts into a talking-head video. The native resolution is 768p, while 1080p and 2K are described as upscales. Maximum audio length is 14 seconds. VEED's internal benchmark showed a 58.8% win rate from 430 votes across 9 models, with only 5 shown in the table; the post's author questions the model's name and whether it is a re-packaged MiniMax H3.
- **2026-12-02 — other reporting on this date.**
  - VEED says Fabric H3 became available to all VEED API users after an early-access period with launch partners. The release page describes it as based on the open-source H3 base, with VEED work on audio input and stability. (2026-12-01) — <https://www.veed.io/newsroom/fabric-h3-is-now-live-veed-api>
  - The endpoint reference lists concrete input constraints: public PNG, JPEG, or WebP image URLs; public speech-audio URLs in WAV, MP3, FLAC, OGG, M4A, or AAC; and asynchronous completion polling. It also confirms that 1080p and 2K are upscales of a 768p render. (undated) — <https://api.veed.io/docs/api/post-v1-fabric-h3>

## What changed

Fabric H3 is VEED's current API option for short talking-avatar clips with optional prompt direction. Its documented workflow adds performance control to image-and-audio generation. Fabric 1.0 and Fabric 2.0 remain the vendor's stated options for longer talking videos.

## How to use this

1. Obtain a VEED API key. Host a supported image and speech-audio file at public HTTPS URLs, and keep the audio between 0.25 and 14 seconds.
  — <https://api.veed.io/docs/api/post-v1-fabric-h3>
2. POST the image URL, audio URL, and optional scene-and-motion prompt to /v1/fabric-h3. Choose 768p, 1080p, or 2K if needed.
  — <https://api.veed.io/docs/api/post-v1-fabric-h3>
3. Use the returned job ID to poll the Fabric H3 job endpoint until it is COMPLETED or FAILED. Then retrieve the MP4 result.
  — <https://api.veed.io/docs/api/post-v1-fabric-h3>

## Best practices

- Use one clearly visible person in the source image and speech audio with the desired delivery. The endpoint transcribes the audio and rejects audio without recognized speech.
  — <https://api.veed.io/docs/api/post-v1-fabric-h3>
- Describe visible actions instead of abstract traits. Use one camera instruction per clip, and keep the prompt to two or three actions for more reliable placement.
  — <https://api.veed.io/models/fabric-h3>
- Use Fabric 1.0 or Fabric 2.0 when the required talking video is longer than 14 seconds.
  — <https://www.veed.io/newsroom/fabric-h3-is-now-live-veed-api>

## What practitioners say

- One community commentator questioned whether the H3 name and the shared 768p and 14-second limits point to a close relationship with MiniMax H3. The commentator also treated VEED's internal comparison as insufficient evidence of a decisive lead. (2026-12-02)
  — <https://tgchannels.org/channel/cgevent?first=17583&lang=all&size=30&start=0>

## Superseded by this

- For short talking clips that need directed gestures, emotion, object interaction, or camera behavior, Fabric H3 supersedes VEED's earlier image-and-audio avatar workflow without prompt control.
  — <https://www.veed.io/newsroom/fabric-h3-is-now-live-veed-api>

## Still unknown

- VEED documents the 58.8% internal-arena result, but this research found no independent evaluation.
- The first-party sources do not establish whether Fabric H3 is a repackaged, fine-tuned, or otherwise related version of MiniMax H3.
- The API reference does not display its own publication date. It is listed as undated rather than assigned an inferred source date.
- No qualifying Simplified-Chinese report of the shipped endpoint or independent practitioner test was found.

## Sources

| source | title | read |
|---|---|---|
| https://www.veed.io/newsroom/fabric-h3-is-now-live-veed-api | Fabric H3 is Now Live on the VEED API: Talking Video You Can Direct | 2026-12-03 |
| https://api.veed.io/models/fabric-h3 | Fabric H3 · VEED API | 2026-12-03 |
| https://api.veed.io/docs/api/post-v1-fabric-h3 | POST /v1/fabric-h3 · VEED API | 2026-12-03 |
| https://tgchannels.org/channel/cgevent?first=17583&lang=all&size=30&start=0 | cgevent — VEED Fabric H3 commentary | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:veed-fabric-h3, thread veed-fabric-h3-avatar-model, 3 dated events 2026-12-01 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
