---
title: "Nedo"
category: "projects"
date: 2026-12-07
tags: ["nedo", "nedo-neural-cloth-solver-release", "project"]
aliases: ["Nedo"]
---

# Nedo

NeDO is a 110K-parameter graph-network cloth solver for developers comparing learned solvers with VBD, Newton, or GIPC.

**Development line:** project:nedo · thread nedo-neural-cloth-solver-release  
**Last event:** 2026-12-07 · 4 dated since 2026-12-04 · **Researched:** 2026-12-08 · confidence: high

## What it is

NeDO is a graph-network optimizer with 110K parameters for implicit-Euler cloth simulation. It is for developers comparing learned solvers with VBD, Newton, or GIPC. It ships pretrained inference, example scenes, collision handling, and a WebGPU demo. Official tests report real-time simulation of a two-layer 45K-triangle outfit on one commodity GPU. The public repository is a simplified inference release, not a full training release.

## Development line

- **2026-12-04 — Nedo update.** The authors released the NeDO paper and an overview video. They document the learned iterative solver and its reported comparisons with VBD, Newton-CG, and GIPC.
- **2026-12-06 — Nedo update.** The authors released a simplified NeDO implementation: inference code, example configurations, pretrained checkpoints, and an Apache-2.0 license. Training and configurable history are not included.
- **2026-12-07 — NVIDIA releases open-source NeDO neural cloth solver.** A report dated 2026-12-07 says NeDO is now open source. It is a compact graph neural network (about 110K parameters) that runs faster than real time on a 45K-triangle mesh on a single consumer GPU. GitHub has inference scripts and checkpoint weights (PyTorch and CUDA 12), and there is a WebGPU browser demo. Reported training time is under 2 hours. Training code is promised for later. Reported results show lower residuals than VBD and Newton's method, with zero self-intersections.
- **2026-12-07 — NVIDIA releases open-source NeDO neural cloth solver.** A report says NeDO is open source: a graph neural network of roughly 110K parameters, trained unsupervised on the implicit Euler incremental potential. It comes with PyTorch/CUDA inference scripts, checkpoints dated 2026-12-05, an interactive WebGPU demo, and Apache-2.0 weights. The report cites gains over VBD and Newton methods and real-time speed on a 45K-triangle mesh. Training code is said to follow later.
- **2026-12-07 — other reporting on this date.**
  - The public code is a simplified implementation, not the full project. It provides inference but leaves out training and configurable history. Its own release history dates it to 2026-12-06, so the 2026-12-07 report is not the official release date. (2026-12-06) — <https://github.com/zhojyu/nedo>
  - The supplied checkpoint was trained for 500,000 self-supervised steps on 15 single-layer garments and 56 human-motion sequences. That took 98 minutes on one RTX 4090. The repository requires Linux, an NVIDIA GPU, and CUDA 12. (2026-12-06) — <https://github.com/zhojyu/nedo>

## What changed

The public materials define NeDO as a learned iterative solver. Each iteration proposes a vertex update from incremental-potential gradients and update history. Geometric truncation keeps penetration in check. The available code is a simplified inference implementation with pretrained weights and examples. Training and configurable history stay excluded until a future full implementation.

## How to use this

1. Use Linux with an NVIDIA GPU and CUDA 12. Create and activate the supplied Conda environment.
  — <https://github.com/zhojyu/nedo>
2. Download and unpack the example-data archive next to the repository. Run infer.py with one supplied scene configuration, the 2026-12-05 checkpoint, and an output directory.
  — <https://github.com/zhojyu/nedo>
3. Render the generated rollout with render.py. Install the listed optional rendering dependencies only if you need video output.
  — <https://github.com/zhojyu/nedo>
4. For a trial without installing, open the WebGPU demos in a compatible browser. Adjust iterations, damping, or mesh settings and watch the contact and gradient indicators.
  — <https://zhoujingyu.com/nedo/>

## Best practices

- Start with a supplied configuration and checkpoint. The repository is not a training toolkit, and the authors label it a simplified inference release.
  — <https://github.com/zhojyu/nedo>
- Budget iterations for the motion, not for mesh count alone. The reported breakdance case needed 20 NeDO iterations after a 5-iteration run produced NaN, even though it had fewer triangles than the two-layer stairs test.
  — <https://xabcnews.com/articles/907f0afb-4ec3-4388-9c09-c5fa7f92f16d>
- Read residual improvements and effective-FPS results separately. The project measures solver accuracy under equal wall-clock time, while animation speed depends on the iteration budget you choose.
  — <https://zhoujingyu.com/nedo/nedo.pdf>

## What practitioners say

- One community showcase ran a 10-second garment runway sequence through an Apple-chip port in about 100 seconds. That port was not real-time in that setup. (2026-12-07)
  — <https://www.reddit.com/r/TopologyAI/comments/1yergpu/simulation_is_solved_in_practice_a_dress_sewn_and/>
- Commenters reported experimental shader and Windows ports. These results are unverified, and the official repository still documents Linux with NVIDIA CUDA. (2026-12-07)
  — <https://www.reddit.com/r/TopologyAI/comments/1yfe0q6/new_nvidia_cloth_solver_soft_body_wrinkles_in/>
- Some commenters found the garment motion not natural enough in weight, thickness, or material variation. Visual realism is a separate question from penetration-free solving. (2026-12-07)
  — <https://www.reddit.com/r/TopologyAI/comments/1yergpu/simulation_is_solved_in_practice_a_dress_sewn_and/>

## Superseded by this

- The public release should be treated as a complete open-source training and inference system.
  — <https://github.com/zhojyu/nedo>
- The 2026-12-07 intake date is the official date of the simplified implementation release.
  — <https://github.com/zhojyu/nedo>

## Still unknown

- The repository promises a fuller implementation but gives no release date for training code or configurable history.
- Solver quality, residuals, penetration counts, and performance are measurements by the authors or the community. We have not reproduced them independently.
- The project page lists several browser, mobile, and non-CUDA implementations as community projects, not as targets the official repository supports.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/zhojyu/nedo | GitHub - zhojyu/nedo: Implementation for Neural Deformable Optimizer \(NeDO\), a generic neural solver. | 2026-12-08 |
| https://zhoujingyu.com/nedo/ | Neural Deformable Optimizer \(NeDO\) | 2026-12-08 |
| https://zhoujingyu.com/nedo/nedo.pdf | Neural Deformable Optimizer | 2026-12-08 |
| https://xabcnews.com/articles/907f0afb-4ec3-4388-9c09-c5fa7f92f16d | NeDO：11 万参数算布料，双层衣服测试零穿模 | 2026-12-08 |
| https://www.reddit.com/r/TopologyAI/comments/1yergpu/simulation_is_solved_in_practice_a_dress_sewn_and/ | "Simulation Is Solved" in Practice: A Dress Sewn and Walked Down a Runway | 2026-12-08 |
| https://www.reddit.com/r/TopologyAI/comments/1yfe0q6/new_nvidia_cloth_solver_soft_body_wrinkles_in/ | New NVIDIA Cloth Solver \+ Soft Body: Wrinkles in Real Time, Zero Clipping | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:nedo, thread nedo-neural-cloth-solver-release, 4 dated events 2026-12-04 → 2026-12-07.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** high. The dated supersedes above say what is obsolete.
