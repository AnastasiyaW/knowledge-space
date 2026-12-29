---
title: Nemotron 3.5 Lightning
category: projects
date: 2026-08-12
tags: [nemotron-3-5-lightning, nvidia-nemotron, nvidia_nemotron, project]
aliases: ["Nemotron 3.5 Lightning"]
---

# Nemotron 3.5 Lightning

**Development line:** `project:nvidia-nemotron` · thread `nemotron-3-5-lightning`  
**Last event:** 2026-08-12 · 1 dated since 2026-08-12 · **Researched:** 2026-09-05 · confidence: high

## What it is

Nemotron 3.5 Lightning is a text hybrid MoE model with 30B total and 3B active parameters for developers of agentic systems, chatbots and RAG. Capabilities: reasoning with a thinking switch, tool use, code, long context up to 1M tokens, speculative decoding; NVFP4 and BF16 variants are available. Practical limit: the NVFP4 checkpoint takes about 22 GB; NVIDIA indicates it runs on one DGX Spark or H100. Verdict: this is an execution model for frequent agentic calls, not a replacement for a larger model for complex planning.

## Development line

- **2026-08-12 — Nemotron 3.5 Lightning public model and playground resources surfaced.** The NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 was released — a commercially usable 30B/3B-active Mamba-2/MoE/attention hybrid with context up to 1M tokens; together with it, BF16, NVFP4, DSpark/DFlash for speculative decoding and routing through NeMo Switchyard were presented. The primary model card dates the release to 2026-08-11, so the 12 August event reflects the next day of publication or distribution, not a separate model.

## What changed

2026-08-12: the NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 was released — a commercially usable 30B/3B-active Mamba-2/MoE/attention hybrid with context up to 1M tokens; together with it, BF16, NVFP4, DSpark/DFlash for speculative decoding and routing through NeMo Switchyard were presented. The primary model card dates the release to 2026-08-11, so the 12 August event reflects the next day of publication or distribution, not a separate model. 2026-08-17: NVIDIA published an analysis of the NVFP4 QAD recipe: the checkpoint was compressed from about 66 GB BF16 to 22 GB; this is documentation for an already released checkpoint, not a new base release.

## How to use this

From 2026-08-12, practitioners should treat Nemotron 3.5 Lightning as a line with public model artifacts, a hosted playground, and related Switchyard tooling; select the specific published model or deployment path from those resources rather than relying on an unverified repost.

1. For a quick prototype, call the NVIDIA Build API through an OpenAI-compatible client with the model name `nvidia/nemotron-3.5-lightning-30b-a3b`; set `enable_thinking` and limit the reasoning budget to the task.
  — <https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b>
2. For self-hosting, run the NVFP4 checkpoint through vLLM or SGLang and use the name returned by `/v1/models` in the OpenAI-compatible client.
  — <https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4>
3. In an agentic system, route bulk actions to Lightning — tool calls, result checks and formatting — and leave complex planning to a stronger model.
  — <https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/>

## Best practices

- First measure the baseline NVFP4/BF16 path on your own tasks; choose speculative decoding by concurrency: DSpark is recommended for DGX Spark and low concurrency, and MTP for medium and high concurrency.
  — <https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/>
- Do not use routing as an implicit fallback: set explicit rules for which class of tasks goes to Lightning, and check the quality and cost of the routes through Switchyard.
  — <https://github.com/NVIDIA-NeMo/Switchyard>
- For a strict memory limit, consider NVFP4; NVIDIA's QAD recipe is meant to restore quality after aggressive quantisation and requires separate checking on the target agentic benchmarks.
  — <https://developer.nvidia.com/blog/developing-nemotron-3-5-lightning-nvfp4-with-qad-using-nvidia-model-optimizer/>

## Superseded by this

- 2026-08-17: the view that NVFP4 is just ordinary post-training quantisation is obsolete for the official Lightning NVFP4 checkpoint: NVIDIA describes QAD distillation on top of PTQ.
- 2026-08-12: for executing routine high-frequency agentic steps, the earlier recommendation to assign the same large reasoning model to every call was replaced by the architecture "planning — strong model, execution — Lightning".

## Still unknown

