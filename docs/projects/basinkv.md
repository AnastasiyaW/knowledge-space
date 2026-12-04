---
title: "Basinkv: basinkv-release-and-integrations — Basinkv Release And Integrations"
category: "projects"
date: 2026-12-03
tags: ["basinkv", "basinkv-release-and-integrations", "project"]
aliases: ["Basinkv: basinkv-release-and-integrations"]
---

# Basinkv: basinkv-release-and-integrations — Basinkv Release And Integrations

BasinKV is an open-source KV-cache layer for operators running long-context local LLMs.

**Development line:** project:basinkv · thread basinkv-release-and-integrations  
**Last event:** 2026-12-03 · 3 dated since 2026-11-30 · **Researched:** 2026-12-04 · confidence: medium

## What it is

BasinKV is for long-context local LLMs when keeping the full cache on the GPU would exhaust its memory. It keeps a fixed working set on the GPU, stores older KV blocks in pinned host RAM or NVMe, and prefetches selected blocks over PCIe. The integration differs across llama.cpp, SGLang, and vLLM V1, so deployment depends on the engine's documented revision and support level. It is runtime-specific serving infrastructure, not a standalone model runtime.

## Development line

- **2026-11-30 — Basinkv: basinkv-release-and-integrations update.** Zellige published a technical launch overview for BasinKV. It describes the RAM/NVMe tiered KV-cache design and integration paths for llama.cpp, SGLang, and vLLM V1. (found in research)
- **2026-12-03 — Zellige releases BasinKV for long-context local LLM inference.** Zellige announced a design that moves older attention KV-cache data into system RAM, keeps a working set on the GPU, and prefetches blocks over PCIe. It offers a llama.cpp sparse-decode integration with prompt-cache storage on NVMe, SGLang support that requires an engine patch, and a vLLM V1 prefix-cache plugin. The post reports llama-bench generation speedups on pre-filled context. For example, Qwen3.6-35B-A3B at 256K on an L4 24 GB went from OOM to 67.1 tokens/s. Requirements include NVIDIA with CUDA and a llama.cpp patch pinned to a specific commit.
- **2026-12-03 — Zellige releases BasinKV for long-context local LLM inference.** Zellige announced that BasinKV offloads older KV-cache data to system RAM and prefetches needed blocks over PCIe while keeping a working set on the GPU. The announcement lists integrations for llama.cpp, SGLang and vLLM V1, requires NVIDIA with CUDA, and reports llama-bench generation speedups on filled contexts. One example is Qwen3.6-35B-A3B at 256K on an A100 80 GB, which went from 95.0 to 141.1 tokens/s.
- **2026-12-03 — other reporting on this date.**
  - The launch documentation identifies the tested L4 configuration as Qwen3.6-35B-A3B Q4\_K\_M at 256K context. Stock llama.cpp reportedly reached CUDA OOM from 64K, while BasinKV reported 67.12 tokens/s and 84.8 MiB of GPU KV cache plus index. These are vendor measurements. (2026-11-30) — <https://zellige.ai/research/basinkv-launch>
  - A Chinese technical report independently preserves the reported L4 configuration and says the published results were vendor-reported and had not been independently reproduced at publication. (2026-12-03) — <https://hub.baai.ac.cn/view/60279>

## What changed

On 2026-11-30, Zellige published the technical launch overview. It documents the OasisKV-derived design, the default 2,048-token GPU working set, and engine-specific integration paths.

The current release documentation keeps the `oasiskv` package, flag, and connector names for v0.1 compatibility, despite the public BasinKV name.

## How to use this

1. Choose the engine path: use the pinned wiring patch for llama.cpp, the exact-anchor installer for SGLang, or the out-of-tree connector for vLLM V1 prefix caching.
  — <https://github.com/zellige-ai/basinkv>
2. For llama.cpp, check out the documented commit, apply the supplied wiring script, build with CUDA, and start the server with the `--oasiskv` flags for the model and context size.
  — <https://zellige.ai/research/basinkv-launch>
3. For vLLM V1, install the package, configure `OasisKVConnector` through `--kv-transfer-config`, and set explicit RAM/NVMe cache budgets.
  — <https://zellige.ai/research/basinkv-launch>

## Best practices

- Pin the documented engine revision and integration patch. The llama.cpp and SGLang paths depend on exact upstream anchors.
  — <https://github.com/zellige-ai/basinkv>
- Treat published throughput as workload-specific vendor benchmarks. Reproduce them on the target model, context length, GPU, PCIe path, and host-memory configuration before sizing hardware.
  — <https://zellige.ai/research/basinkv-launch>
- Set the vLLM `pcie\_quant` option explicitly. The documented default is `wht\_int4`; choose RAM, NVMe, or mixed cache mode deliberately.
  — <https://github.com/zellige-ai/basinkv>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The two reviewed records have the same date, title, and source set. Public evidence does not establish that they are separate product changes.
- Performance figures are vendor measurements. No qualifying independent reproduction was found.
- The repository documents broader experimental and compile-verified backend work. Check support against the current engine and platform matrix before deployment.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/zellige-ai/basinkv | zellige-ai/basinkv | 2026-12-04 |
| https://zellige.ai/research/basinkv-launch | BasinKV: Long Context Without the KV Cache Tax | 2026-12-04 |
| https://hub.baai.ac.cn/view/60279 | Zellige open-sources BasinKV v0.1: KV cache offloaded to host RAM/NVMe | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:basinkv, thread basinkv-release-and-integrations, 3 dated events 2026-11-30 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.