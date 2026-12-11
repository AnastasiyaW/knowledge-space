---
title: "Worldrender"
category: "projects"
date: 2026-12-10
tags: ["project", "worldrender", "worldrender-open-release"]
aliases: ["Worldrender"]
---

# Worldrender

WorldRender is a Tencent research tool for generating camera-controlled video worlds from 3D proxies.

**Development line:** project:worldrender · thread worldrender-open-release  
**Last event:** 2026-12-10 · 3 dated since 2026-12-09 · **Researched:** 2026-12-11 · confidence: medium

## What it is

WorldRender is a research implementation for teams generating camera-controlled video worlds from 3D proxies. It suits research and controlled rendering experiments. It is not a hosted inference service.

It takes:

- proxy video
- aligned depth and camera poses
- an opening image or text prompt
- historical generated frames

It provides:

- inference code
- a proxy-control LoRA
- a memory benchmark

It needs Linux, an NVIDIA GPU, about 150 GB for weights, and gated model access.

## Development line

- **2026-12-09 — Worldrender update.** Maintainers said the planned main WorldRender training set is roughly 6-7 TB. A separate WorldRender-Aux set is roughly 150 TB. Neither was released there yet.
- **2026-12-10 — Tencent releases WorldRender interactive video world model.** Tencent published WorldRender, a system for generating interactive video worlds controlled via 3D proxies. It uses geometry-guided memory to keep scenes consistent when the camera revisits locations. The release includes inference code, LoRA weights, and the WorldRender-bench benchmark on GitHub and Hugging Face. The full dataset of 4110 Unreal Engine clips is reported as forthcoming on ModelScope.
- **2026-12-10 — Tencent releases WorldRender interactive video world model.** Tencent introduced WorldRender, a system for generating interactive video worlds controlled by 3D proxies. It uses geometry-guided memory to keep scenes consistent when the camera revisits locations. The release includes inference code, LoRA weights, and the WorldRender-bench benchmark on GitHub and Hugging Face. The full dataset is to follow on ModelScope.
- **2026-12-10 — further details from the same date.**
  - The released model part is a rank-384 BF16 proxy-control LoRA of about 4.15 GB for MiniMax-H3 Ref2VA. The base model and the separate DMAD four-step sampler LoRA are also required. (2026-12-07) — [Hugging Face](https://huggingface.co/TencentARC/WorldRender)
  - The benchmark has two released memory suites: Cross-View Revisit with 55 cases, and Same-Pose Revisit with 12 trajectories and 144 scoring pairs. The full training dataset was still listed as forthcoming. (2026-12-08) — [GitHub](https://github.com/TencentARC/WorldRender)

## What changed

WorldRender pairs a multi-modal, multi-fidelity proxy dataset with geometry-guided retrieval of earlier generated frames. Camera revisits become something the benchmark measures, not an untested visual claim.

## How to use this

1. Clone the repository and create the locked Linux x86-64, Python 3.12 inference environment with uv.
  — [repository](https://github.com/TencentARC/WorldRender)
2. Request access to the WorldRender LoRA and authenticate with Hugging Face. Then download MiniMax-H3 Ref2VA, the WorldRender LoRA, and the DMAD sampler LoRA.
  — [model page](https://huggingface.co/TencentARC/WorldRender)
3. Run a packaged demo with inference.py. Or supply an aligned proxy video, linear camera-space depth, camera poses, and one appearance input.
  — [inference guide](https://github.com/TencentARC/WorldRender/blob/main/docs/inference.md)
4. For a comparison, download the benchmark, validate one MP4 per declared case, and evaluate it. Summarize only complete coverage, unless you are reporting an interim result.
  — [benchmark guide](https://github.com/TencentARC/WorldRender/blob/main/benchmark/README.md)

## Best practices

- Align proxy frames, depth, intrinsics, and camera poses by frame index. Use camera-space Z depth, with matching units and axes.
  — [inference guide](https://github.com/TencentARC/WorldRender/blob/main/docs/inference.md)
- In the benchmark, do not give ground-truth RGB or evaluation files to the generator. Generate the Same-Pose return leg under reverse camera controls, not by reversing the outbound video.
  — [benchmark guide](https://github.com/TencentARC/WorldRender/blob/main/benchmark/README.md)
- Run benchmark comparisons under the same declared setting. State coverage explicitly when results are incomplete.
  — [benchmark guide](https://github.com/TencentARC/WorldRender/blob/main/benchmark/README.md)

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The two 2026-12-10 release entries share a title and an essentially identical description. No public source shows them as separate changes.
- The full training dataset is not available in the public materials checked. Its final host, timing, and access terms are unconfirmed.
- The model weights are gated and fall under the MiniMax H3 Community License Agreement, which includes territorial restrictions. Check availability for your own case before deployment.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/TencentARC/WorldRender | GitHub - TencentARC/WorldRender: Official codebase for "WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling" | 2026-12-11 |
| https://huggingface.co/TencentARC/WorldRender | TencentARC/WorldRender · Hugging Face | 2026-12-11 |
| https://arxiv.org/abs/2612.11702 | WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling | 2026-12-11 |
| https://github.com/TencentARC/WorldRender/blob/main/docs/inference.md | WorldRender/docs/inference.md at main · TencentARC/WorldRender | 2026-12-11 |
| https://github.com/TencentARC/WorldRender/blob/main/benchmark/README.md | WorldRender/benchmark/README.md at main · TencentARC/WorldRender | 2026-12-11 |
| https://luocfprime.github.io/WorldRender/ | WorldRender · Project Page | 2026-12-11 |
| https://github.com/TencentARC/WorldRender/issues/1 | Release WorldRender full training dataset on Hugging Face · Issue \#1 · TencentARC/WorldRender | 2026-12-11 |
| https://www.alphaxiv.org/zh/abs/2612.11702 | WorldRender：用于代理条件世界建模的多模态、多保真度数据集 | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:worldrender, thread worldrender-open-release, 3 dated events 2026-12-09 → 2026-12-10.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above say what is obsolete.
