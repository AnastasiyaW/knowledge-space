---
title: "Seed Audio — Hosted model availability"
category: "projects"
date: 2026-12-01
tags: ["hosted-model-availability", "project", "seed-audio", "seed-audio-1-5"]
aliases: ["Seed Audio"]
---

# Seed Audio — Hosted model availability

Seed Audio 1.5 is ByteDance’s model for video and audio creators, for sound design, dubbing, and post-production.

**Development line:** project:seed-audio-1-5 · thread hosted-model-availability  
**Last event:** 2026-12-01 · 6 dated since 2026-06-26 · **Researched:** 2026-12-02 · confidence: high

## What it is

Seed Audio 1.5 creates sound scenes from text, audio, and video references. It also supports video dubbing and audio-track separation.

Each generation can run for up to six minutes. Video dubbing supports more than 30 languages.

Use it when the picture is locked and the soundtrack still needs to be created, localized, or separated for post-production. It is not a replacement for a focused text-to-speech model when the task is voice performance only.

## Development line

- **2026-06-26 — Seed Audio 1.0 was referenced through a fal.ai model page.** The Seed Audio development record included a link to fal.ai’s model page for ByteDance Seed Audio 1.0. This records hosted access for the project, but does not establish the model’s original release date or technical capabilities.
- **2026-07-20 — Seed Audio update.** Seed Audio 1.0 was introduced as a scene-audio model. It generated speech, sound effects, ambience, and other coordinated sound elements from a prompt. It supported up to two minutes in one pass and was available through BytePlus. (found in research)
- **2026-11-30 — Seed Audio update.** ByteDance officially introduced Seed Audio 1.5 as the next Seed Audio generation. It added video reference, six-reference conditioning, six-minute output, multilingual video dubbing, and instruction-guided audio separation. (found in research)
- **2026-12-01 — ByteDance launches Seed Audio 1.5 with 6-minute generation and video dubbing.** ByteDance launched the multimodal audio model Seed Audio 1.5 on Dreamina and the BytePlus ModelArk cloud API. Single-pass generation grew from 120 to 360 seconds. The release added synchronized dialogue, sound effects, ambience and music generation, prompt-guided audio separation, and video dubbing in over 30 languages. SeedTTS 3.0 was released in parallel on Dreamina.
- **2026-12-01 — ByteDance releases Seed Audio 1.5 video-to-audio model.** ByteDance announced Seed Audio 1.5 as a video-to-audio model with longer single-generation output \(up to 6 minutes, up to 6 audio references\), multilingual dubbing in 30\+ languages with timing adjustment, and per-track separation of vocals, music, and effects. It is available through Volcano Engine and CapCut, with API access through Volcano Ark.
- **2026-12-01 — ByteDance releases Seed Audio 1.5 video-to-audio model.** As of the post dated 2026-12-01, Seed Audio 1.5 generates synchronized dialogue, music, and sound effects from video. Generation length increased from 2 to 6 minutes. The model supports up to six audio references, dubbing in over 30 languages, and per-track separation. It is offered through Volcano Engine \(Volcano Ark API\) and within the ByteDance ecosystem, including CapCut.
- **2026-12-01 — other reporting on this date.**
  - The official announcement is dated 2026-11-30, one day before this event record. It says that Seed Audio 1.5 accepts video as a reference alongside text and audio, accepts up to six audio references, separates output by speaker or sound category, and supports over 30 languages for video dubbing. (2026-11-30) — <https://seed.bytedance.com/zh/seedaudio1_5>
  - The official announcement says the six-minute maximum replaces Seed Audio 1.0’s two-minute single-pass limit. It also extends timestamp control beyond dialogue to sound effects, ambience, and music. (2026-11-30) — <https://seed.bytedance.com/zh/seedaudio1_5>
  - The official announcement describes instruction-guided separation. Audio plus a text instruction can identify and extract requested sounds or combinations, rather than only returning a fixed set of stems. (2026-11-30) — <https://seed.bytedance.com/zh/seedaudio1_5>

## What changed

Seed Audio 1.5 moves the Seed Audio line from text-led scene audio toward video-conditioned sound creation. It also adds longer single-pass output, multilingual dubbing, and separable production tracks.