- The exact publication time of all five links of 12 August cannot be established from the available primary materials; the model card gives a release date of 2026-08-11, so a one-day difference may be due to publication time or time zone.
- NVIDIA's claims about speed and benchmarks do not replace measurement on specific hardware, server version, concurrency and the agent harness.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 model card | 2026-09-05 |
| https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/ | NVIDIA Nemotron 3.5 Lightning Delivers Fast, Accurate Specialized Task Execution for Long-Running Agents | 2026-09-05 |
| https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b | nvidia/nemotron-3.5-lightning-30b-a3b on NVIDIA Build | 2026-09-05 |
| https://github.com/NVIDIA-NeMo/Switchyard | NVIDIA-NeMo/Switchyard | 2026-09-05 |
| https://developer.nvidia.com/blog/developing-nemotron-3-5-lightning-nvfp4-with-qad-using-nvidia-model-optimizer/ | Developing Nemotron 3.5 Lightning NVFP4 with QAD Using NVIDIA Model Optimizer | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:nvidia-nemotron`, thread `nemotron-3-5-lightning`, 1 dated events 2026-08-12 → 2026-08-12.
- **Practical note:** From 2026-08-12, practitioners should treat Nemotron 3.5 Lightning as a line with public model artifacts, a hosted playground, and related Switchyard tooling; select the specific published model or deployment path from those resources rather than relying on an unverified repost.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:99150fbb26fb05c1e7476aab4c4cef1c64778e565132150ac0a954e6e4086a2a -->
# 2026-12-02 — NVIDIA publishes scientific post-training guidance for Nemotron 3.5 Super VL

NVIDIA publishes scientific post-training guidance for Nemotron 3.5 Super VL for teams building custom reinforcement-learning workflows.

The guide uses experimental data to build a custom reinforcement-learning environment with NeMo Gym. It then post-trains Nemotron 3.5 Super VL with NVIDIA NeMo RL. This is a Super VL workflow, not a Nemotron 3.5 Lightning release or Lightning-specific training recipe.

### Usage and practices

- Choose BF16 for higher-precision deployment, or NVFP4 when the serving stack and hardware support it. Confirm the model’s context and language limits before integration. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- Use Lightning for routine agent execution. Route complex planning to a stronger planning model when the application uses multiple models. [Source](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)
- Use the published Lightning recipe to choose supervised fine-tuning, PEFT, reinforcement learning, evaluation, or quantization stages for a customized checkpoint. [Source](https://docs.nvidia.com/nemotron/nightly/nemotron/lightning35/README.html)
- Use DFlash or DSpark only when their serving scenario matches the deployment. Measure the resulting system instead of assuming speculative decoding helps every workload. [Source](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)
- Start with the model card’s recommended sampling settings, temperature 1.0 and top\_p 0.95. Tune them only against a representative application evaluation. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- Reproduce or adapt the published evaluation recipes before comparing checkpoint results. Keep their container, prompt, inference, parser, and scoring settings. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- Treat Lightning as an execution-focused model in a routed system. Do not assume it is the right model for complex planning. [Source](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)

### What practitioners say

- One practitioner testing on DGX Spark found that a constrained required-tool-call request could repeat the same call until the token budget ran out. They recommend testing the client’s tool-calling contract with the actual model and parser combination. (2026-08-12) [Source](https://dev.classmethod.jp/articles/dgx-spark-nemotron-3-5-lightning-first-touch/)

### Additional evidence

- 2026-12-02: The scientific post-training recipe is specifically for multimodal Nemotron 3.5 Super VL. Lightning is a 30B-total, 3B-active text model. This event should not be read as a Lightning release or Lightning-specific scientific-training guide. [Source](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)
- 2026-12-02: NVIDIA states that the guide starts with a raw experimental dataset, builds a custom RL environment with NeMo Gym, and applies RL with NVIDIA NeMo RL to post-train Nemotron 3.5 Super VL. [Source](https://developer.nvidia.com/blog/post-training-nvidia-nemotron-to-increase-accuracy-in-your-scientific-domain/)
- 2026-12-02: The NVIDIA blog is dated Dec 02, 2026. [Source](https://developer.nvidia.com/blog/post-training-nvidia-nemotron-to-increase-accuracy-in-your-scientific-domain/)

### Subsequent developments

- 2026-08-11: NVIDIA released the Nemotron 3.5 Lightning 30B-A3B checkpoint line, including BF16 and NVFP4 forms, for autonomous-agent and general instruction-following deployments. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- 2026-10-14: NVIDIA published the technical overview for Nemotron 3.5 Super and Lightning. It documents Lightning’s 1M-token long-context phase and the DFlash and DSpark standalone speculative drafters. [Source](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)

### Limits and open questions

- No primary source found that presents the December 2 scientific post-training workflow as a Lightning-specific recipe. The cited guide names Nemotron 3.5 Super VL instead.
- No evidence was found that the scientific-domain drug-metabolism accuracy figures apply to Nemotron 3.5 Lightning.

<!-- Retained base: 3612f2547b4485a02c92a1388e8330818b941de1; article blob: 8fbfeab3ccc96e81a6ca297dfc0a92c109c7b561 -->
