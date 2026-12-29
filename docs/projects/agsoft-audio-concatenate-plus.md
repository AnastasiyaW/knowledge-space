---
title: "AGSoft Audio Concatenate Plus"
category: "projects"
date: 2026-12-04
tags: ["agsoft-audio-concatenate-plus", "agsoft-audio-concatenate-plus-releases", "project"]
aliases: ["AGSoft Audio Concatenate Plus"]
---

# AGSoft Audio Concatenate Plus

AGSoft Audio Concatenate Plus is a ComfyUI node that joins audio into one file, with concat or crossfade and loudness normalization.

**Development line:** project:agsoft-audio-concatenate-plus · thread agsoft-audio-concatenate-plus-releases  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: medium

## What it is

AGSoft Audio Concatenate Plus is a ComfyUI output node that joins audio into one file. It does concat or crossfade, EBU R128 loudness normalization and fades, and writes MP3/WAV/FLAC/OGG/M4A. The announced current interface takes up to 20 universal inputs. Use it when a workflow needs one rendered audio asset, not a chain of pairwise joins.

## Development line

- **2026-12-04 — AGSoft Audio Concatenate Plus update adds up to 20 audio inputs and preview save mode.** On 2026-12-04 the author announced an update to the AGSoft Audio Concatenate Plus ComfyUI node. It adds universal audio\_N inputs \(up to 20, accepting audio, file paths, or video audio tracks\). It adds a save\_mode option with direct and preview modes. It also indexes filenames automatically so files are not overwritten. The node still joins by concat or crossfade, normalizes loudness and writes several output formats.
  - The update describes eight selectable crossfade curves. Preview mode writes only to temporary storage. Output metadata covers duration, timecode, file size, sample rate and channel count. (2026-12-04) — <https://telemoon.app/channel/gos_comfy>

## What changed

The node now has universal audio\_N sockets, a preview-only save mode and output filenames that do not collide. Concat, crossfade, normalization and format controls stay as they were.

## How to use this

1. Install or update the comfyui-AGSoft custom-node pack, then restart ComfyUI.
  — <https://github.com/Art-xmaster/comfyui-AGSoft/blob/main/README.md>
2. Add AGSoft Audio Concatenate Plus from AGSoft/Audio. Connect two or more audio, file-path or video-track inputs.
  — <https://telemoon.app/channel/gos_comfy>
3. Choose concat or crossfade, pick the output format and save\_mode, then run the workflow. Use preview when the result should stay temporary.
  — <https://telemoon.app/channel/gos_comfy>

## Best practices

- Use preview mode for intermediate audio, so temporary renders do not fill the ComfyUI output storage.
  — <https://telemoon.app/channel/gos_comfy>
- Keep a crossfade shorter than the shortest clip. The earlier implementation clamps an overlong crossfade to avoid an invalid join.
  — <https://raw.githubusercontent.com/Art-xmaster/comfyui-AGSoft/main/AGSoft_Audio_Concatenate_Plus.py>

## Superseded by this

- Guidance for the earlier fixed 2–10 input interface is superseded by the announced universal audio\_N design, which takes up to 20 tracks.
  — <https://telemoon.app/channel/gos_comfy>

## Still unknown

- The public GitHub source snapshot still shows a 2–10 input selector, no save\_mode and direct output writing. It was crawled before the 2026-12-04 announcement, so the current repository could not be checked against a fresh dated commit.

## Sources

| source | title | read |
|---|---|---|
| https://telemoon.app/channel/gos_comfy | GOS the recorded link statistics — Telemoon | 2026-12-05 |
| https://github.com/Art-xmaster/comfyui-AGSoft | Art-xmaster/comfyui-AGSoft | 2026-12-05 |
| https://github.com/Art-xmaster/comfyui-AGSoft/blob/main/README.md | comfyui-AGSoft README | 2026-12-05 |
| https://raw.githubusercontent.com/Art-xmaster/comfyui-AGSoft/main/AGSoft_Audio_Concatenate_Plus.py | AGSoft Audio Concatenate Plus source file | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:agsoft-audio-concatenate-plus, thread agsoft-audio-concatenate-plus-releases, 1 dated event, 2026-12-04 → 2026-12-04.
- **Practical note:** usage and practice are in the sections above, with their limits.
- **Confidence:** medium. The dated entries under "Superseded by this" say what is obsolete.

<!-- live-update:6767eff71ae0674b6b075f54aecdff9b4b7cd6b828ee7e39e41b00392da8612c -->
## 2026-12-04 — AGSoft Audio Concatenate Plus adds universal audio inputs and preview saving

The update adds up to 20 audio\_N inputs. Each one takes ComfyUI AUDIO, a file path, or VIDEO audio. It also adds direct or temporary preview saving and indexed output filenames.

### Usage and practices

- Install or update the comfyui-AGSoft custom-node pack through ComfyUI Manager, or clone the repository into ComfyUI/custom\_nodes. Then restart ComfyUI. [Source](https://github.com/Art-xmaster/comfyui-AGSoft)
- Add AGSoft Audio Concatenate Plus from AGSoft/Audio. Connect two or more AUDIO, file-path, or VIDEO-audio inputs. [Source](https://telemoon.app/ru/channel/prompt_by_art/posts)
- Choose concat or crossfade, the output format and the save mode, then run the workflow. Use preview when the render should stay temporary. [Source](https://telemoon.app/ru/channel/prompt_by_art/posts)
- Use preview mode for intermediate renders, so experimental outputs do not pile up in the ComfyUI output directory. [Source](https://telemoon.app/ru/channel/prompt_by_art/posts)
- Use direct mode only when the merged file is meant to stay as a workflow output. Automatic indexing stops nodes with the same name from overwriting each other. [Source](https://telemoon.app/ru/channel/prompt_by_art/posts)

### Additional evidence

- 2026-12-04: Each universal audio\_N socket accepts an AUDIO object, a file-path string, or VIDEO input. Audio from VIDEO is extracted automatically. The node also gets an AUDIO output and metadata: duration, timecode, file size, sample rate and channel count. Preview mode writes only to temporary storage, not to the output directory. [Source](https://telemoon.app/ru/channel/prompt_by_art/posts)

### Superseded guidance (retained for history)

- 2026-12-04: The earlier 2–10 input-count interface is superseded by the announced universal audio\_N design with up to 20 inputs. [Source](https://telemoon.app/ru/channel/prompt_by_art/posts)

### Limits and open questions

- The public GitHub source we can see still documents a 2–10 input selector and does not expose save\_mode. So the announced 2026-12-04 implementation cannot be checked against a fresh public repository commit.


<!-- Retained base: 21a6464fe42c378c374e9c898f2a99dc051246b4; article blob: bc99e9dbcff0d44499ba6d2d8cfe48c1d7ec243a -->