## How to use this

1. Open the ByteDance Seed model catalogue and choose the Seed Audio 1.5 Dreamina route.
  — <https://seed.bytedance.com/en/models/>
2. Sign in to Dreamina and open its AI Audio surface before creating a generation.
  — <https://dreamina.capcut.com/ai-tool/home?need_login=true&type=audio>
3. For a video-led soundtrack, provide the picture and write the dialogue and sound cues. Then review the generated dialogue, effects, ambience, and music against the cut.
  — <https://www.woshipm.com/ai/6503440.html>
4. For post-production, request separated tracks. Bring the returned voice, effects, ambience, or music into the mix instead of regenerating the whole soundtrack for one adjustment.
  — <https://seed.bytedance.com/zh/seedaudio1_5>

## Best practices

- Use Seed Audio 1.5 for complete video soundscapes, audiobooks, track separation, and localization. Use Seed TTS 3.0 when the requirement is tightly controlled voice acting or high-volume voice-only work.
  — <https://post.smzdm.com/p/al34gm8o/>
- Write a complete dialogue script for video-reference work. One practitioner reports that an effects-only request was rejected until dialogue was supplied.
  — <https://post.smzdm.com/p/al34gm8o/>
- Keep audio elements separable when later mix changes are likely. That lets music or effects be adjusted without rerunning the full generation.
  — <https://www.woshipm.com/ai/6503440.html>

## What practitioners say

- One practitioner found that video-reference generation can create a coherent replacement soundtrack for silent-film, game, and audiobook examples. They treat this as a creative workflow, not a benchmark result. (2026-12-01)
  — <https://www.woshipm.com/ai/6503440.html>
- One practitioner reports that the model is most useful after picture lock because its separated tracks can enter a conventional post-production mix. The same test encountered a dialogue-required validation error for an effects-only prompt. (2026-12-01)
  — <https://post.smzdm.com/p/al34gm8o/>

## Superseded by this

- Seed Audio 1.0’s two-minute single-pass limit is superseded by Seed Audio 1.5’s stated six-minute maximum.
  — <https://seed.bytedance.com/zh/seedaudio1_5>
- Seed Audio 1.0’s planned future support for video references, multitrack audio, and controllable multilingual translation is superseded by Seed Audio 1.5’s announced capabilities in those areas.
  — <https://seed.bytedance.com/zh/seedaudio1_5>

## Still unknown

- The official Seed Audio 1.5 announcement is Chinese-language. Its English project page was publicly reachable but did not expose the substantive announcement text to the research surface.
- Public first-party pages reviewed establish Dreamina as a route to try Seed Audio 1.5, but do not establish the exact availability, pricing, or API contract for every ByteDance regional surface.
- The reviewed event date is 2026-12-01, while the official announcement is dated 2026-11-30. The public sources do not explain the one-day difference.
- The two no-URL event records cannot be independently tied to distinct original public items, though their reviewed claims align with the official 2026-11-30 announcement.

## Sources

| source | title | read |
|---|---|---|
| https://seed.bytedance.com/zh/seedaudio1_5 | Seed Audio 1.5 正式发布 | 2026-12-02 |
| https://seed.bytedance.com/en/models/ | Seed Models | 2026-12-02 |
| https://dreamina.capcut.com/ai-tool/home?need_login=true&type=audio | Dreamina: All-in-One AI Video & Image Generator | 2026-12-02 |
| https://seed.bytedance.com/en/blog/from-speech-to-audio-creation-introducing-the-seed-audio-1-0-audio-creation-model | From Speech to Audio Creation \| Introducing the Seed Audio 1.0 Audio Creation Model | 2026-12-02 |
| https://www.woshipm.com/ai/6503440.html | 音频创作的 Seedance 时刻来了｜Seed Audio 1.5 多模态实测 | 2026-12-02 |
| https://post.smzdm.com/p/al34gm8o/ | 连测字节两款音频模型，我觉得比赛已经被杀死了 | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:seed-audio-1-5, thread hosted-model-availability, 6 dated events 2026-06-26 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
