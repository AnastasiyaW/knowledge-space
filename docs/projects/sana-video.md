---
title: "Sana Video: sana-video-audio-update — Sana Video Audio Update"
category: "projects"
date: 2026-11-30
tags: ["project", "sana-video", "sana-video-audio-update"]
aliases: ["Sana Video: sana-video-audio-update"]
---

# Sana Video: sana-video-audio-update — Sana Video Audio Update

SANA-Video 2.5 is a 16B NVIDIA Research audio-video model for practitioners testing synchronized speech, music and effects in generated clips.

**Development line:** project:sana-video · thread sana-video-audio-update  
**Last event:** 2026-11-30 · 3 dated since 2026-11-27 · **Researched:** 2026-12-01 · confidence: high

## What it is

SANA-Video 2.5 supports text, first-frame and last-frame conditioning. After fine-tuning, Ref2AV extends it to reference images, clips and sounds. Reported tests run for 5–15 seconds at 1344×768/768p on a GB200, and model links remain unavailable. Assess the public samples and paper now, but wait for weights and runnable instructions before planning a production workflow.

## Development line

- **2026-11-27 — Sana Video: sana-video-audio-update update.** SANA-Video 2.5 was submitted to arXiv as a 16B audio-video model with 4- and 8-step distilled students. After fine-tuning, Ref2AV provides reference-conditioned generation. (found in research)
- **2026-11-30 — SANA-Video 2.5 adds synchronized audio.** NVIDIA updated the SANA-Video model to version 2.5 with synchronized speech and sound for 5-15 second 768p videos. It has a 14B-parameter video part and a 2B-parameter audio part, plus 4- and 8-step distilled variants. The 8-step variant generates 15 seconds with audio in 14.7 seconds on one GB200.
- **2026-11-30 — SANA-Video 2.5 adds synchronized audio.** NVIDIA updated its SANA-Video model to version 2.5 with synchronized speech and sound. It generates 5-15 second clips at 768p with a 14B-parameter video part and a 2B-parameter audio part. It has 4- and 8-step distilled variants; the 8-step variant generates a 15-second clip with audio in 14.7 seconds on one GB200 GPU.
- **2026-11-30 — other reporting on this date.**
  - The associated paper describes a 16B joint model: a 14B hybrid video stream and a 2B audio stream. It specifies stereo output at 24 fps, conditioning from text and first/last frames, and reference assets only after fine-tuning. The reported 14.7-second figure is end-to-end 8-step generation on one GB200. (2026-11-27) — <https://arxiv.org/abs/2611.37711>

## What changed

**SANA-Video 2.5 — 2026-11-30:** the SANA-Video line added a 14B video stream, a 2B synchronized-audio stream, 4- and 8-step students, and audiovisual generation up to 15 seconds. Public model availability is still marked as forthcoming.

## How to use this

1. Open the public project page, play the audiovisual samples, and inspect the displayed prompts. Then decide whether its short-clip behavior fits the task.
  — <https://nvlabs.github.io/Sana/Video25/>
2. Read the paper and match the proposed input mode—text, first/last frames, or post-fine-tuning reference assets—to the intended workflow.
  — <https://arxiv.org/abs/2611.37711>
3. Check the project page for released model links before scheduling local or production inference. It currently labels the model as forthcoming.
  — <https://nvlabs.github.io/Sana/Video25/>

## Best practices

- Treat the speed figures as measurements tied to GB200 hardware, resolution and deployment. Keep the 14.7-second 8-step baseline separate from the 9.0-second Sol-Engine/MXFP8/tiny-decoder configuration.
  — <https://nvlabs.github.io/Sana/Video25/>
- For future prompt preparation, describe picture, sound and music separately. The reported text encoder is designed to read those long prompt components.
  — <https://arxiv.org/abs/2611.37711>
- Compare preview quality with the intended alternative using matched prompts and hardware. Reported benchmark values are not a universal quality ranking.
  — <https://arxiv.org/abs/2611.37711>

## What practitioners say

- Reddit commenters who reviewed the public samples call the speed promising for real-time work, but question audio naturalness, synchronization and visual quality. These are unverified early impressions, not vendor measurements. (2026-11-30)
  — <https://www.reddit.com/r/StableDiffusion/comments/1y9a9jr/sanavideo_25_16b/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public project page says model links will appear at release. No official downloadable checkpoint, license terms, hardware requirements beyond the reported GB200 tests, or inference instructions for SANA-Video 2.5 were found.
- The two reviewed 2026-11-30 records describe the same SANA-Video 2.5 update, not distinct development steps.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/NVlabs/Sana | NVlabs/Sana | 2026-12-01 |
| https://nvlabs.github.io/Sana/Video25/ | SANA-Video 2.5 · Video with Sound in Seconds | 2026-12-01 |
| https://arxiv.org/abs/2611.37711 | SANA-Video 2.5: Scaling Hybrid Linear Attention for Efficient Audio-Video Generation | 2026-12-01 |
| https://www.reddit.com/r/StableDiffusion/comments/1y9a9jr/sanavideo_25_16b/ | SANA-Video 2.5 16B | 2026-12-01 |
| https://www.arxivdaily.com/papers/2611.37711 | SANA-Video 2.5：扩展混合线性注意力以实现高效音视频生成 | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:sana-video, thread sana-video-audio-update, 3 dated events 2026-11-27 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.