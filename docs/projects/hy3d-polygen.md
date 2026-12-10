---
title: "Hy3D PolyGen"
category: "projects"
date: 2026-12-09
tags: ["hy3d-polygen", "hy3d-polygen-releases", "project"]
aliases: ["Hy3D PolyGen"]
---

# Hy3D PolyGen

Hy3D PolyGen 3.0 is a Tencent Hunyuan tool that turns an image or a high-poly model into an editable low-poly mesh for game artists.

**Development line:** project:hy3d-polygen · thread hy3d-polygen-releases  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: high

## What it is

Hy3D PolyGen 3.0 is a Tencent Hunyuan tool for technical artists. They use it for image-to-low-poly generation or for retopology of high-poly models.

- Editable meshes
- Separation into logical parts
- Preset target polygon counts for LOD work

The flagship model supports up to 60,000 faces. Flash is positioned for rapid drafts.

Use it to make candidate game-ready topology. Then check deformation, materials and engine import in the target pipeline.

## Development line

- **2026-12-09 — Tencent Hunyuan releases Hy3D PolyGen 3.0 low-poly mesh generator.** Tencent Hunyuan announced Hy3D PolyGen 3.0, a generator for game- and DCC-ready low-poly meshes. It segments parts automatically and reaches up to 4K spatial precision at a budget of up to 60,000 polygons. Output is native quads or triangles. The Flash version generates from about 15 seconds. It is available through Tencent Hy 3D Studio and a cloud API.
- **2026-12-09 — Tencent Hunyuan releases Hy3D PolyGen 3.0 low-poly mesh generator.** Tencent Hunyuan announced Hy3D PolyGen 3.0, an AI tool that generates low-poly meshes by splitting objects into logical parts. It offers up to 4K spatial accuracy with a polygon budget of up to 60,000. It outputs quads or triangles and splits parts automatically. The Flash version generates from about 15 seconds. Access is via Tencent Hy 3D Studio and a cloud API.
- **2026-12-09 — other reporting on this date.**
  - The release has two named variants. Hy3D PolyGen 3.0 flagship is positioned for final assets in about 30 seconds. Hy3D PolyGen 3.0 Flash is positioned for draft topology from about 15 seconds. Both accept an image or a high-poly model as input. (2026-12-09) — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>
  - The stated 4K spatial precision means 4,096 divisions per coordinate axis, against 1,024 in the preceding model. The vendor's five-case comparison reports a mean quad share of 88.6% against 58.7% before. (2026-12-09) — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>

## What changed

Hy3D PolyGen 3.0 adds these:

- flagship and Flash variants
- image-to-low-poly and high-poly retopology workflows
- automatic part separation
- configurable topology budgets
- a 60,000-face ceiling

The vendor reports 4K spatial precision for the flagship model.

## How to use this

1. Pick image-to-low-poly for a concept image, or high-poly topology for a sculpted or scanned mesh. Set the target polygon count before generating.
  — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>
2. Generate several fast candidates with PolyGen 3.0 Flash, then choose a direction.
  — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>
3. Run the chosen input through the flagship model when the asset needs the higher-detail final pass. Then inspect the separated meshes and the topology in the destination DCC or engine.
  — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>

## Best practices

- Set face counts on purpose for near, middle and distant LODs. Then compare which silhouette and structural details each budget keeps.
  — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>
- Use Flash to explore options and the flagship for the chosen final asset. Check joint-edge flow before rigging, because generated topology is no guarantee for rigging.
  — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>

## Superseded by this

- The earlier 20,000-face ceiling is replaced by the 60,000-face ceiling in PolyGen 3.0.
  — <https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1>

## Still unknown

- The Tencent Hy 3D Studio and TokenHub pages could not be opened by the research tool. Current API parameters, export formats, regional availability and pricing are not independently verified.
- No credible independent practitioner report with hands-on results turned up in the sources reviewed.

## Sources

| source | title | read |
|---|---|---|
| https://freewechat.com/a/MzkwODU2OTQyNQ==/2247499217/1 | Hy3D PolyGen 3.0 上线，一键直出美术级低模 | 2026-12-10 |
| https://www.youtube.com/watch?v=Z3fNaHPbAlo | Build Game-ready 3D Assets with Tencent Hy3D PolyGen 3.0 | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:hy3d-polygen, thread hy3d-polygen-releases, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
