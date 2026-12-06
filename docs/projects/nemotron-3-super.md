---
title: Nemotron 3 Super
category: projects
date: 2026-03-12
tags: [llm_releases, nemotron-3-super, project]
aliases: ["Nemotron 3 Super"]
---

# Nemotron 3 Super

**Development line:** `project:nemotron-3-super` · thread `nemotron-3-super`  
**Last event:** 2026-03-12 · 1 dated since 2026-03-12 · **Researched:** 2026-09-05 · confidence: high

## What it is

Nemotron 3 Super is NVIDIA's open hybrid Mamba-Transformer MoE model for teams building agentic systems, programming and long context. Capabilities: reasoning, tool calling, code, context up to 1 million tokens. Measure: 120B parameters in total, 12B active; the BF16 weights take 247 GB. Verdict: suitable for serving or API integration of large agentic tasks, but not for a typical single local GPU.

## Development line

- **2026-03-12 — NVIDIA announced Nemotron 3 Super.** 120B/12B-active, hybrid Mamba-Transformer Latent MoE with MTP, a 1M-token window, open weights, datasets and recipes; the primary announcement is dated 2026-03-11, so the event date records when the link appeared, not NVIDIA's publication date. Addition to this step: NVIDIA specifies RL across 21 environment configurations and more than 1.2 million rollouts.

## What changed

2026-03-12 — NVIDIA-Nemotron-3-Super-120B-A12B was released: 120B/12B-active, hybrid Mamba-Transformer Latent MoE with MTP, a 1M-token window, open weights, datasets and recipes; the primary announcement is dated 2026-03-11, so the event date records when the link appeared, not NVIDIA's publication date. Addition to this step: NVIDIA specifies RL across 21 environment configurations and more than 1.2 million rollouts. 2026-03-25 — NVIDIA reported fixes for streaming force_nonempty_content and for tool calling with the qwen3coder parser in vLLM and TensorRT-LLM; for anyOf, a tool call must return an object, not a string. This is a separate later change, not part of the 12 March launch.

## How to use this

Starting 2026-03-12, practitioners evaluating agentic-reasoning models should add Nemotron 3 Super to their evaluation shortlist and consult the linked model and cookbook resources to assess deployment fit; this unresearched branch does not establish benchmark or licensing conclusions.

1. For a local prototype, load the BF16 checkpoint through Transformers with trust_remote_code=True, or run a vLLM server with the model name; access it through the OpenAI-compatible /v1/chat/completions API.
  — <https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16/tree/main>
2. For agentic coding through OpenRouter, set the model nvidia/nemotron-3-super-120b-a12b:free and limit the context and output in the agent configuration.
  — <https://docs.nvidia.com/nemotron/latest/usage-cookbook/Nemotron-3-Super/OpenScaffoldingResources/README.html>
3. For reproducible training or adaptation, use the Nemotron repository, uv sync, and the staged pipeline of pretrain, SFT, RL and eval on a Slurm cluster.
  — <https://github.com/NVIDIA-NeMo/Nemotron/blob/main/docs/nemotron/super3/README.md>

## Best practices

- For Hopper, choose the published FP8 checkpoint, and for Blackwell, NVFP4; do not transfer performance expectations between them without measuring on your own hardware.
  — <https://github.com/NVIDIA-NeMo/Nemotron/blob/main/docs/nemotron/super3/quantization.md>
- If you use the qwen3coder tool parser or streaming, pin the versions with the fixes: vLLM 0.18.0 or a compatible TensorRT-LLM/NIM release, then check the anyOf tool call structure in an integration test.
  — <https://github.com/NVIDIA-NeMo/Nemotron/discussions/124>

## Superseded by this

- 2026-03-25 — the earlier assumption that streaming force_nonempty_content works and that qwen3coder anyOf tool calls always have an object structure is outdated: fixed server versions are required.
- 2026-03-12 — the earlier Nemotron Super is replaced as the performance reference by the new Nemotron 3 Super; NVIDIA claims more than 5× throughput, but this is not a universal guarantee for a different configuration.

## Still unknown

- The availability, limits and terms of the free OpenRouter route at the time of use were not checked; they may change.
- The PinchBench score of 85.6% is NVIDIA's claim about a specific benchmark, not an independent guarantee of quality in your agentic environment.

## Sources

| source | title | read |
|---|---|---|
| https://developer.nvidia.com/blog/introducing-nemotron-3-super-an-open-hybrid-mamba-transformer-moe-for-agentic-reasoning/ | Introducing Nemotron 3 Super: An Open Hybrid Mamba-Transformer MoE for Agentic Reasoning | 2026-09-05 |
| https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16/tree/main | nvidia/NVIDIA-Nemotron-3-Super-120B-A12B-BF16 | 2026-09-05 |
| https://docs.nvidia.com/nemotron/latest/usage-cookbook/Nemotron-3-Super/OpenScaffoldingResources/README.html | Nemotron 3 Super with Agentic Coding Tools | 2026-09-05 |
| https://github.com/NVIDIA-NeMo/Nemotron/blob/main/docs/nemotron/super3/README.md | Nemotron 3 Super Training Recipe | 2026-09-05 |
| https://github.com/NVIDIA-NeMo/Nemotron/blob/main/docs/nemotron/super3/quantization.md | Nemotron 3 Super Quantization | 2026-09-05 |
| https://github.com/NVIDIA-NeMo/Nemotron/discussions/124 | Nemotron 3 Super Improvements and Fixes | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:nemotron-3-super`, thread `nemotron-3-super`, 1 dated events 2026-03-12 → 2026-03-12.
- **Practical note:** Starting 2026-03-12, practitioners evaluating agentic-reasoning models should add Nemotron 3 Super to their evaluation shortlist and consult the linked model and cookbook resources to assess deployment fit; this unresearched branch does not establish benchmark or licensing conclusions.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
