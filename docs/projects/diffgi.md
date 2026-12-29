---
title: DiffGI
category: projects

tags: [diffgi, diffgi-development, project]
aliases: ["DiffGI"]
---

# DiffGI

**Development line:** `project:diffgi` · thread `diffgi-development`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-06 · confidence: medium

## What it is

DiffGI is a research method for image-to-3D of clothing and frame furniture with thin, open surfaces. — it replaces the binary occupancy map with a continuous 2D TSDF; — it recovers the mesh through differentiable Marching Squares and uses DiffGI-VAE with latent diffusion; — the authors report 1.21 s and 3.22 GB VRAM on an RTX 4070 12 GB, or 8.52 s on a MacBook M4 CPU. Verdict: today this is a paper and project page for research or for your own implementation, not a released inference tool.

## Development line

- The dated line is not written up yet; what is known stands in the sections below.

## What changed

2026-07-15: DiffGI was released as arXiv v1 — a method with a continuous 2D TSDF, Differentiable Marching Squares, DiffGI-VAE and transformer-based latent diffusion. 2026-08-06: the project page referred to the already published v1; no separate paper revision, model release or runnable-code release is confirmed for that date.

## How to use this

1. Use DiffGI today as a technical reference for your own implementation if you need thin, non-closed surfaces, not as a ready model to download and run.
  — <https://arxiv.org/abs/2607.13365>
2. Before planning local inference, check the official demo source: the model URLs are left as placeholders and the pipeline is not connected, so installation commands or a reproducible run are absent.
  — <https://github.com/EJShim/diffgi/blob/main/docs/demo/index.html>

## Best practices

- DiffGI: keep 1.21 s and 3.22 GB as the author's benchmark for an RTX 4070 12 GB, not as a promise of performance or a hardware requirement for another workflow.
  — <https://ejshim.github.io/diffgi/>
- DiffGI: do not plan integration as a ready open-source package — the official repository is described as a static project page, and the published demo code does not perform inference.
  — <https://github.com/EJShim/diffgi>
- DiffGI: before any production use, separately check topology, UV charts and the suitability of the mesh for downstream simulation; the paper's results do not replace your own asset validation.
  — <https://arxiv.org/abs/2607.13365>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No official checkpoint, implementation package, model card, license, installation guide or reproducible workflow was available in the reviewed official sources.
- No independently dated primary artifact for 2026-08-06 documents a distinct paper revision, code release or model release.
- The reported quality, latency and memory figures are author-published results; no independent reproduction or production simulation validation was found.
- A focused Chinese-language search found no first-party Chinese release note, documentation or tutorial for DiffGI.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2607.13365 | DiffGI: Differentiable Geometry Images for High-Fidelity Thin-Shell 3D Generation — arXiv 2607.13365 | 2026-09-07 |
| https://ejshim.github.io/diffgi/ | DiffGI: Differentiable Geometry Images for High-Fidelity Thin-Shell 3D Generation | 2026-09-07 |
| https://github.com/EJShim/diffgi | EJShim/diffgi — DiffGI project-page repository | 2026-09-07 |
| https://github.com/EJShim/diffgi/blob/main/docs/demo/index.html | DiffGI WebGPU demo source | 2026-09-07 |

## Agent brief {#agent-brief}

- **Subject:** `project:diffgi`, thread `diffgi-development`, 0 dated events - → -.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
