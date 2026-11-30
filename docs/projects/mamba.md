---
title: "Mamba GPU-kernel optimization"
category: "projects"
date: 2026-11-28
tags: ["mamba", "mamba-gpu-kernel-optimization", "project"]
aliases: ["Mamba: mamba-gpu-kernel-optimization"]
---

# Mamba GPU-kernel optimization

Mamba GPU-kernel optimization is a research-and-implementation path for practitioners using Mamba-2 and Mamba-3 sequence-model layers.

**Development line:** project:mamba · thread mamba-gpu-kernel-optimization  
**Last event:** 2026-11-28 · 2 dated since 2026-09-24 · **Researched:** 2026-11-30 · confidence: medium

## What it is

Mamba GPU-kernel optimization is a research-and-implementation path for Mamba-2 and Mamba-3 sequence-model layers. It covers:

- Fused structured-state updates.
- Mamba-2 and Mamba-3 module use.
- CUDA selective-scan builds.

The paper reports 4.1× better H100 Mamba-2 prefill performance under its own comparison. The upstream README does not document a named CuTe-DSL integration. Practitioners can use the upstream Mamba modules today, but should not assume the paper kernels are a supported drop-in release.

## Development line

- **2026-09-24 — Mamba GPU-kernel optimization update.** The authors’ lab listed “GPU Hierarchy Meets Structured Matrices: Fast Algorithms for State-Space Models” among four papers accepted to NeurIPS 2026.
- **2026-11-28 — Research reports CuTe-DSL state-space kernels for Mamba-2 and Mamba-3.** The published work describes chunk-wise kernels shared by Mamba-2 and Mamba-3, split-sequence scheduling and hierarchy-aware segsum. It reports up to 4.1× faster H100 Mamba-2 prefill than the official Triton kernel. The upstream repository documents Mamba-2 and Mamba-3 modules separately, but does not identify the paper kernels as a supported release path.
  - A Princeton NeurIPS 2026 post gives the paper’s exact title and names Berlin Chen, Caitlin Wang, Aakash Sunil Lahoti, Kevin Li, Jay Shah, Jack Carlisle, Timmy Liu, Mengyu Guo, Zico Kolter, Albert Gu, and Tri Dao as authors. (2026-11-12) — <https://blog.ai.princeton.edu/2026/11/12/princeton-university-at-neurips-2026/>
  - The NeurIPS 2026 paper page says its CuTe-DSL implementation targets chunk-wise kernels shared by Mamba-2 and Mamba-3 and reports 4.1× faster H100 Mamba-2 prefill than the official Triton kernel. (2026-11-25) — <https://lacuna.tiptreesystems.com/work/gpu-hierarchy-meets-structured-matrices-fast-algorithms>

## What changed

2026-09-24 — the work was listed among papers accepted to NeurIPS 2026. The published work describes split-sequence scheduling and hierarchy-aware segsum for chunk-wise state-space kernels. Upstream documentation separately exposes Mamba-2 and Mamba-3 modules and source installation.

## How to use this

1. Install the upstream package from source when using Mamba-3. Use the CUDA build opt-in only when the NVIDIA GPU and CUDA prerequisites are met.
  — <https://github.com/state-spaces/mamba>
2. Instantiate the documented Mamba2 or Mamba3 module on CUDA. Benchmark the intended model, dtype, sequence length and GPU before replacing an existing path.
  — <https://github.com/state-spaces/mamba>

## Best practices

- Treat the reported 4.1× result as Mamba-2 prefill performance on H100 against the official Triton baseline, not as a general end-to-end deployment guarantee.
  — <https://www.paperdigest.org/paper/?paper_id=nips-149931-2026-10-10>
- For recurrent-dynamics instability in the upstream models, try a framework that retains main parameters in fp32 before changing other settings.
  — <https://github.com/state-spaces/mamba>

## Superseded by this

- Using fast diff segsum as the only decay-mask method is no longer necessary for the paper’s kernel design. Hierarchy-aware segsum is presented as retaining direct-segsum stability while matching diff-segsum speed.
  — <https://www.paperdigest.org/paper/?paper_id=nips-149931-2026-10-10>

## Still unknown

- The OpenReview page required a browser-verification challenge in this research environment, so its full paper record was not read directly.
- The upstream repository README documents Mamba-2 and Mamba-3, but does not name CuTe-DSL or identify the paper kernels as a supported release path.
- No dated practitioner discussion of this exact kernel work was verified.

## Sources

| source | title | read |
|---|---|---|
| https://blog.ai.princeton.edu/2026/11/12/princeton-university-at-neurips-2026/ | Princeton University at NeurIPS 2026 | 2026-11-30 |
| https://dao-lab.ai/ | Dao AI Lab | 2026-11-30 |
| https://www.paperdigest.org/paper/?paper_id=nips-149931-2026-10-10 | GPU Hierarchy Meets Structured Matrices: Fast Algorithms for State-Space Models | 2026-11-30 |
| https://github.com/state-spaces/mamba | state-spaces/mamba | 2026-11-30 |
| https://lacuna.tiptreesystems.com/work/gpu-hierarchy-meets-structured-matrices-fast-algorithms | GPU Hierarchy Meets Structured Matrices: Fast Algorithms for State-Space Models | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:mamba, thread mamba-gpu-kernel-optimization, 2 dated events 2026-09-24 → 2026-11-28.
- **Practical note:** Use the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
