---
title: ONYX Ai Matte
category: projects
date: 2026-03-10
tags: [onyx-ai-matte, project]
aliases: ["ONYX Ai Matte"]
---

# ONYX Ai Matte

**Development line:** `project:onyx-ai-matte` · thread `onyx-ai-matte`  
**Last event:** 2026-03-10 · 1 dated since 2026-03-10 · **Researched:** 2026-09-05 · confidence: medium

## What it is

ONYX Ai Matte is a local OFX tool for rotoscoping and alpha extraction in Nuke, DaVinci Resolve, Fusion, Flame and Natron. Capabilities: box/point/text/mask prompts, tracking of up to 16 objects, VitMatte/MeMatte edge refinement, export of baked masks. Limit: Windows requires an NVIDIA RTX 20-series or newer and 6 GB VRAM; macOS requires Apple Silicon and macOS 15+; the result usually covers 60–80% of the matte, and the compositor does the final finishing. Verdict: a practical alternative to Magic Mask for a local OFX pipeline, but not a replacement for quality control of the final mask.

## Development line

- **2026-03-10 — ONYX Ai Matte project resources were linked.** On 2026-03-10, the ONYX Ai Matte development line was associated with its project website and a Hugging Face resource link. The dated links establish an externally accessible project reference, but do not establish a specific release, model version, capability, or change without the original post or research.

## What changed

2026-03-10 — the link in the event led to ONYX's official site; no independent dated confirmation of a specific change on this day was found. 2026-03-24 — ONYX Ai Matte v2.5 was published: five operating modes, auto-tracking, text/mask prompts and multi-object segmentation. 2026-07-17 — v3.1.0 added input color management for ACES/OCIO, proxy activation and stability fixes. 2026-08-03 — v3.2.0 added Apple Silicon/macOS and Flame. 2026-08-12 — v3.3.0 increased the tracked-mask cache to about 12,000 6K frames. 2026-08-31 — v3.4.0 added separate channels for the object mask and unknown zone in Refiner Direct.

## How to use this

From 2026-03-10, practitioners should treat ONYX Ai Matte as a separately linked project/resource line and verify current availability and usage against its official site and Hugging Face resource before adoption.

1. Close the host, install the current package, then restart the host and add the ONYX Ai Matte v3 OFX effect; the 7-day trial starts when the node is first added.
  — <https://onyxofx.com/docs/>
2. Feed the clip into Source, select the object with a box/point/text/mask prompt on the first frame, and run a single-pass playback for sequential tracking.
  — <https://onyxofx.com/docs/>
3. Check the mask, adjust the edge with VitMatte/MeMatte, and if needed bake a PNG/EXR sequence into a separate folder.
  — <https://onyxofx.com/docs/>

## Best practices

- Turn Loop off during tracking; for a full pass from the first frame in both directions, use Bounce/Ping-Pong.
  — <https://onyxofx.com/docs/>
- For a track that is unstable or cut off on fast motion, increase Crop Padding or turn off Crop Mode.
  — <https://onyxofx.com/docs/>
- Do not accept an AI matte without checking: the tool is designed for roughly 60–80% of the result, leaving the final finishing to the compositor.
  — <https://onyxofx.com/docs/>

## Superseded by this

- 2026-08-31 — Refiner Direct Mode is replaced by the assignment of object mask and unknown zone to separate input channels in v3.4.0.
- 2026-08-12 — the earlier small tracking cache is replaced by the compressed cache of v3.3.0.
- 2026-08-03 — the state before macOS/Flame support is outdated after v3.2.0.

## Still unknown

- The official release notes contain no entry for 2026-03-10; therefore a specific version or feature cannot be reliably attributed to that day.

## Sources

| source | title | read |
|---|---|---|
| https://onyxofx.com/ | ONYX Ai Matte — AI Roto for Nuke & Resolve. No Subscription | 2026-09-05 |
| https://onyxofx.com/docs/ | ONYX Ai Matte Documentation | Install and Parameters | 2026-09-05 |
| https://onyxofx.com/release-notes/ | Release Notes — ONYX Ai Matte | 2026-09-05 |
| https://www.cgchannel.com/2026/03/onyx-ai-matte-automatically-generates-masks-from-video-footage/ | ONYX Ai Matte automatically generates masks from video | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:onyx-ai-matte`, thread `onyx-ai-matte`, 1 dated events 2026-03-10 → 2026-03-10.
- **Practical note:** From 2026-03-10, practitioners should treat ONYX Ai Matte as a separately linked project/resource line and verify current availability and usage against its official site and Hugging Face resource before adoption.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
