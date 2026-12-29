---
title: ComfyUI Sol-Attn — Blackwell and Triton implementations
category: projects
date: 2026-08-07
tags: [blackwell-and-triton-implementations, comfyui-sol-attn, project]
aliases: ["ComfyUI Sol-Attn"]
---

# ComfyUI Sol-Attn — Blackwell and Triton implementations

**Development line:** `project:comfyui-sol-attn` · thread `blackwell-and-triton-implementations`  
**Last event:** 2026-08-07 · 1 dated since 2026-08-07 · **Researched:** 2026-09-05 · confidence: medium

## What it is

ComfyUI Sol-Attn is a common name for two community extensions for ComfyUI that replace attention in MiniMax H3 with the sparse Sol-Attn variant. — Kijai: an experimental Triton variant, reportedly tested with MiniMax H3 on RTX 4090 and RTX 5090. — KingGore: a variant for RTX 5090 (SM120) that uses PyTorch flex_attention. Limit: KingGore's measurement is 1.46× at 4K and 9.00× at 32K tokens against SDPA after warm-up, only for its MiniMax H3/RTX 5090 configuration. Verdict: this is a tool for A/B testing of long H3 renders, not a universal ComfyUI accelerator.

## Development line

- **2026-08-07 — ComfyUI Sol-Attn implementations for Blackwell and Triton were linked.** The Triton variant by Kijai and the Blackwell variant by KingGore.

## What changed

2026-07-27 — the first version of the Sol-Attn work was published: training-free sparse attention with correction of skipped blocks. 2026-07-28 — NVIDIA released upstream Sol-Attn kernels for SM89/SM90/SM100/SM120 and integrations for HunyuanVideo-13B and Wan2.1-T2V-14B. 2026-08-04 — KingGore added v2 with exact attention for the conditioning prefix and dense final steps; Kijai accepted an import fix for pre-SM90 GPUs. 2026-08-06 — upstream Sol-Engine added MiniMax H3 on GB10 and RTX 5090; this is not a ComfyUI node release. 2026-08-07 — the ComfyUI branch recorded two independent implementations: Kijai's Triton variant and KingGore's Blackwell variant. 2026-08-17 — upstream Sol-Engine added an optimized SM89 kernel for RTX 4090; compatibility of Kijai's specific node remains Kijai's own question.

## How to use this

As of 2026-08-07, practitioners evaluating ComfyUI Sol-Attn should distinguish the Blackwell-targeted implementation from the Triton-targeted implementation and verify environment compatibility before adopting either.

1. For MiniMax H3 on RTX 5090, install the Blackwell variant into ComfyUI/custom_nodes and restart ComfyUI; it requires PyTorch 2.6+ and CUDA 12.x or 13.x.
  — <https://github.com/KingGore/ComfyUI_sol-attn_Blackwell/blob/main/README.md>
2. Insert the Sol-Attn MiniMax H3 Patcher between Load Diffusion Model and KSampler.
  — <https://github.com/KingGore/ComfyUI_sol-attn_Blackwell/blob/main/README.md>
3. Start with tau=1.0; the Blackwell variant documents the range 0.8–1.5. If artifacts appear, enable dense_steps or step_off for a dense final, and exact_kv for the exact conditioning prefix.
  — <https://github.com/KingGore/ComfyUI_sol-attn_Blackwell/blob/main/README.md>
4. For Kijai's Triton variant, limit the first MiniMax H3 test to RTX 4090 or RTX 5090, and tune start_percent, end_percent and tau on the same seed.
  — <https://github.com/kijai/ComfyUI-SolAttn_triton/blob/main/readme.md>

## Best practices

- Do not measure the first run: Triton compilation happens on first use and makes it slower.
  — <https://github.com/kijai/ComfyUI-SolAttn_triton/blob/main/readme.md>
- Compare speed and image on the same model, seed, resolution, step count and GPU: even upstream measurements record all these conditions.
  — <https://github.com/NVlabs/Sana/tree/sol-engine>
- On MiniMax H3, keep the final denoise steps dense if sparse attention leaves a noticeable error; exact_kv gives exact attention for the conditioning prefix at roughly 3% extra cost.
  — <https://github.com/KingGore/ComfyUI_sol-attn_Blackwell/blob/main/README.md>

## Superseded by this

- 2026-08-04 — for KingGore, the original sparse-only mode is outdated: v2 added dense_steps/step_off and exact_kv/exact_kv_and_rows to preserve MiniMax H3 quality.
- 2026-08-04 — for Kijai, the need to put up with a TensorDescriptor ModuleNotFoundError on pre-SM90 Triton builds is outdated: the fix was accepted, but confirmation is limited to RTX 3060 and is not a guarantee for RTX 20/10.

## Still unknown

- ComfyUI Sol-Attn is not a single project: Kijai and KingGore are separate repositories with different backends, GPU support and parameters. Their compatibility with each other is not documented.
- Kijai calls the project work in progress and documents tests only on RTX 4090 and RTX 5090; a merge for RTX 3060 does not prove support for all pre-SM90 GPUs.
- None of the NVIDIA upstream sources used declares an official ComfyUI node; Sol-Engine and community nodes should be treated as different integration paths.
- The Chinese search pass did not yield a primary Chinese-language source specific to these two repositories.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/kijai/ComfyUI-SolAttn_triton | kijai/ComfyUI-SolAttn_triton | 2026-09-05 |
| https://github.com/kijai/ComfyUI-SolAttn_triton/blob/main/readme.md | ComfyUI-SolAttn README | 2026-09-05 |
| https://github.com/kijai/ComfyUI-SolAttn_triton/pull/1 | Kijai pull request #1: pre-SM90 TensorDescriptor import fix | 2026-09-05 |
| https://github.com/KingGore/ComfyUI_sol-attn_Blackwell | KingGore/ComfyUI_sol-attn_Blackwell | 2026-09-05 |
| https://github.com/KingGore/ComfyUI_sol-attn_Blackwell/blob/main/README.md | KingGore Blackwell README | 2026-09-05 |
| https://github.com/KingGore/ComfyUI_sol-attn_Blackwell/commits/main | KingGore Blackwell commit history | 2026-09-05 |
| https://arxiv.org/abs/2607.24027 | Sol-Attn: Accelerating Video Generation Inference via On-the-Fly Attention Sparsification | 2026-09-05 |
| https://nvlabs.github.io/Sana/Sol-Attn/ | NVIDIA Sol-Attn project page | 2026-09-05 |
| https://github.com/NVlabs/Sana/tree/sol-engine | NVlabs/Sana sol-engine branch | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:comfyui-sol-attn`, thread `blackwell-and-triton-implementations`, 1 dated events 2026-08-07 → 2026-08-07.
- **Practical note:** As of 2026-08-07, practitioners evaluating ComfyUI Sol-Attn should distinguish the Blackwell-targeted implementation from the Triton-targeted implementation and verify environment compatibility before adopting either.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
