---
title: "Mflashkv"
category: "projects"
date: 2026-12-10
tags: ["mflashkv", "mflashkv-open-source-release", "project"]
aliases: ["Mflashkv"]
---

# Mflashkv

MFlashKV is an open-source KV-cache I/O engine that lets accelerators read and write NVMe SSDs directly, for inference operators.

**Development line:** project:mflashkv · thread mflashkv-open-source-release  
**Last event:** 2026-12-10 · 2 dated since 2026-12-07 · **Researched:** 2026-12-10 · confidence: medium

## What it is

MFlashKV is a low-level KV-cache I/O engine for inference operators. It has CUDA and Ascend backends, direct 4 KiB NVMe reads and writes, and local or RoCEv2 links. It needs dedicated storage hardware and is not a complete serving stack. Evaluate it as infrastructure for a co-designed sparse-attention system, not as desktop cache software.

## Development line

- **2026-12-07 — Mflashkv update.** MiniMax announced MFlashKV as open source. It stated that the implementation supports direct NVMe access from Huawei Ascend 950DT AIV cores, as well as the NVIDIA-oriented path.
- **2026-12-10 — MiniMax releases MFlashKV KV-cache engine.** MiniMax published the MFlashKV engine on GitHub under the MIT license. Accelerators can read and write a language model's KV cache directly to NVMe SSDs, bypassing the operating system.
  - The public code is only the remote-NVMe SSD read/write engine. MiniMax describes the wider production system as using MSA2 selections two layers ahead, so the repository is not a complete drop-in cache service. (2026-12-07) — <https://www.minimax.io/blog/mflashkv-open>

## What changed

The public release exposes the accelerator-to-NVMe transport engine. The published serving results depend on the broader MiniMax-M4 model and storage co-design.

## How to use this

1. Pick a supported path: CUDA on Linux x86-64 with Hopper-or-newer hardware, using either local NVMe or RoCEv2, or Ascend 950 AIV on Linux AArch64.
  — <https://github.com/MiniMax-AI/MFlashKV>
2. Prepare a dedicated offline SSD controller. Unmount its filesystems, disable swap, stop I/O, and unbind the native NVMe driver before loading the target module.
  — <https://github.com/MiniMax-AI/MFlashKV>
3. Build the initiator library and the target module for the chosen transport. Export and exchange the target endpoint, then run the supplied block-I/O examples.
  — <https://github.com/MiniMax-AI/MFlashKV>
4. Integrate requests through the native stream submit and finish stages. Group operations by IoLink and provide the payload memory from the application.
  — <https://github.com/MiniMax-AI/MFlashKV>

## Best practices

- Use a dedicated offline SSD for write tests. Raw 4 KiB writes can overwrite partition tables or filesystem metadata, and rebinding the driver cannot recover overwritten blocks.
  — <https://github.com/MiniMax-AI/MFlashKV>
- Treat two-layer-ahead block selection as model adaptation work. The published design relies on continued training to keep selection quality after the selection point moves.
  — <https://arxiv.org/abs/2612.09588>
- Benchmark under your own serving workload and hardware topology. The published evaluation uses MiniMax-M4, 32 NVMe SSDs across four nodes, and recorded agent sessions.
  — <https://arxiv.org/abs/2612.09588>

## What practitioners say

- One LocalLLM practitioner argues it is not worth it for a typical home rig. The published NVIDIA route needs Hopper-class and RoCEv2 hardware, and less KV-cache pressure does not fix model-weight memory pressure. (2026-12-11)
  — <https://www.reddit.com/r/LocalLLM/comments/1yfx3bo/minimax_put_its_context_cache_on_ssd_what_would/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent reproduction of MiniMax's end-to-end serving results was found.
- The public repository documents transport and block-I/O examples. It does not establish a supported integration with a general-purpose serving framework.
- Compatibility and quality for models other than the adapted MiniMax-M4 are unverified.

## Sources

| source | title | read |
|---|---|---|
| https://www.minimax.io/blog/mflashkv-open | MiniMax Open-Sources MFlashKV: Chinese-Made SSDs Cut KV Cache Costs by About 99% - MiniMax Research \| MiniMax | 2026-12-11 |
| https://github.com/MiniMax-AI/MFlashKV | GitHub - MiniMax-AI/MFlashKV · GitHub | 2026-12-11 |
| https://arxiv.org/abs/2612.09588 | MFlashKV: LLM Model and Storage Infrastructure Co-Design for High-Performance Sparse Attention Serving | 2026-12-11 |
| https://www.reddit.com/r/LocalLLM/comments/1yfx3bo/minimax_put_its_context_cache_on_ssd_what_would/ | MiniMax put its context cache on SSD. What would it take to do that at home? : r/LocalLLM | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:mflashkv, thread mflashkv-open-source-release, 2 dated events 2026-12-07 → 2026-12-10.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
