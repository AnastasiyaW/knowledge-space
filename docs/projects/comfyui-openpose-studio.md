---
title: OpenPose Studio for ComfyUI — Project development
category: projects
date: 2026-07-28
tags: [comfyui-openpose-studio, comfyui_openpose_studio, project, project-development]
aliases: ["OpenPose Studio for ComfyUI"]
---

# OpenPose Studio for ComfyUI — Project development

**Development line:** `project:comfyui-openpose-studio` · thread `project-development`  
**Last event:** 2026-07-28 · 1 dated since 2026-07-28 · **Researched:** 2026-09-05 · confidence: high

## What it is

OpenPose Studio for ComfyUI is a pose editor inside ComfyUI for an artist who wants to fix the skeleton, hands or JSON rather than accept the pose-estimator result as is. Capabilities: COCO-18 body, point-by-point hand editing, gallery and merging of JSON poses, DWPose input, and IMAGE/JSON/KPS outputs. Limitation: face points are kept and rendered but cannot be edited individually. Verdict: this is a practical alternative to a separate OpenPose editor when pose control is already needed in a ComfyUI graph.

## Development line

- **2026-07-28 — ComfyUI-OpenPose-Studio repository referenced.** The hand editor got a larger working area, and background references and guides were fixed for the enlarged mode.

## What changed

2026-07-28 — the closest current state was OpenPose Studio 2.0.2: the hand editor got a larger working area, and background references and guides were fixed for the enlarged mode. 2026-07-29 — version 2.1.0 added a preview of the selected pose in Gallery, 14 hand gestures, and tools to restore and delete hand points. 2026-07-30 — version 2.1.1 added Hindi localization. 2026-08-08 — version 2.2.0 added inserting a missing hand by dragging, choice of palm orientation, and an update notification. 2026-08-14 — version 2.3.0 added an adaptive touch interface and a compact mobile Gallery.

## How to use this

As of 2026-07-28, practitioners should treat ComfyUI-OpenPose-Studio as a project to evaluate from its linked GitHub repository; the available record does not yet support a more specific installation or workflow recommendation.

1. In the ComfyUI Extension Manager, open Nodes Manager, find `openpose-studio`, install the extension and restart ComfyUI.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>
2. Add the `image > OpenPose Studio` node, open the editor via the preview, choose a pose from a preset or the Gallery, and drag the keypoints.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>
3. Click Apply; connect `image` to the next image nodes, and connect `kps` to a ControlNet / OpenPose-compatible node.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>
4. To fix the detector's result, connect the DWPose Estimator output to the optional `pose_keypoint` input, then refine the points in the editor.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>

## Best practices

- Check JSON before importing: numeric coordinates and a structure with `pose_keypoints_2d` are required; the body is expected to have 18 keypoints.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>
- For poses of mismatched sizes, first scale them to the target resolution: Pose Merger does not align the collection's resolution automatically.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>
- If the editor or preview does not appear, fully restart ComfyUI, do a hard page refresh, and check the browser console and startup log.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>
- Use background images as a temporary reference: they are kept within the ComfyUI session but are not written to the workflow.
  — <https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md>

## Superseded by this

- 2026-07-29: the earlier Gallery without a preview of the selected pose and without the 14 built-in hand gestures was replaced by the 2.1.0 behavior.
- 2026-08-08: the earlier manual way of adding missing hands was replaced by the supported drag-to-canvas insertion in 2.2.0.
- 2026-08-14: the earlier desktop-first layout was replaced by the adaptive touch views of 2.3.0.

## Still unknown

- For the 2026-07-28 event, no separate primary release or commit with this exact date was found. The confirmed nearest release, 2.0.2, is dated by the author's changelog 2026-07-27; therefore its details are given as a clarification of the event, not as a new step on 2026-07-28.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/andreszs/ComfyUI-OpenPose-Studio | andreszs/ComfyUI-OpenPose-Studio — repository | 2026-09-05 |
| https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/CHANGELOG.md | OpenPose Studio changelog | 2026-09-05 |
| https://raw.githubusercontent.com/andreszs/ComfyUI-OpenPose-Studio/main/docs/README.md | OpenPose Studio documentation | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:comfyui-openpose-studio`, thread `project-development`, 1 dated events 2026-07-28 → 2026-07-28.
- **Practical note:** As of 2026-07-28, practitioners should treat ComfyUI-OpenPose-Studio as a project to evaluate from its linked GitHub repository; the available record does not yet support a more specific installation or workflow recommendation.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
