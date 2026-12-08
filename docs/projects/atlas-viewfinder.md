---
title: "Atlas Viewfinder"
category: "projects"
date: 2026-12-07
tags: ["atlas-viewfinder", "atlas-viewfinder-3d-scene-demo", "meta_atlas", "project"]
aliases: ["ATLAS", "Atlas Viewfinder"]
---

# Atlas Viewfinder

**Development line:** project:atlas-viewfinder · thread atlas-viewfinder-3d-scene-demo  
**Last event:** 2026-12-07 · 4 dated since 2026-09-01 · **Researched:** 2026-12-08 · confidence: medium

## What it is

Atlas Viewfinder is a workflow on the Atlas world model that turns photos or generated images into explorable 3D scenes.

It gives novel viewpoints, camera paths, video renders and splat-based 3D assets. Regions outside the input imagery are generated estimates, not a measured record of a real location. Use it for previs, concept work and iteration. Check scene-critical geometry before treating it as a faithful reconstruction.

## Development line

- **2026-09-01 — Atlas Viewfinder update.** Atlas was introduced as a multimodal autoregressive diffusion transformer for text, image, video, and 3D inputs. Its announced spatial-reconstruction capability included novel views and point-cloud or Gaussian-splat outputs.
- **2026-11-05 — Atlas Viewfinder update.** Viewfinder got a streaming Frameboy overlay. Users can explore a scene they built in Viewfinder with real-time generated frames.
- **2026-12-07 — Atlas Viewfinder demo builds explorable 3D scenes from a single image.** Atlas published a Viewfinder demo that completes a 3D scene from a single photo so it can be walked through. It estimates depth, generates novel views, and can export Gaussian splats with a collision mesh. The Atlas API lists splat assembly from posed images at $0.50 per draft and $5 per refined version.
- **2026-12-07 — Atlas Viewfinder demo builds walkable 3D scenes from a single image.** A new Atlas Viewfinder demo reconstructs a single photo into a navigable 3D scene by estimating depth and generating novel views. Outputs include rendered flythroughs and exported 3D Gaussian splats with collision meshes. The Atlas API lists splat assembly from posed images at $0.50 per draft and $5 per refined version.
- **2026-12-07 — other reporting on this date.**
  - A same-day report identifies Viewfinder as a workflow built on the Atlas model. It adds that the splat route costs $0.50 for a Draft run and $5 for a Refined run. (2026-12-07) — <https://www.mlllm.io/news/4015-atlas-reconstructs-a-full-3d-scene-from-a-single-image/>

## What changed

September 1, 2026: Atlas introduced image-conditioned spatial reconstruction and explicit 3D output. November 5, 2026: Viewfinder gained a real-time Frameboy overlay for streaming exploration of scenes built in the app. The current Viewfinder workflow is a browser path from image references to explored viewpoints and camera-path renders.

## How to use this

1. Open Atlas and start Viewfinder with photos or a generated image. Reconstruct the scene, then create camera paths or video renders.
  — <https://worldlabs.ai/atlas>
2. For a splat output through the API, submit posed RGBD frames to posedImages2Splats. Keep the asynchronous operation ID until the job completes.
  — <https://docs.atlas.worldlabs.ai/posed-images-to-splats>
3. When you need a mesh downstream, use the resulting SPZ asset as the input to the splat-to-mesh workflow.
  — <https://docs.atlas.worldlabs.ai/posed-images-to-splats>

## Best practices

- Start splat reconstruction with a Draft run to check geometry and coverage. Rerun the original posed frames with refinement only if the draft justifies the cost.
  — <https://docs.atlas.worldlabs.ai/posed-images-to-splats>
- For a room, begin with 8 to 16 well-distributed overlapping views. Check that the generated views agree before reconstruction.
  — <https://docs.atlas.worldlabs.ai/posed-images-to-splats>
- Before using a splat in a project, inspect the intended viewing area for ghosting, duplicate objects, missing floor coverage, wall bulges, sky artifacts, foliage, and thin structures.
  — <https://docs.atlas.worldlabs.ai/splat-best-practices>

## Superseded by this

- The November 5 guidance that Viewfinder was available only in closed beta is obsolete. Atlas is now publicly available in its current web workflow.
  — <https://worldlabs.ai/atlas>

## Still unknown

- The public Viewfinder creation page and the cited social post could not be retrieved. Their full current interface and source text were not independently verified.
- The pricing documentation covers the API's posed-images-to-splats task. It does not give the price of every Viewfinder operation.
- No dated, verifiable practitioner discussion suitable for a community view was retained.

## Sources

| source | title | read |
|---|---|---|
| https://worldlabs.ai/atlas | Atlas \| World Labs | 2026-12-08 |
| https://worldlabs.ai/blog/atlas | Atlas: A World Model for Spatial Intelligence \| World Labs | 2026-12-08 |
| https://worldlabs.ai/blog/atlas-realtime | Frameboy: Atlas in Real-time \| World Labs | 2026-12-08 |
| https://docs.atlas.worldlabs.ai/posed-images-to-splats | Posed images to splats · Atlas | 2026-12-08 |
| https://docs.atlas.worldlabs.ai/splat-best-practices | Splat best practices · Atlas | 2026-12-08 |
| https://www.mlllm.io/news/4015-atlas-reconstructs-a-full-3d-scene-from-a-single-image/ | Atlas Reconstructs a Full 3D Scene from a Single Image | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:atlas-viewfinder, thread atlas-viewfinder-3d-scene-demo, 4 dated events 2026-09-01 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
