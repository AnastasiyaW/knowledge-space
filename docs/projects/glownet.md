---
title: "Glownet: glownet-netflix-hdr-pipeline — Glownet Netflix Hdr Pipeline"
category: "projects"
date: 2026-12-04
tags: ["glownet", "glownet-netflix-hdr-pipeline", "project"]
aliases: ["Glownet: glownet-netflix-hdr-pipeline"]
---

# Glownet: glownet-netflix-hdr-pipeline — Glownet Netflix Hdr Pipeline

GlowNet is Netflix’s internal post-production system for restoring compressed SDR video to 16-bit HDR in ACES2065-1.

**Development line:** project:glownet · thread glownet-netflix-hdr-pipeline  
**Last event:** 2026-12-04 · 2 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: high

## What it is

GlowNet is Netflix’s internal post-production system for teams restoring compressed SDR sources. It works through three engines: Structure, Scene and Color. They do the following:

- remove compression artifacts
- raise bit depth
- expand dynamic range and gamut
- upscale to 4K

The output is scene-referred 16-bit ACES2065-1 material for ACES finishing workflows. It is a guided internal production workflow, not a downloadable HDR converter. Weights, model size, throughput, VRAM requirements, supported-input details and external access are not disclosed.

## Development line

- **2026-12-04 — Netflix publishes a GlowNet article on converting 8-bit SDR video to 16-bit HDR.** The article describes GlowNet, an internal model developed with involvement from Paul Debevec. It converts compressed 8-bit SDR video into 16-bit scene-referred 4K HDR in ACES2065-1. It uses three engines (Structure, Scene, Color) and is piloted in Netflix Media Production Suite. A colorist blind test in DaVinci Resolve at EnergaCAMERIMAGE 2025 validated it. Weights, parameter count and VRAM requirements were not disclosed.
- **2026-12-04 — Netflix unveils the GlowNet model for converting 8-bit SDR video to 16-bit HDR.** The same announcement, reported again. GlowNet is an internal model developed with involvement from Paul Debevec. It converts compressed 8-bit SDR video into uncompressed 16-bit scene-referred 4K HDR in ACES2065-1. It has three engines (Structure, Scene, Color) and is piloted within Netflix Media Production Suite as an early post-production tool. It reportedly showed a low rejection rate in a DaVinci Resolve colorist blind test at EnergaCAMERIMAGE 2025. Weights, parameter count and VRAM requirements were not disclosed.
- **2026-12-04 — further detail from the same day.**
  - Netflix’s own technical description gives the output as uncompressed, scene-referred 16-bit 4K ACES2065-1. It names the three cooperating modules: Structure, Scene and Color. It describes a small-production pilot and internal Media Production Suite availability, not a public model release. (2026-12-01) — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)
  - The current version supports exposure adjustments from minus three to plus three stops. The blind study used professional colorists in DaVinci Resolve at EnergaCAMERIMAGE 2025. Netflix does not publish participant counts, quantitative results, weights, runtime or hardware requirements. (2026-12-01) — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)

## What changed

Late 2024: Netflix says it had a first working GlowNet version. Since then, rounds of artist feedback improved shadow handling and exposure latitude. The system is piloted on a small set of productions. It is being opened more widely inside Netflix through the Video Enhancement and Upscaler Tool in Media Production Suite.

## How to use this

1. Use GlowNet only inside Netflix’s internal Media Production Suite, on eligible production material. — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)
2. Apply it before compositing and final color, so downstream artists get the restored scene-referred source and not a late-stage alteration. — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)
3. Compare input and output on production-relevant material. Have a human color or VFX practitioner review any potential final shot. — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)

## Best practices

- Restore before expensive creative work. Netflix says earlier use lowers the risk of amplifying baked-in artifacts. — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)
- Test a documented fidelity problem on material that matters to the production. Check whether the output cuts artist effort or rework. — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)
- Keep human review for any shot that could become final pixels, because restoration depends on context. — [GlowNet article](https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da)

## What practitioners say

- Some practitioners separate GlowNet from playback upscalers such as NVIDIA VSR. They see it as an offline production-source workflow. They also warn that reconstructed historical footage can invent details the original source cannot verify. (2026-12-01) — [discussion](https://news.ycombinator.com/item?id=50704184)
- Some practitioners are skeptical of generative restoration on archival material. Their worries are altered artistic intent and visibly invented image detail. (2026-12-01) — [discussion](https://news.ycombinator.com/item?id=50704184)

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Netflix has not publicly released weights, source code, a model name beyond GlowNet, parameter count, throughput, VRAM requirements, input constraints or an external API.
- The public primary source gives no participant count and no full quantitative blind-study results.
- Both dated entries describe the same announcement on the same day. Public evidence does not show separate technical milestones.

## Sources

| source | title | read |
|---|---|---|
| https://netflixtechblog.com/how-netflix-turns-low-fidelity-media-into-production-grade-hdr-with-glownet-a13b8b1ae8da | How Netflix Turns Low-Fidelity Media into Production-Grade HDR with GlowNet | 2026-12-05 |
| https://news.ycombinator.com/item?id=50704184 | Netflix turns low-fidelity media into production-grade HDR with GlowNet | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:glownet, thread glownet-netflix-hdr-pipeline, 2 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** the usage and practice sections above carry the sources and their limits.
- **Confidence:** high. The dated supersedes above are the authority for what is obsolete.
