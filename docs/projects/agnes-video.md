---
title: "Agnes Video"
category: "projects"
date: 2026-12-10
tags: ["agnes-video", "agnes-video-model-releases", "project"]
aliases: ["Agnes Video"]
---

# Agnes Video

**Development line:** project:agnes-video · thread agnes-video-model-releases  
**Last event:** 2026-12-10 · 4 dated since 2026-12-08 · **Researched:** 2026-12-18 · confidence: medium

## What it is

Agnes Video is an API video-generation family for developers and creative teams. Video 2.5 supports text, keyframe, and reference-image workflows. Video 3.0 Preview is a text-to-video route.

The Preview makes native 1080p video with sound, for clips up to 15 seconds. Use 3.0 Preview for short, text-led clips. Keep 2.5 where you need image or reference control.

## Development line

- **2026-12-08 — Agnes Video update.** Agnes Video 3.0 Preview was documented as available on the international service, with priority Agent Plan access. It has model ID `agnes-video-3.0-preview` and a text-only API route.
- **2026-12-10 — Agnes Video 3.0 Preview released in early access.** Agnes AI announced Agnes Video 3.0 Preview, a text-to-video model with native 1080p and sound for 15-second clips. It is in early access. Agnes Video 2.5 was already available, with image and reference inputs and an OpenAI-compatible API.
- **2026-12-10 — Agnes Video 3.0 Preview released in early access.** Agnes AI released the Agnes Video 3.0 Preview. It is a text-to-video model with native 1080p, sound, and 15-second clips. Pricing is $0.08 per second. In early access, it ranked first on Artificial Analysis. Version 2.5 was already generally available at a lower cost, with text, frame, and reference inputs and an OpenAI Videos-compatible API.
- **2026-12-10 — Agnes Video 3.0 Preview released in early access.** Agnes AI, a Singapore-based company, published a preview of its Agnes Video 3.0 model. It makes video with native 1080p and 15-second clips with audio. It is in early access and ranked first on Artificial Analysis. The same release also covers the earlier Agnes Video 2.5, which was already generally available with API compatibility with OpenAI Videos.
- **2026-12-10 — other reporting on this date.**
  - Domestic API pricing is CNY 0.50 per generated second. That figure is not in the event label above. (2026-12-10) [Details](https://www.ithome.com/1/039/640.htm)
  - The benchmark result was 1,178 Elo from 6,362 blind preference votes, in an audio-on text-to-video evaluation. This qualifies the first-place result. (2026-12-10) [Details](https://www.ithome.com/1/039/640.htm)
  - The Preview covers text-to-video only. Image-to-video, multi-reference inputs, and longer cross-shot continuity are still work in progress, not current Preview capabilities. (2026-12-10) [Details](https://www.ithome.com/1/039/640.htm)

## What changed

Agnes Video 2.5 is still the controlled-generation option, with text, keyframe, and reference-image modes. Agnes Video 3.0 Preview adds a text-only route with native 1080p and sound, for clips up to 15 seconds. Image-to-video and multi-reference controls are not part of the Preview route.

## How to use this

1. Use Agnes Video 3.0 Preview only for text-to-video. Set the model ID to `agnes-video-3.0-preview` and the mode to text. [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)
2. Create a generation with `POST /v1/videos`, passing the prompt, model, and mode. Use the documented 1080P setting for the Preview. [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)
3. Store the returned `video_id`, and query that identifier until the generation completes. [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)

## Best practices

- Do not reuse request parameters across Video 2.5, Video 2.5 Flash, and Video V2.0. Their schemas differ, and mixed parameters can cause validation failures. [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)
- Poll a submitted Preview job by `video_id`, not `task_id`. If there is a transient delay, keep polling the same paid job. Do not create a duplicate. [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)

## What practitioners say

- A community API-maintenance guide reports that looking up video results by `task_id`, not `video_id`, can leave requests apparently queued for more than five minutes. (2026-12-10) [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)

## Superseded by this

- Preview documentation that listed 480P and 720P options is obsolete. The community guide's 2026-12-10 cross-check lists only 1080P as currently supported for Agnes Video 3.0 Preview. [SKILL.md](https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md)

## Still unknown

- We could not open Agnes AI's own documentation pages. So current API availability, account eligibility, and pricing are not checked against the first-party source.
- Public evidence separates the Video 2.5 controlled-input modes from the 3.0 Preview text-only route. It does not show whether every account can reach the Preview today.

## Sources

| source | title | read |
|---|---|---|
| https://www.ithome.com/1/039/640.htm | Agnes Video 3.0 Preview登顶Artificial Analysis文生视频榜单 | 2026-12-11 |
| https://github.com/lj1270998580-crypto/Agnes-help-skill/blob/main/SKILL.md | Agnes-help-skill/SKILL.md at main · lj1270998580-crypto/Agnes-help-skill | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:agnes-video, thread agnes-video-model-releases, 4 dated events 2026-12-08 → 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
