---
title: "PixVerse"
category: "projects"
date: 2026-12-16
tags: ["pixverse", "pixverse-v7", "project", "public-availability"]
aliases: ["PixVerse"]
---

# PixVerse

**Development line:** project:pixverse-v7 · thread public-availability  
**Last event:** 2026-12-16 · 5 dated since 2024-02-09 · **Researched:** 2026-12-17 · confidence: high

## What it is

PixVerse V7 is a Preview video-generation model for creators and API teams.

- Text-to-video
- Image-to-video
- Reference-to-video, where text, images, video, and audio references direct the generated scene
- Timestamps, with 0.1-second cues
- Native audio
- Output up to 2K

Documented output runs from 3 to 60 seconds.

It suits directed short-form and longer sequence experiments. Confirm the account-specific mode and cost before you commit to a delivery.

## Development line

- **2024-02-09 — PixVerse public website was recorded.** On 2024-02-09, the entry tied PixVerse to the public pixverse.ai website. It is the earliest reference in this line, and it points to a public web endpoint for the project. The link alone does not establish a launch date, version, or capabilities.
- **2025-04-29 — PixVerse web app and iOS listing were referenced.** On 2025-04-29, the references included the PixVerse web app and an iOS App Store listing, alongside the service website. That shows both web and iOS access routes were being pointed to by then. It does not show that either route launched, changed version, or gained a capability on that date.
- **2026-12-13 — PixVerse update.** PixVerse published V7 Preview guidance comparing it with V6. Per-generation duration moved from 1-15 seconds on V6 to 3-60 seconds on V7. The guide lists 0.1-second timestamp cues, combined image/video/audio references, and a 2K ceiling. It warns that longer-mode settings, access, and pricing are still being tuned. (found in research)
- **2026-12-15 — PixVerse update.** PixVerse announced V7 in Chinese as its new flagship model. It says the beta mode can generate up to 60 seconds of continuous video, with native audio and up to 2K output. (found in research)
- **2026-12-16 — PixVerse V7 generates videos up to 60 seconds long with native sound.** V7 generates videos from 3 to 60 seconds. The minute-long mode is in beta, with native resolution up to 2K. API prices run from $2.13 per minute at 480p to $16 at 1440p. Sound is included in the price.
  - The public V7 model page names the release PixVerse V7 Preview. It says access and supported setting combinations can vary by account and mode. (undated) — <https://app.pixverse.ai/model/pixverse-v7>
  - The API documentation names the API model identifier as \`v7\`. It lists 3-60 second output and 480p through 2K resolution. It says audio is enabled by setting \`generate\_audio\_switch\` to true. (undated) — <https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0>
  - The pricing documentation bills V7 per generated second: 8 Credits per second at 480p and 60 Credits per second at 2K. That is approximately US$2.133 and US$16.000 for 60 output seconds. The rate is the same with or without output audio. (undated) — <https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0>

## What changed

V7 extends the V6 workflow from short clips toward longer, reference-led sequences with audio. The listed resolution ceiling is higher, and the timing controls are more explicit.

## How to use this

1. Choose Text to Video for a written idea. Choose Image to Video to animate an opening image. Choose Reference to Video when supplied material should guide characters, products, motion, camera work, or sound.
  — <https://app.pixverse.ai/guide/pixverse-v7>
2. Set the duration, resolution, aspect ratio, and, for API requests, the \`v7\` model parameters. Enable \`generate\_audio\_switch\` when you need native audio.
  — <https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0>
3. Write a concrete scene brief. Then add reference labels, camera directions, timing cues, and sound direction only where they change the result.
  — <https://app.pixverse.ai/guide/pixverse-v7>
4. Review the rendered sequence, including timing, sound, and pronunciation, before you publish. Confirm the live creator's available combinations and Credits cost before generating.
  — <https://app.pixverse.ai/model/pixverse-v7>

## Best practices

- Start prompts with subject, setting, action, and intended result. Add references, camera direction, timing, and sound only where they matter. Keep instructions concrete and consistent.
  — <https://app.pixverse.ai/guide/pixverse-v7>
- Use clear references and stable names for recurring characters or products. Repeat essential appearance, clothing, structure, material, position, and prop details.
  — <https://app.pixverse.ai/guide/pixverse-v7>
- Treat timestamp cues as pacing guidance, not a frame-accurate edit guarantee. Inspect the render when an exact logo reveal or musical hit matters.
  — <https://pixverse.ai/en/blog/pixverse-v7-vs-v6>
- Estimate API cost from output resolution and duration. Then reconcile against the final account ledger. Reference-video inputs add billable video seconds.
  — <https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0>

## What practitioners say

- One community post recommends testing framing and timing at 480p first. Then it suggests rerunning only the kept prompts at 1080p or 2K. It presents V7 as the choice for longer clips, timestamp cues, multimodal references, or 2K output, against Kling 4.5 Preview. (2026-12-16)
  — <https://www.reddit.com/r/reAPIOfficial/comments/1ym0rng/pixverse_v7_kung_fu_santa_preview_on_reapi_ai/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Some current material calls V7 a Preview. The release announcement says it is live. Exact availability depends on the account and mode.
- The public pricing page is undated. The listed API rates are current observations, not a dated release-price record.
- Not every current English product or API page repeats the beta wording of the dated event. The Chinese release announcement supports it. Keep it qualified as a beta or Preview capability.

## Sources

| source | title | read |
|---|---|---|
| https://app.pixverse.ai/model/pixverse-v7 | PixVerse V7 AI Video Creation \| PixVerse | 2026-12-17 |
| https://app.pixverse.ai/guide/pixverse-v7 | Introducing PixVerse V7 | 2026-12-17 |
| https://docs.platform.pixverse.ai/text-to-video-generation-13016634e0 | Text-to-Video - PixVerse Platform Docs | 2026-12-17 |
| https://docs.platform.pixverse.ai/pixverse-api-pricing-2394995m0 | PixVerse API Pricing - PixVerse Platform Docs | 2026-12-17 |
| https://pixverse.ai/en/blog/pixverse-v7-vs-v6 | PixVerse V7 vs V6: What Changed for Video Creators? \| PixVerse | 2026-12-17 |
| https://pixverse.ai/zh/blog/pixverse-unveils-v7 | PixVerse 发布 V7：更快、更精准、更低成本的前沿 AI 视频模型 \| PixVerse | 2026-12-17 |
| https://www.reddit.com/r/reAPIOfficial/comments/1ym0rng/pixverse_v7_kung_fu_santa_preview_on_reapi_ai/ | PixVerse V7 \("Kung Fu Santa Preview"\) on reAPI AI: Pricing \($0.032/s\), 60s Single-Pass, 0.1s Cues & How to Use It : r/reAPIOfficial | 2026-12-17 |

## Agent brief {#agent-brief}

- **Subject:** project:pixverse-v7, thread public-availability, 5 dated events 2024-02-09 → 2026-12-16.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above decide what is obsolete.
