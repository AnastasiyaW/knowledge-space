---
title: Frame Extractor
category: projects
date: 2026-08-21
tags: [frame-extractor, project]
aliases: ["Frame Extractor"]
---

# Frame Extractor

**Development line:** `project:frame-extractor` · thread `frame-extractor`  
**Last event:** 2026-08-21 · 1 dated since 2026-08-21 · **Researched:** 2026-09-05 · confidence: high

## What it is

Frame Extractor is a local GUI and CLI for turning video into a sequence of frames for SfM and Gaussian Splatting. - adapts frame density to camera motion; - supports a fixed interval, selected regions of the timeline and manual export; - saves JPEG/PNG, a CSV manifest, settings and a summary next to the frames. The current test release is v0.2.0-rc.2; macOS Apple Silicon remains the main manually tested platform. Verdict: for preparing video footage for 3D reconstruction, use the new C++ GUI project, not the original Python CLI.

## Development line

- **2026-08-21 — Frame Extractor repository linked as a project development reference.** On 2026-08-21, the Frame Extractor development line included a link to its GitHub repository. This establishes a dated public reference for the project, but the available evidence does not identify a specific release, feature, change, or operational capability.

## What changed

2026-08-15 — the original Python Frame Extractor got a reworked timing pipeline, stricter tests, timestamped frame manifests and mandatory extraction of the last successfully processed frame. 2026-08-21 — Frame Extractor was available as a Python tool that tracks a regular grid of points via dense OpenCV DIS optical flow and selects keyframes by accumulated displacement and point loss. 2026-09-05 — the original repository is marked as a project whose further development has moved to Adaptive Frame Extractor: a cross-platform C++20 application with a GUI, CLI, timeline regions and ready-made packages.

## How to use this

As of 2026-08-21, practitioners should treat the linked Frame Extractor repository as the dated project reference to inspect before relying on its workflow; its capabilities and release status remain unverified.

1. Open Adaptive Frame Extractor, drag in the video and choose the output directory.
  — <https://github.com/morishuz/adaptive-frame-extractor>
2. Choose Low, Medium or High for adaptive selection, or a fixed interval; if needed, mark the required regions on the timeline.
  — <https://github.com/morishuz/adaptive-frame-extractor>
3. Choose JPEG or PNG and run the extraction; use keyframes.csv and summary.txt as the input manifest for COLMAP or Gaussian Splatting.
  — <https://github.com/morishuz/adaptive-frame-extractor>
4. For automation, run the CLI: ./build/release/frame-extractor input.mp4 --output-dir output.
  — <https://github.com/morishuz/adaptive-frame-extractor>

## Best practices

- For uneven camera motion, start with the adaptive preset: a fixed interval creates duplicates at stops and may leave insufficient overlap during fast motion.
  — <https://github.com/morishuz/adaptive-frame-extractor>
- Limit extraction to useful timeline regions and keep the CSV manifest together with the images, so that the reconstruction can be reproduced.
  — <https://github.com/morishuz/adaptive-frame-extractor>
- In the legacy CLI, always pass configs/default.yaml explicitly for a reproducible run; the DIS, grid, motion estimation and threshold parameters are collected in one YAML file.
  — <https://github.com/morishuz/frame-extractor>

## Superseded by this

- 2026-09-05 — the recommendation to install and develop the Python project via uv is obsolete for new users: the repository itself directs further development to Adaptive Frame Extractor.
- 2026-09-05 — the Python-only run with environment setup has been replaced by a ready-made cross-platform GUI application; the legacy CLI remains usable for existing scripts.

## Still unknown

- For the date 2026-08-21 there is no separate dated primary source besides the link to the original repository; no dated finding is recorded for it. The launch dates of Adaptive Frame Extractor and v0.2.0-rc.2 could not be confirmed via the available GitHub Releases page.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/morishuz/frame-extractor | GitHub — morishuz/frame-extractor | 2026-09-05 |
| https://github.com/morishuz/frame-extractor/commits/main/ | GitHub — commit history for morishuz/frame-extractor | 2026-09-05 |
| https://github.com/morishuz/adaptive-frame-extractor | GitHub — morishuz/adaptive-frame-extractor | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:frame-extractor`, thread `frame-extractor`, 1 dated events 2026-08-21 → 2026-08-21.
- **Practical note:** As of 2026-08-21, practitioners should treat the linked Frame Extractor repository as the dated project reference to inspect before relying on its workflow; its capabilities and release status remain unverified.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
