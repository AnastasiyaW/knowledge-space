---
title: "Dust"
category: "projects"
date: 2026-12-17
tags: ["dust", "dust-3d-generation", "project"]
aliases: ["Dust"]
---

# Dust

Dust is a family of open-weight 2B, 4B and 9B models from Sandflow that write editable 3D assets as code, for 3D practitioners and ComfyUI users.

**Development line:** project:dust · thread dust-3d-generation  
**Last event:** 2026-12-17 · 1 dated since 2026-12-17 · **Researched:** 2026-12-18 · confidence: medium

## What it is

Dust writes 3D assets as code. The output is a Sand3D Python script you can edit, not a raw polygon mesh.

- It takes a text prompt or 1 to 4 reference photos and outputs a complete Sand3D Python script in one inference pass.
- The models are full fine-tunes of Qwen 3.5. Training used supervised fine-tuning, then reinforcement learning, on more than 110,000 industrial, hard-surface and organic assets.
- It works in ComfyUI through the comfyui-dust node pack. The nodes run the script in a sandboxed background Blender process and output .glb files.

Asset output depends on a valid Sand3D script running in Blender. Independent benchmark comparisons remain unverified here.

It is practical for parametric props, hard-surface objects, and work where you change numerical dimensions in code instead of sculpting meshes directly.

## Development line

- **2026-12-17 — Sandflow releases Dust 2B, 4B and 9B models that generate 3D code.** Dust writes editable 3D assets as Sand3D code instead of polygons. The post says the 9B model reaches 98% of Opus 5.5's result on 3D benchmarks. The Dust weights are CC BY-NC 4.0. The ComfyUI nodes are Apache-2.0.
  - The accompanying paper, "Dust: Small Open Models That Write 3D Assets as Code," reports that the models were trained on over 110,000 industrial, hard-surface and organic assets in Sand3D. Training was supervised fine-tuning, then reinforcement learning. The reward checks absolute scale, structural connectivity and geometric validity. (2026-12-17) — [the arXiv paper](https://arxiv.org/abs/2612.20963)
  - Dust 2B, 4B and 9B are full fine-tunes of Qwen 3.5. They take a text prompt or 1 to 4 reference photos (single-view or multi-view). They emit a complete Sand3D script in one inference attempt. They ship as single-file format checkpoints for ComfyUI. (2026-12-17) — [the Sandflow/dust collection](https://huggingface.co/collections/Sandflow/dust)
  - The comfyui-dust custom node pack runs the generated Sand3D Python script in a sandboxed background process inside Blender or a compatible runtime. It outputs standard .glb 3D files. (2026-12-17) — [the comfyui-dust repo](https://github.com/Sandflow-ai/comfyui-dust)

## What changed

Sandflow fine-tuned Qwen 3.5 at 2B, 4B and 9B parameter sizes. Training used supervised fine-tuning, then reinforcement learning with geometric validity, connectivity and scale rewards. The data was more than 110,000 Sand3D assets.

They published the models with a technical paper and the comfyui-dust node pack. The node pack runs scripts in sandboxed Blender and exports .glb files.

## How to use this

1. Download the Dust 2B, 4B or 9B weights, or the single-file ComfyUI checkpoints, from the [Sandflow/dust collection](https://huggingface.co/collections/Sandflow/dust).
2. Install the [comfyui-dust node pack](https://github.com/Sandflow-ai/comfyui-dust) in ComfyUI. Blender or a compatible runtime must be available for background script execution.
3. Give it a text prompt or 1 to 4 reference photos. It writes a complete Sand3D Python script in one inference pass. See the [Sandflow/dust collection](https://huggingface.co/collections/Sandflow/dust).
4. Run the node workflow. It executes the Sand3D script in a sandboxed background process and exports a .glb asset. To change the geometry, edit the explicit dimension variables in the script and run it again. See the [comfyui-dust repo](https://github.com/Sandflow-ai/comfyui-dust).

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Exact benchmark scores are not verified. That includes the 98% comparison against Opus 5.5. The full arXiv paper text and the Hugging Face model cards were not fetched directly.
- Repository install commands, supported Blender versions, VRAM requirements, and license details on Hugging Face and GitHub were not checked directly. Only search summaries were read.
- Search hits from sandflow.ai, medium.com, grainzilla.com, comfyui-wiki.com, youtube.com, actuia.com and sohu.com gave no exact page paths, so they are not used as sources. Their claims stay unconfirmed: a ~2.8x code conciseness ratio versus Blender Python, 116,151 programs, 2.7M SFT samples, and a conflicting 2025 year on sohu.com.
- No independent practitioner reviews, GitHub issues, or community forum threads with exact URLs were found in English or Simplified Chinese search.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2612.20963 | Dust: Small Open Models That Write 3D Assets as Code | 2026-12-18 |
| https://huggingface.co/collections/Sandflow/dust | Sandflow/dust collection on Hugging Face | 2026-12-18 |
| https://github.com/Sandflow-ai/comfyui-dust | Sandflow-ai/comfyui-dust: ComfyUI custom nodes for Dust | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:dust, thread dust-3d-generation, 1 dated event, 2026-12-17 → 2026-12-17.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above are the authority for what is obsolete.
