---
title: "Expertflow"
category: "projects"
date: 2026-12-09
tags: ["expertflow", "expertflow-release-line", "project"]
aliases: ["Expertflow"]
---

# Expertflow

**Development line:** project:expertflow · thread expertflow-release-line  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: medium

## What it is

ExpertFlow is an Apache-2.0 MoE inference project for running Qwen3.6-35B-A3B on constrained NVIDIA GPUs or Apple Silicon.

It ships three things:

- a zero-fork vLLM plugin
- GPU/CPU expert placement
- a separate MLX engine

Published results cover vLLM 0.34.0 and 0.35.0 and a 24 GB MacBook M5. The code is new, so reproduce the benchmark claims locally before relying on them.

## Development line

- **2026-12-09 — ExpertFlow open-source release for offloaded LLM inference on vLLM and MLX.** ExpertFlow is an Apache-2.0 open-source project. It is a vLLM plugin \(enabled via VLLM\_PLUGINS=expertflow\) plus a separate MLX engine, built to run a 35B-parameter mixture-of-experts model. The author reports 3.4-10.3x faster GPU offloading than stock vLLM. On a 24 GB MacBook M5 with a 20 GB 4-bit model, the author reports 41-51 tok/s without SSD access.
- **2026-12-09 — ExpertFlow open-source offloading plugin for vLLM and MLX released.** The author released ExpertFlow under Apache-2.0. It is a plugin for vLLM, enabled via VLLM\_PLUGINS, and a separate MLX engine for Apple Silicon. The author reports 3.4–10.3x faster GPU offloading. For a 20 GB 4-bit Qwen3.6-35B-A3B model on a MacBook M5, the author reports 41–51 tokens/s without SSD access.
- **2026-12-09 — other reporting on this date.**
  - The GPU target is Qwen/Qwen3.6-35B-A3B: 70 GiB in BF16, 40 layers, 256 experts per layer, eight active experts per token. The vLLM path uses VLLM\_PLUGINS=expertflow and does not fork vLLM. (2026-12-09) — <https://habr.com/ru/articles/1117660/>
  - The Apple Silicon path uses the 20.4 GB 4-bit Qwen3.6-35B-A3B model on a 24 GB MacBook M5. The repository documents 3-bit MoE repacking and keeps dense and attention weights at 4-bit. The throughput figures come from the project's own author. (2026-12-09) — <https://habr.com/ru/articles/1117660/>

## What changed

The implementation is now public: a zero-fork vLLM plugin and a separate MLX engine. The repository documents GPU expert caching, CPU-tail execution, and MoE weight repacking for Apple Silicon, all for the named Qwen model.

## How to use this

1. Install the repository in editable development mode with pip install -e ".\[dev\]".
  — <https://github.com/Isk4R1oT/expertflow>
2. Run expertflow doctor. Then run expertflow profile with the target model and the available VRAM, to inspect the hardware and derive pool settings.
  — <https://github.com/Isk4R1oT/expertflow>
3. For the vLLM path, set EXPERTFLOW\_ENABLE=1 and VLLM\_PLUGINS=expertflow. Set hot slots and a VRAM reserve only after profiling the target host.
  — <https://github.com/Isk4R1oT/expertflow>
4. Run pytest -v to validate the installation. Only then compare throughput with stock vLLM, on the same model, version, GPU, concurrency and context workload.
  — <https://github.com/Isk4R1oT/expertflow>

## Best practices

- Run doctor and profile before choosing hot-expert slots. The repository uses those checks to account for GPU capability, PCIe bandwidth and available VRAM.
  — <https://github.com/Isk4R1oT/expertflow>
- Keep a VRAM reserve when you enable the vLLM plugin. The documented EXPERTFLOW\_VRAM\_RESERVE\_GIB setting is the explicit OOM headroom control.
  — <https://github.com/Isk4R1oT/expertflow>
- Treat throughput and quality figures as tied to one configuration until you reproduce them locally. The release compares several vLLM versions, hardware types, quantizations and concurrency levels.
  — <https://habr.com/ru/articles/1117660/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independently reproduced benchmark or third-party practitioner report was found.
- The repository documents an MLX implementation and benchmark results. Its README has no complete standalone MLX install and launch walkthrough.
- The two reviewed entries describe the same release day, so they do not establish two distinct development changes.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/articles/1117660/ | Как запустить 70 ГБ LLM на одной GPU в 3–10× быстрее и в 3× дешевле без потери качества \(и 130 tok/s на MacBook\) | 2026-12-10 |
| https://github.com/Isk4R1oT/expertflow | GitHub - Isk4R1oT/expertflow: Zero-training, strictly lossless MoE inference acceleration: RMSNorm lookahead \(96.7%-99.2%\), Roofline PCIe-vs-CPU-Tail dispatch, CUDA-graph-safe Unified Elastic VRAM Pool \(KV \<-\> Experts\), and Fused Triton Slot-Indexed MoE FFN. | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:expertflow, thread expertflow-release-line, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
