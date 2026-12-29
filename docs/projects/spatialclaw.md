---
title: SpatialClaw
category: projects
date: 2026-07-01
tags: [nvidia, project, spatialclaw, spatialclaw-development]
aliases: ["SpatialClaw"]
---

# SpatialClaw

**Development line:** `project:spatialclaw` · thread `spatialclaw-development`  
**Last event:** 2026-07-01 · 1 dated since 2026-07-01 · **Researched:** 2026-09-05 · confidence: high

## What it is

SpatialClaw is a training-free framework from NVIDIA and KAIST for teams that test VLMs on 3D, multi-view, video and 4D spatial tasks. The agent writes Python cells in a persistent Jupyter kernel, calls SAM3, Depth Anything 3, geometry and NumPy/SciPy, examines intermediate results, and then returns an answer. Measure: 59.9% average accuracy across 20 benchmarks, 11.2 pp above SpaceTools-Toolshed when compared on Gemma 4-31B. Verdict: this is a reproducible research runtime, not a lightweight library for an ordinary vision application.

## Development line

- **2026-07-01 — SpatialClaw project references shared.** A training-free agent with a code-as-action interface, a persistent Python/Jupyter kernel, a GPU perception server, and runs both on a single GPU machine and through SLURM.

## What changed

2026-07-01 — the official code and site of SpatialClaw were published: a training-free agent with a code-as-action interface, a persistent Python/Jupyter kernel, a GPU perception server, and runs both on a single GPU machine and through SLURM.

Addition to the 2026-07-01 event: the repository specifies the delivered components — a LangGraph runtime, AST checks of cells, planning/reflection loops, 20 benchmark loaders, a FastAPI GPU tool server, vLLM discovery/load balancing and SLURM launch managers. The official article dated 2026-06-11 reports the original result: 59.9% on 20 benchmarks and +11.2 pp relative to a recent spatial agent.

## How to use this

From 2026-07-01, practitioners can use the project website and NVlabs repository as the dated primary starting points for evaluating SpatialClaw; this evidence alone supports no specific workflow change.

1. Clone the repository recursively and run the official setup script; it creates the agent environments, CUDA and vLLM.
  — <https://github.com/NVlabs/SpatialClaw/blob/main/docs/installation.md>
2. Prepare Linux with an NVIDIA GPU, CUDA 12.x, Conda and access to the gated SAM3.1 weights; the FP8 variants from the article require Hopper/H100 or newer, and for A100/L40S the documentation points to the AWQ/GPTQ variants.
  — <https://github.com/NVlabs/SpatialClaw/blob/main/docs/installation.md>
3. Copy .env and choose a backend: self-hosted vLLM or an OpenAI-compatible endpoint; set the model/dataset JSON and run spatial_agent.entrypoints.run.
  — <https://github.com/NVlabs/SpatialClaw>
4. For SLURM, first set the account, partition and memory limits in the launch configs to match your cluster, then download the VLM and perception weights in advance on the login node.
  — <https://github.com/NVlabs/SpatialClaw/blob/main/docs/running.md>

## Best practices

- Always clone with --recursive or initialize the submodules separately: SAM3, Pi3, Depth-Anything-3 and map-anything are pinned to specific revisions.
  — <https://github.com/NVlabs/SpatialClaw/blob/main/docs/installation.md>
- Before a SLURM run, download all weights in advance: compute jobs run with HF_HUB_OFFLINE=1, and a missing local artifact fails the job with LocalEntryNotFoundError.
  — <https://github.com/NVlabs/SpatialClaw/blob/main/docs/running.md>
- Do not use the HF model path as llm_model when llm_base_url=vllm: specify served_name from models.json; for an external OpenAI-compatible endpoint, use the model identifier it expects.
  — <https://github.com/NVlabs/SpatialClaw/blob/main/docs/configuration.md>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The documentation does not specify a separate versioned release or tag tied to 2026-07-01; the date refers to the availability of the project and code at the stated event, not to a confirmed GitHub Release.
- The repository license is NVIDIA Source Code License-NC; suitability for commercial use must be checked separately against its full text.

## Sources

| source | title | read |
|---|---|---|
| https://spatialclaw.github.io/ | SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning | 2026-09-05 |
| https://github.com/NVlabs/SpatialClaw | NVlabs/SpatialClaw repository | 2026-09-05 |
| https://github.com/NVlabs/SpatialClaw/blob/main/docs/installation.md | SpatialClaw Installation | 2026-09-05 |
| https://github.com/NVlabs/SpatialClaw/blob/main/docs/running.md | SpatialClaw Running Experiments | 2026-09-05 |
| https://github.com/NVlabs/SpatialClaw/blob/main/docs/configuration.md | SpatialClaw Configuration & Benchmarks | 2026-09-05 |
| https://arxiv.org/abs/2606.13673 | SpatialClaw: Rethinking Action Interface for Agentic Spatial Reasoning | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:spatialclaw`, thread `spatialclaw-development`, 1 dated events 2026-07-01 → 2026-07-01.
- **Practical note:** From 2026-07-01, practitioners can use the project website and NVlabs repository as the dated primary starting points for evaluating SpatialClaw; this evidence alone supports no specific workflow change.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
