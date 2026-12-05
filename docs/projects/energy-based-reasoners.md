---
title: "Energy-Based Reasoners (EBR): energy-based-reasoners-development — Energy Based Reasoners Development"
category: "projects"
date: 2026-12-04
tags: ["energy-based-reasoners", "energy-based-reasoners-development", "project"]
aliases: ["Energy-Based Reasoners (EBR): energy-based-reasoners-development"]
---

# Energy-Based Reasoners \(EBR\): energy-based-reasoners-development — Energy Based Reasoners Development

**Development line:** project:energy-based-reasoners · thread energy-based-reasoners-development  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: medium

## What it is

Energy-Based Reasoners \(EBR\) are recurrent transformers that update latent reasoning states by descending a learned scalar energy. They are for practitioners reproducing research on symbolic puzzle benchmarks.

What they do:

- Iterative refinement: updates the latent state step by step.
- Candidate ranking: scores candidates with the learned energy.
- Adaptive stopping: ends the descent when the energy signals convergence.
- Multi-solution exploration: State-based Explorative Modeling \(SXM\) handles tasks with several valid answers.

The released code targets Sudoku-Extreme, Maze-Hard, N-Queens, and Graph Coloring. ARC training configurations and checkpoints are still unreleased.

Use EBR as benchmark research code. It is not a general-purpose reasoning-model replacement.

## Development line

- **2026-12-04 — Energy-Based Reasoners \(EBR\) introduced as energy-descent recurrent transformers.** The authors presented Energy-Based Reasoners, recurrent transformers that refine continuous states by noisy gradient descent on a learned scalar energy. They also presented State-based Explorative Modeling \(SXM\). Reported results include 99.9% accuracy on Sudoku-Extreme with early stopping and 345x fewer inference FLOPs than a multi-sample attractor baseline. SXM gave no gain on Maze-Hard without augmentation. The stated limitations are that the speedup evaluation leaves out faster streaming baselines, and that the method relies on an auxiliary convergence penalty on small symbolic grids.
  - The paper describes EBR as a learned-energy recurrent reasoner tested on four algorithmic benchmarks: Sudoku-Extreme, Maze-Hard, N-Queens, and Graph Coloring. It reports 99.9% Sudoku-Extreme accuracy with five samples. The 345x inference-compute figure is against its specified next-best baseline and setup. (2026-11-06) — <https://arxiv.org/abs/2611.08977>
  - The public code covers training and evaluation for the four reported benchmark families. It requires Python 3.10\+, CUDA 12.x, and PyTorch 2.6\+. ARC dataset tooling is available, but ARC training configurations and checkpoints are listed as forthcoming. (undated) — <https://github.com/wwillchen/ebr>

## What changed

EBR brought energy-guided recurrent refinement. One learned energy function scores states, sets the update direction, decides when to stop, and picks the candidate. SXM extends training to parallel latent trajectories, for tasks with multiple valid solutions.

## How to use this

1. Install the documented Python, CUDA, and PyTorch environment, then the repository requirements. Download checkpoints and datasets, or build the benchmark datasets locally.
  — <https://github.com/wwillchen/ebr>
2. Run the supplied training recipe or evaluation workflow for Sudoku-Extreme, Maze-Hard, N-Queens, or Graph Coloring. Keep the task configuration and compute setting matched to the comparison you intend.
  — <https://github.com/wwillchen/ebr>

## Best practices

- Compare results at matched sample counts, iteration budgets, and stopping rules. The reported compute advantage is a full inference-budget comparison, not a claim that a single energy-descent step is cheaper in every case.
  — <https://arxiv.org/abs/2611.08977>
- Treat adaptive stopping as part of the evaluation, because the learned energy and its convergence signal together set the reported accuracy-compute trade-off.
  — <https://arxiv.org/abs/2611.08977>
- Reproduce with the released benchmark configurations. Do not assume ARC-AGI training is reproducible from this repository until the promised configurations and checkpoints are published.
  — <https://github.com/wwillchen/ebr>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent reproduction or peer-reviewed evaluation was found in the reviewed sources.
- The public repository says it is under construction, and ARC-AGI training configurations and checkpoints are not yet available.
- The results cover structured algorithmic benchmarks, not general language-model reasoning or production workloads.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2611.08977 | Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model | 2026-12-05 |
| https://github.com/wwillchen/ebr | wwillchen/ebr | 2026-12-05 |
| https://energy-based-reasoners.github.io/ | Energy-Based Reasoners: Your Recurrent Reasoner Should Be an Energy-Based Model | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:energy-based-reasoners, thread energy-based-reasoners-development, 1 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** the usage and practice sections above carry the sourced steps and their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
