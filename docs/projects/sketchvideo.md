---
title: SketchVideo
category: projects
date: 2025-04-07
tags: [project, sketchvideo, sketchvideo-development]
aliases: ["SketchVideo"]
---

# SketchVideo

**Development line:** `project:sketchvideo` · thread `sketchvideo-development`  
**Last event:** 2025-04-07 · 2 dated since 2023-11-28 · **Researched:** 2026-09-04 · confidence: high

## What it is

SketchVideo is not a single tool for work today, but a name collision. — Sketch Video Synthesis (2023): optimizes Bézier curves over an input video and exports vector SVG for stylization, redrawing and compositing. — Sketch-based Video Generation and Editing (2025): generates or edits a clip from text and one or two keyframe sketches. Limit of the current 2025 code: up to 49 frames at 720×480; for A100 the authors state about 21 GB / 95 s for SketchGen and 23 GB / 230 s for SketchEdit. Conclusion: choose by the author's repository, not by the name.

## Development line

- **2023-11-28 — SketchVideo project resources were made available.** The published code optimizes per-frame Bézier curves with CLIP semantics and inter-frame consistency, turning the source video into an SVG sketch.
- **2025-04-07 — A later SketchVideo resource set was linked.** A different project provided code and weights for generating and locally editing video from one or two keyframe sketches, based on CogVideo-2b.

## What changed

2023-11-28 — Sketch Video Synthesis: the published code optimizes per-frame Bézier curves with CLIP semantics and inter-frame consistency, turning the source video into an SVG sketch. 2025-04-07 — SketchVideo: a different project provided code and weights for generating and locally editing video from one or two keyframe sketches, based on CogVideo-2b.

Neither of these steps is an update to the other: these are two different projects with the same name.

## How to use this

As of 2025-04-07, practitioners should compare the later geometrylearning.com and IGLICT-linked resources with the 2023 project resources before selecting a SketchVideo implementation.

1. For the generative project, create a Python 3.10 environment and install dependencies; the repository requires diffusers==0.30.1.
  — <https://github.com/IGLICT/SketchVideo>
2. Download the SketchGen or SketchEdit weights and the base CogVideo-2b model, then set their paths in the scripts or config.py.
  — <https://github.com/IGLICT/SketchVideo>
3. For generation, prepare a 720×480 sketch on one or two frames and run test_sketch_gen_single.sh or test_sketch_gen_two.sh.
  — <https://github.com/IGLICT/SketchVideo>
4. For editing, prepare a 49-frame 720×480 video, a keyframe sketch and masks of the editable areas, then run test_sketch_edit.sh.
  — <https://github.com/IGLICT/SketchVideo>
5. For video vectorization, use the separate 2023 repository: install dependencies, prepare a clip shorter than 70 frames with masks, build the atlas and run operate_clipavideo.sh.
  — <https://github.com/yudianzheng/SketchVideo>

## Best practices

- Do not mix the weights, instructions and results of the two repositories: their authors, tasks and pipelines are different.
  — <https://github.com/yudianzheng/SketchVideo>
- For SketchVideo 2025, start with one or two keyframe sketches at exactly 720×480; for editing, the input clip must contain 49 frames.
  — <https://github.com/IGLICT/SketchVideo>
- If the result of the generative project is unstable, try other seeds; the authors do not explicitly guarantee success on every run. Fewer DDIM steps reduce inference time.
  — <https://github.com/IGLICT/SketchVideo>
- For the 2023 project, limit the input clip to fewer than 70 frames and prepare foreground object masks before building the atlas.
  — <https://github.com/yudianzheng/SketchVideo>

## Superseded by this

- 2025-04-07: the assumption that IGLICT/SketchVideo is a new version of yudianzheng/SketchVideo is wrong; it is an independent CVPR 2025 project.
- 2025-04-01: for the task of sketch-based generation or editing, IGLICT/SketchVideo with weights applies; it is not a replacement for the SVG vectorization from the 2023 project.

## Still unknown

- The page http://geometrylearning.com/SketchVideo/ was unavailable at the time of checking, so its content was not used.
- No evidence of a shared codebase, team or continuity between the 2023 and 2025 repositories was found; they should be tracked as two separate subject_keys.
- 2023-11-28 — the arXiv primary source from 2023-11-26 specifies the authors (Yudian Zheng, Xiaodong Cun, Menghan Xia, Chi-Man Pun) and that the method optimizes Bézier curves with a CLIP semantic loss and an atlas-based consistency loss; source https://arxiv.org/abs/2311.15306.
- 2025-04-07 — the repository specifies the names of the SketchGen and SketchEdit weights, the CogVideo-2b base and the 49-frame 720×480 limit; the README dates the code and weights release to 2025-04-01; source https://github.com/IGLICT/SketchVideo.
- 2023-11-26 — the arXiv preprint Sketch Video Synthesis was published; source https://arxiv.org/abs/2311.15306.
- 2025-03-30 — a project page was launched for the independent SketchVideo and the arXiv preprint was updated; source https://github.com/IGLICT/SketchVideo.
- 2025-04-01 — code and weights were published for the independent SketchVideo; source https://github.com/IGLICT/SketchVideo.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/yudianzheng/SketchVideo | yudianzheng/SketchVideo — Sketch Video Synthesis | 2026-09-05 |
| https://sketchvideo.github.io/ | Sketch Video Synthesis project page | 2026-09-05 |
| https://arxiv.org/abs/2311.15306 | Sketch Video Synthesis | 2026-09-05 |
| https://github.com/IGLICT/SketchVideo | IGLICT/SketchVideo — Sketch-based Video Generation and Editing | 2026-09-05 |
| https://arxiv.org/abs/2503.23284 | SketchVideo: Sketch-based Video Generation and Editing | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:sketchvideo`, thread `sketchvideo-development`, 2 dated events 2023-11-28 → 2025-04-07.
- **Practical note:** As of 2025-04-07, practitioners should compare the later geometrylearning.com and IGLICT-linked resources with the 2023 project resources before selecting a SketchVideo implementation.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
