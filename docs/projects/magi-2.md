---
title: MAGI-2
category: projects
date: 2026-08-07
tags: [magi, magi-2, magi-2-preview, project]
aliases: ["MAGI-2"]
---

# MAGI-2

**Development line:** `project:magi-2` · thread `magi-2-preview`  
**Last event:** 2026-08-07 · 1 dated since 2026-08-07 · **Researched:** 2026-09-05 · confidence: high

## What it is

MAGI-2 Preview is a 114B-parameter unified audio-video MoE model for teams generating 10-second clips with synchronized audio locally from text or images.

- T2V creates video from text prompts with joint audio.
- I2V animates a starting frame into video with joint audio.
- Two-stage pipeline generates a preview and refines output up to 1080p.

The model uses 6B active parameters per token, roughly 307 GB of weights, and eight Hopper GPUs. This is an infrastructure-heavy open preview release, not a lightweight API tool.

## Development line

- **2026-08-07 — Sand AI published MAGI-2 preview materials.** The model uses 114B parameters with about 6B active per token on a unified MagiMoE audio-video architecture. Repository documentation limits the release to 10-second clips, a preview stage with a refiner up to 1080p, and T2V and I2V with synchronized sound.

## What changed

2026-08-07 — MAGI-2 Preview became available with weights and inference code. Primary material from Sand AI on 2026-08-05 specifies the scale: 114B parameters, about 6B active per token, and a unified MagiMoE audio-video architecture. Repository documentation limits the release to 10-second clips, a preview stage and refiner up to 1080p, and T2V and I2V with sound.

## How to use this

As of 2026-08-07, practitioners should treat MAGI-2 as a publicly previewed Sand AI project and consult its linked repository, model page, and API v2 documentation before evaluating or integrating it; specific capabilities and access conditions still require direct verification.

1. Prepare a Linux environment with Python 3.12, current CUDA, ffmpeg, and eight NVIDIA Hopper GPUs as required by the inference code.
  — <https://github.com/SandAI-org/MAGI-2-preview>
2. Pull the Docker image or build from source. Specify the image tag matching the commit rather than moving latest for reproducibility.
  — <https://github.com/SandAI-org/MAGI-2-preview>
3. Download the full checkpoint set from sand-ai/MAGI-2-preview into the ckpt folder without renaming directories.
  — <https://huggingface.co/sand-ai/MAGI-2-preview>
4. Run T2V with a text prompt or I2V with a prompt and first frame. The output is a 10-second clip, and 1080p passes through preview and refiner.
  — <https://github.com/SandAI-org/MAGI-2-preview>

## Best practices

- Pin the Docker tag to a specific commit and log it with results, because latest changes.
  — <https://github.com/SandAI-org/MAGI-2-preview>
- Keep the default staged offload for preview and refiner at 1080p, because both components and activations do not fit together even on an 80 GB GPU.
  — <https://github.com/SandAI-org/MAGI-2-preview>
- Use structured prompt expansion for the full 10-second scene when a manual prompt does not set action, framing, and audio.
  — <https://github.com/SandAI-org/MAGI-2-preview>

## Superseded by this

- 2026-08-05 — MAGI-2 Preview is not replaced by a separate publicly dated subsequent release in verified primary sources; documentation marks the distilled variant as coming soon.
- 2026-08-07 — The assumption that MAGI-2 is a ready public API product is obsolete: the verified implementation provides open weights and inference code with cluster requirements.

## Still unknown

- URL https://platform.sand.ai/docs/api-v2 returned no readable documentation during verification, so API features, pricing, limits, and current availability remain unconfirmed.
- Verified primary sources provide no separately dated event after 2026-08-07; changes in the current README cannot be reliably dated as a new release.

## Sources

