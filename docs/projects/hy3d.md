---
title: "Hy3D: hy3d-model-release-line — Hy3D Model Release Line"
category: "projects"
date: 2026-11-30
tags: ["hy3d", "hy3d-model-release-line", "project"]
aliases: ["Hy3D: hy3d-model-release-line"]
---

# Hy3D: hy3d-model-release-line — Hy3D Model Release Line

Hy3D 3.6 is a Tencent Cloud API model for turning images into 3D assets for queued asset-generation pipelines.

**Development line:** project:hy3d · thread hy3d-model-release-line  
**Last event:** 2026-11-30 · 3 dated since 2026-11-27 · **Researched:** 2026-12-01 · confidence: high

## What it is

Hy3D 3.6 is a Tencent Cloud TokenHub model that turns one image or multiple reference views into a 3D asset. It supports textured or geometry-only output, PBR textures, configurable face counts, and OBJ/GLB downloads. Face-count targets run from 1,000 to 2,000,000, while texture resolution runs from 2K to 8K. The workflow uses an API with a default concurrency quota of three tasks, so it fits queued asset-generation pipelines better than an unrestricted local model.

## Development line

- **2026-11-27 — Hy3D model release line update.** A Tencent Cloud developer-community article said Hy3D 3.6 raised the documented maximum from 1.5 million to 2 million faces and from 4K to 8K texture resolution, with metered access through TokenHub.
- **2026-11-30 — Tencent releases Hy3D 3.6 3D generation model via API.** Tencent announced Hy3D 3.6 as a 3D asset generation model for image-to-3D and multi-view-to-3D. It supports up to 2 million polygons, 8K textures, PBR materials, and multiple export formats. Tencent presented it as an upgrade over version 3.1 in face count and texture resolution.
- **2026-11-30 — Tencent releases Hy3D 3.6 3D generation model.** Tencent released Hy3D 3.6, which accepts up to 8 reference images. It outputs meshes from 1,000 to 2 million polygons, creates 2K/4K/8K PBR textures, and exports to common formats.
- **2026-11-30 — other reporting on this date.**
  - The API documentation names the released model `hy-3d-3.6`. Its face-count target defaults to 2,000,000, but that value is only a recommendation unless `face\_strict\_mode` is enabled. (2026-11-30) — <https://www.tencentcloud.com/document/product/1300/86390>
  - Tencent says the model is available through Tencent Cloud TokenHub and integrated into Tencent Design Miora, LAP, and WorkRally. (2026-11-30) — <https://www.prnewswire.com/news-releases/tencent-launches-hy3d-3-6-to-advance-professional-3d-asset-generation-302952420.html>

## What changed

Hy3D 3.6 raises Hy3D 3.1’s stated ceiling from 1.5 million faces and 4K textures to 2 million faces and 8K textures. Its API exposes the model as `hy-3d-3.6` and controls textured versus geometry-only output, PBR, texture resolution, and face-count handling.

## How to use this

1. Create a TokenHub API key. Submit an image-to-3D job with model `hy-3d-3.6` and either a base64 image or image URL.
  — <https://www.tencentcloud.com/document/product/1300/86390>
2. For multi-view generation, provide the front image through `image\_url`, then add at least one other supported viewpoint.
  — <https://www.tencentcloud.com/document/product/1300/86390>
3. Poll the returned task ID until its status is `completed`. Then download the result URL or preview URL from the returned data.
  — <https://www.tencentcloud.com/document/product/1300/86390>

## Best practices

- Use `face\_strict\_mode` when a pipeline requires the requested face count. Otherwise, treat `face\_count` as a target that may change because of geometric error.
  — <https://www.tencentcloud.com/document/product/1300/86390>
- Choose `Normal` for textured output and `Geometry` for an untextured mesh. Texture, PBR, seam, and lighting parameters are ignored in Geometry mode.
  — <https://www.tencentcloud.com/document/product/1300/86390>
- Keep `bake\_lighting` off when a downstream renderer needs albedo instead of the reference image’s baked-in lighting and shadows.
  — <https://www.tencentcloud.com/document/product/1300/86390>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The supplied public web workspace was not readable in this session. The stated five-free-generations-per-day allowance was therefore not independently verified and is not used in the findings.
- No dated, firsthand practitioner report on Hy3D 3.6 was verified for a community view.

## Sources

| source | title | read |
|---|---|---|
| https://www.tencentcloud.com/document/product/1300/86390 | Hy3D 3.6 API Guide | 2026-12-01 |
| https://cloud.tencent.com/document/product/1823/141364 | Hy3D 3.6 调用指南 | 2026-12-01 |
| https://www.prnewswire.com/news-releases/tencent-launches-hy3d-3-6-to-advance-professional-3d-asset-generation-302952420.html | Tencent Launches Hy3D 3.6 to Advance Professional 3D Asset Generation | 2026-12-01 |
| https://developer.cloud.tencent.com/article/2795594 | 腾讯混元3D 升级 3.6：面数 200 万、8K 贴图，新功能一文看懂 | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:hy3d, thread hy3d-model-release-line, 3 dated events 2026-11-27 → 2026-11-30.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

