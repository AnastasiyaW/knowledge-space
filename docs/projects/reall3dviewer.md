---
title: "Reall3Dviewer: reall3dviewer-release-line — Reall3Dviewer Release Line"
category: "projects"
date: 2026-11-30
tags: ["project", "reall3dviewer", "reall3dviewer-release-line"]
aliases: ["Reall3Dviewer: reall3dviewer-release-line"]
---

# Reall3Dviewer: reall3dviewer-release-line — Reall3Dviewer Release Line

Reall3dViewer is a Three.js web renderer for teams publishing 3D Gaussian Splatting scenes, with support for common splat formats and browser delivery controls.

**Development line:** project:reall3dviewer · thread reall3dviewer-release-line  
**Last event:** 2026-11-30 · 3 dated since 2026-11-19 · **Researched:** 2026-12-01 · confidence: medium

## What it is

Reall3dViewer supports PLY, SPLAT, SPX, SPZ, SOG and KHR\_gaussian\_splatting GLB assets. It also supports annotations, measurement, preset LOD and adaptive quality controls. The documented defaults cap rendered points at 3 million on PC and 2 million on mobile. It is a viewer and delivery component, not a tool for training or editing splats.

## Development line

- **2026-11-19 — Reall3Dviewer: reall3dviewer-release-line update.** Reall3dViewer v3.2.0 added rendering support for SOG v3. (found in research)
- **2026-11-30 — Reall3dViewer v3.3.0 adds SPX v4 streaming for large Gaussian Splatting scenes.** Reall3dViewer released v3.3.0 as a Three.js browser renderer for 3D Gaussian Splatting. The release adds SPX v4 support for streaming very large scenes, device-based LOD adaptation, more format support, measurement and annotation tools, and an MIT-licensed npm package. The post reports about 60 FPS on a discrete-GPU desktop for a 150-million-point scene.
- **2026-11-30 — Reall3dViewer v3.3.0 released with SPX v4 streaming for large Gaussian Splatting scenes.** Reall3dViewer released version 3.3.0 as a Three.js browser renderer for 3D Gaussian Splatting. The update adds SPX v4 streaming, adaptive LOD with 9 quality levels, support for several input formats, and an npm package under the MIT license. The announcement reports 60 FPS on a discrete-GPU desktop and 30 FPS on a laptop for a 150-million-point scene.
- **2026-11-30 — other reporting on this date.**
  - The primary release record dates v3.3.0 to 2026-11-28 and limits its explicit scope to SPX v4 rendering support, minor fixes and performance improvements. It does not document a new streaming mechanism or performance benchmark. (2026-11-28) — <https://github.com/reall3d-com/Reall3dViewer/releases/tag/v3.3.0>

## What changed

v3.3.0 adds SPX v4 rendering support. Its release notes describe the remaining changes as minor fixes and performance improvements.

## How to use this

1. Install `@reall3d/reall3dviewer` and create a `Reall3dViewer` instance with a root element.
  — <https://github.com/reall3d-com/Reall3dViewer/blob/main/README_ZH.md>
2. Load a model with `viewer.addModel\(\)` or a preset-LOD scene with `viewer.addScene\(\)`, using a publicly reachable asset URL.
  — <https://github.com/reall3d-com/Reall3dViewer/blob/main/README_ZH.md>
3. For an existing PLY workflow, use gsbox to convert the asset to SPX, then load the resulting file in Reall3dViewer.
  — <https://github.com/gotoeasy/gsbox>

## Best practices

- Set rendering limits and the quality level for the target device class. The project documents defaults of 3 million rendered points on PC and 2 million on mobile.
  — <https://github.com/reall3d-com/Reall3dViewer/blob/main/README_ZH.md>
- Use SPX with tiled LOD and streaming for large assets. Verify the browser delivery path with the target scene instead of assuming a PLY-sized budget.
  — <https://github.com/reall3d-com/Reall3dViewer/blob/main/README_ZH.md>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The reviewed 2026-11-30 event date differs from the first-party v3.3.0 release date of 2026-11-28.
- The release notes do not independently substantiate the reviewed frame-rate figures or say that streaming support was newly introduced in v3.3.0.
- No dated public practitioner discussion about Reall3dViewer was found in the qualified research lanes.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/reall3d-com/Reall3dViewer/releases/tag/v3.3.0 | Release v3.3.0 · reall3d-com/Reall3dViewer | 2026-12-01 |
| https://github.com/reall3d-com/Reall3dViewer/releases | Releases · reall3d-com/Reall3dViewer | 2026-12-01 |
| https://github.com/reall3d-com/Reall3dViewer | reall3d-com/Reall3dViewer | 2026-12-01 |
| https://github.com/reall3d-com/Reall3dViewer/blob/main/README_ZH.md | Reall3dViewer README\_ZH.md | 2026-12-01 |
| https://github.com/gotoeasy/gsbox | gotoeasy/gsbox | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:reall3dviewer, thread reall3dviewer-release-line, 3 dated events 2026-11-19 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
