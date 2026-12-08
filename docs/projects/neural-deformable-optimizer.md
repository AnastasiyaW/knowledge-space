---
title: "Neural Deformable Optimizer (NeDO)"
category: "projects"
date: 2026-12-07
tags: ["neural-deformable-optimizer", "neural-deformable-optimizer-release", "project"]
aliases: ["Neural Deformable Optimizer (NeDO)"]
---

# Neural Deformable Optimizer \(NeDO\)

Neural Deformable Optimizer \(NeDO\) is a neural physics solver for cloth, soft bodies and fracture, with a simplified public implementation.

**Development line:** project:neural-deformable-optimizer · thread neural-deformable-optimizer-release  
**Last event:** 2026-12-07 · 4 dated since 2026-12-04 · **Researched:** 2026-12-08 · confidence: high

## What it is

Neural Deformable Optimizer \(NeDO\) is a graph-neural iterative solver. It updates mesh vertices from implicit-Euler energy gradients.

It handles:

- cloth
- multilayer garments
- stitching
- volumetric elastic bodies
- plasticity
- fracture
- robotic manipulation

The public implementation is simplified. It requires Linux, an NVIDIA GPU, and CUDA 12. Treat it as research code with a usable inference path, not as a complete production physics SDK.

## Development line

- **2026-12-04 — Neural Deformable Optimizer \(NeDO\) update.** The paper and overview video were released publicly.
- **2026-12-06 — Neural Deformable Optimizer \(NeDO\) update.** A simplified NeDO implementation was released. It comes with pretrained weights, examples, and inference code. Training and configurable history are not included.
- **2026-12-07 — NeDO neural physics solver for deformable objects announced.** The solver covers cloth, soft bodies, plasticity, seams, and fracture. It has 110k parameters and was trained in 98 minutes on one RTX 4090 without supervision. On two cloth layers it runs about 5x faster than VBD \(65 vs 12 FPS\). A WebGPU browser demo is available. NVIDIA and Dalian University of Technology built it jointly.
- **2026-12-07 — NeDO neural physics solver for deformable objects released.** The Neural Deformable Optimizer \(NeDO\) is a 110k-parameter unsupervised neural solver for cloth, soft bodies, plasticity, seams and fracture. The reported figures are 65 FPS versus 12 FPS for VBD on two cloth layers, and zero interpenetrations in test scenes. It has a WebGPU browser demo and is a joint project of NVIDIA and Dalian University of Technology.
- **2026-12-07 — other reporting on this date.**
  - The paper describes NeDO as a graph neural network. It takes current and recent implicit-Euler potential gradients plus prior updates, then predicts an iterative vertex displacement. Collision truncation can be applied between iterations. (2026-12-04) — <https://zhoujingyu.com/nedo.pdf#page=1>
  - The public repository calls its code a simplified implementation, without training or configurable history. Its own release note dates it 2026-12-06, so the 2026-12-07 release label is not the repository's code-release date. (2026-12-06) — <https://github.com/zhojyu/nedo>

## What changed

NeDO went from a public paper and video to a public simplified implementation. The implementation ships with pretrained weights, examples, and an interactive WebGPU demonstration. Training and configurable history are still outside the released code.

## How to use this

1. Use Linux with an NVIDIA GPU and CUDA 12. Create and activate the supplied Conda environment.
  — <https://github.com/zhojyu/nedo>
2. Download the example-data archive and place it beside the repository, as documented.
  — <https://github.com/zhojyu/nedo>
3. Run infer.py with one of the supplied example configurations and the 2026-12-05 pretrained checkpoint. Use render.py to render a rollout.
  — <https://github.com/zhojyu/nedo>
4. For a quick interactive look, open the project page in a WebGPU-capable browser and change the simulation controls.
  — <https://zhoujingyu.com/nedo/>

## Best practices

- Start with a supplied example and its pretrained checkpoint before changing the scene configuration. The repository is explicitly a simplified implementation, not the full training system.
  — <https://github.com/zhojyu/nedo>
- Read the penetration-free and performance claims as results from the authors' tested scenes. Check the mesh, material, contact, and hardware conditions of your own workload.
  — <https://zhoujingyu.com/nedo.pdf#page=1>

## What practitioners say

- One community commenter read the reported single-instance frame-rate range as a sign that NeDO is currently a technology demonstration. In that view it is not a direct fit for games or large film production. (2026-12-08)
  — <https://www.reddit.com/r/TopologyAI/comments/1yelsfs/nvidia_solved_simulation_100x_faster_in_tests/>

## Superseded by this

- The earlier state, where only a paper and video were public, is obsolete. A simplified implementation is now available.
  — <https://github.com/zhojyu/nedo>

## Still unknown

- The repository does not document a stable API, supported operating systems beyond Linux, or a production support policy.
- No independent benchmark reproduction was found.
- The full implementation and training pipeline are explicitly future work.

## Sources

| source | title | read |
|---|---|---|
| https://zhoujingyu.com/nedo/ | Neural Deformable Optimizer \(NeDO\) | 2026-12-08 |
| https://github.com/zhojyu/nedo | GitHub - zhojyu/nedo: Implementation for Neural Deformable Optimizer \(NeDO\), a generic neural solver. | 2026-12-08 |
| https://zhoujingyu.com/nedo.pdf#page=1 | Neural Deformable Optimizer | 2026-12-08 |
| https://www.reddit.com/r/TopologyAI/comments/1yelsfs/nvidia_solved_simulation_100x_faster_in_tests/ | NVIDIA Solved Simulation. 100x Faster In Tests. Runs On A Phone. | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:neural-deformable-optimizer, thread neural-deformable-optimizer-release, 4 dated events 2026-12-04 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