| source | title | read |
|---|---|---|
| https://sand.ai/blog/magi-2-preview | MAGI-2 Preview: Scaling Video Generation Models Efficiently | 2026-09-05 |
| https://github.com/SandAI-org/MAGI-2-preview | SandAI-org/MAGI-2-preview | 2026-09-05 |
| https://huggingface.co/sand-ai/MAGI-2-preview | sand-ai/MAGI-2-preview | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:magi-2`, thread `magi-2-preview`, 1 dated events 2026-08-07 → 2026-08-07.
- **Practical note:** As of 2026-08-07, practitioners should treat MAGI-2 as a publicly previewed Sand AI project and consult its linked repository, model page, and API v2 documentation before evaluating or integrating it; specific capabilities and access conditions still require direct verification.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:f11c4cb31cacb22e6e1c62bf4f710e1ca99b9def6cab8e1f851a26a09624c147 -->
# 2026-11-29 — MAGI-2 details a 30-second, audio-native video workflow

MAGI-2 is Sand.ai’s hosted video model for creators, businesses, and developers making up-to-30-second 1080p clips with synchronized audio.

### Usage and practices

- Request API access through Sand.ai for business or developer use. The initial application process prioritizes strategic partners. [Source](https://www.ithome.com/1/032/124.htm)
- Individual creators can use LibTV’s MAGI-2 video-generation capability. [Source](https://www.ithome.com/1/032/124.htm)
- Generate from a prompt and optional references: up to 10 images, 5 videos, and 5 audio clips. Add timed shot changes when needed. [Source](https://sand.ai/blog/magi-2)
- Use targeted editing for a localized correction instead of regenerating the whole clip. [Source](https://sand.ai/blog/magi-2)

### What practitioners say

- One practitioner reported platform-dependent output quality. On one host, the result looked plastic, while a free-trial result on Sand.ai’s partner looked better. This is an unverified user observation, not evidence of different model versions. (2026-11-27) [Source](https://www.reddit.com/r/generativeAI/comments/1y6nqmo/magi2_came_out_this_week_30s_1080p_video_with/)
- One practitioner reported waiting roughly 13 minutes for a third-party-hosted generation. Early users should allow for queue time. (2026-11-27) [Source](https://www.reddit.com/r/generativeAI/comments/1y6nqmo/magi2_came_out_this_week_30s_1080p_video_with/)

### Additional evidence

- 2026-11-29: The public release names the model MAGI-2, gives it 480B total and about 28B active parameters, and limits references to 20 items: up to 10 images, 5 videos, and 5 audio clips. It describes the Artificial Analysis score as Sand.ai’s four-task Video Arena average, not an independent price comparison. [Source](https://sand.ai/blog/magi-2)
- 2026-11-29: Chinese reporting says API access was open for applications, with strategic partners prioritized first. Individual creators could use the model through LibTV. The report also gives the per-request caps as 10 images, 5 videos, and 5 audio clips. [Source](https://www.ithome.com/1/032/124.htm)

### Subsequent developments

- 2026-11-24: Sand.ai publicly launched MAGI-2 as its flagship model and said open-source releases and a detailed technical report would follow. [Source](https://sand.ai/blog/magi-2)

### Superseded guidance (retained for history)

- 2026-11-24: For hosted MAGI-2 work, the August MAGI-2 Preview’s roughly 114B-total, roughly 6B-active research configuration is superseded by the 480B-total, roughly 28B-active flagship release. [Source](https://sand.ai/blog/magi-2)

### Limits and open questions

- Sand.ai says an open-source release will follow, but no release date, licence, downloadable flagship weights, or hardware requirements were verified.
- The official release page is dated 2026-11-24. The reviewed intake event is dated 2026-11-29, and is treated as the intake-record date, not the public launch date.
- The supplied cost and Seedance 2.5 comparison were not independently verified here, so they are omitted from the public-news projection.
- Third-party-host output differences and queue times are practitioner reports, not vendor-confirmed product behavior.


<!-- Retained base: 4a10185435270b9a829fe9d4222aceab596efc9c; article blob: 253aef57c71935d870af09fef2226b088a8fc951 -->
