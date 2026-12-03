---
title: "Cram: cram-classical-energies-reasoning — Cram Classical Energies Reasoning"
category: "projects"
date: 2026-12-02
tags: ["cram", "cram-classical-energies-reasoning", "project"]
aliases: ["Cram: cram-classical-energies-reasoning"]
---

# Cram: cram-classical-energies-reasoning — Cram Classical Energies Reasoning

Cram: cram-classical-energies-reasoning is a research baseline for discrete constraint-puzzle solvers.

**Development line:** project:cram · thread cram-classical-energies-reasoning  
**Last event:** 2026-12-02 · 1 dated since 2026-12-02 · **Researched:** 2026-12-03 · confidence: medium

## What it is

CRAM is a Compact Reasoning Associative Memory for researchers reproducing or studying discrete constraint-puzzle solvers. It learns pairwise costs from solved examples, searches by lowering an explicit energy, and evaluates Sudoku-Extreme, Maze-Unique, N-Queens, and graph coloring.

The paper reports 99.996% on Sudoku-Extreme after a 42 ms warmed-up fit on one H200. It also says the base energy cannot represent tasks that need unobserved intermediate quantities. Use it as a reproducible research baseline for structured constraint problems, not as evidence of general reasoning.

## Development line

- **2026-12-02 — CRAM: classical pairwise-energy model solves Sudoku-Extreme faster than looped networks.** Researchers Hoover, Blayney and Whittington introduced CRAM, a trainable table of pairwise penalties for puzzle cells in the style of Hopfield networks. It uses pseudo-likelihood on finished answers and solves through discrete per-cell search. The authors report a 99.996% solve rate on Sudoku-Extreme and training more than 1000 times faster than the main recurrent baselines on warmed-up GPU runs. They note that it fails when hidden intermediate quantities are needed unless latent dynamics are hand-built.
  - The paper calls the system Compact Reasoning Associative Memory \(CRAM\): a pairwise graphical-model energy with trainable candidate-value cost matrices. It reports 99.996% Sudoku-Extreme accuracy and 100% Maze-Unique accuracy. The 42 ms Sudoku fit is a warmed-up one-H200 measurement that excludes one-time startup costs. (2026-11-12) — <https://arxiv.org/abs/2611.17309>
  - The public implementation supplies checkpoints, a reproducibility guide, and commands to prepare Sudoku and Maze-Unique data, evaluate the released models, or train example models from scratch. (2026-12-03) — <https://github.com/Prefrontal-AI/CRAM>

## What changed

CRAM adds a learned Hopfield-and-Tank-style pairwise energy as an alternative to looped neural reasoners for discrete constraint puzzles. The released implementation includes trained checkpoints and reproduction commands.

## How to use this

1. Install the pinned Python environment with uv sync on a machine with an NVIDIA GPU.
  — <https://github.com/Prefrontal-AI/CRAM>
2. Prepare the Sudoku or Maze-Unique data with scripts/prepare\_data.py.
  — <https://github.com/Prefrontal-AI/CRAM>
3. Evaluate the released checkpoints with checkpoints/evaluate.py, or run an experiment script to train the supplied example configuration.
  — <https://github.com/Prefrontal-AI/CRAM>

## Best practices

- Report the paper's timing as a warmed-up, hardware-specific fit measurement. Do not treat it as a general training-time guarantee.
  — <https://arxiv.org/abs/2611.17309>
- Use the base model when the task can be expressed through visible pairwise constraints. Add explicitly designed latent state only when the task requires hidden intermediate quantities.
  — <https://arxiv.org/abs/2611.17309>
- Use the repository's checkpoint evaluation and reproduction commands before changing training settings.
  — <https://github.com/Prefrontal-AI/CRAM>

## What practitioners say

- A Chinese AI-community commentary describes CRAM as efficient structured constraint search and cautions that its benchmark results do not demonstrate general reasoning. (2026-11-15)
  — <https://www.sina.cn/news/detail/5365418526246288.html>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public repository documents reproduction but does not establish independent replication of the reported benchmark figures.
- No dated GitHub issue, discussion, forum, or Reddit report describing hands-on use of this implementation was found.
- The method's applicability beyond the paper's discrete constraint-puzzle settings remains unverified.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2611.17309 | Classical Energies Learn to Reason 1,000x Faster than Looped Models | 2026-12-03 |
| https://github.com/Prefrontal-AI/CRAM | Prefrontal-AI/CRAM | 2026-12-03 |
| https://www.sina.cn/news/detail/5365418526246288.html | 推理题出得太简单？新模型用 1980 年代能量模型，算力省 282 倍 | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:cram, thread cram-classical-energies-reasoning, 1 dated events 2026-12-02 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.