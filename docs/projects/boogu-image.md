---
title: Boogu-Image
category: projects
date: 2026-06-18
tags: [boogu-image, boogu-image-development, boogu_image, project]
aliases: ["Boogu-Image"]
---

# Boogu-Image

**Development line:** `project:boogu-image` · thread `boogu-image-development`  
**Last event:** 2026-06-18 · 1 dated since 2026-06-18 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Boogu-Image is a research family of open checkpoints for teams that need a local analogue of the Qwen-Image and ComfyUI combination. — Base: text-to-image, dense Chinese and English typography, fine-tuning. — Turbo: text-to-image in 3–4 steps, primarily photorealism. — Edit and Edit-Turbo: editing by text instruction. Scale: the main variants have 10B parameters; Base/Edit are declared for 1K, 1.5K and 2K, Turbo for 1K. Verdict: suitable for research and local integration, but not as a ready-made paid API or a production service without your own safeguards and validation.

## Development line

- **2026-06-18 — Boogu-Image public project resources were linked.** No separate official release was found for this date; the public entry points already led to the 0.1 family, code, weights and demo.

## What changed

2026-06-16: Boogu-Image-0.1-Base, -Edit and the four-step -Turbo were released. 2026-06-17: ComfyUI-Boogu appeared; later this path became legacy after native support in ComfyUI. 2026-06-18: no separate official release was found for this date; the public entry points already led to the 0.1 family, code, weights and demo. 2026-06-25: Turbo received hotfix-20260625 for artifacts across different aspect ratios and background artifacts, without new features. 2026-06-30: the four-step image-to-image variant Edit-Turbo was released. 2026-07-08: Edit-Turbo received a hotfix for quality degradation and weak object removal; revision 1K is recommended. 2026-07-16: the technical report Boogu-Image-0.1 was published. 2026-07-22: an online serving path via vLLM-Omni was added. 2026-07-23: an initial NPU backend appeared in the npu branch.

## How to use this

As of 2026-06-18, practitioners should use the linked project site, repository, Hugging Face organization, demos, and gallery as the initial entry points for evaluating Boogu-Image.

1. Choose Base for dense text, controllability and 2K; Turbo for fast photorealistic T2I; Edit or Edit-Turbo for editing an image by instruction.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/README.md>
2. Create a clean Python 3.10 environment with compatible PyTorch/CUDA, install the project dependencies, and download the needed checkpoint into the local models/ directory via the Hugging Face CLI.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/README.md>
3. For local T2I, set the same device in the environment variable and the CLI argument, then run inference.py with the path to Base or Turbo, an instruction and output_image_path.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/INFERENCE_GUIDE.md>
4. For editing, use an Edit-compatible checkpoint and pass the input image together with the text instruction; for a portable workflow, treat one reference as the current safe limit.
  — <https://raw.githubusercontent.com/vllm-project/vllm-omni/main/recipes/Boogu/Boogu-Image.md>
5. In ComfyUI, update the main installation, download the repackaged Comfy-Org files, and assemble a workflow from the standard Load Diffusion Model, Load CLIP with type boogu, Load VAE and TextEncodeBooguEdit nodes for editing.
  — <https://raw.githubusercontent.com/boogu-project/ComfyUI-Boogu/main/README.md>
6. For API serving, run vLLM-Omni with --omni on Base or Edit and check the response with a fixed seed; the documented start for Base is one A100/H100 with 40GB+ VRAM.
  — <https://raw.githubusercontent.com/vllm-project/vllm-omni/main/recipes/Boogu/Boogu-Image.md>

## Best practices

- Do not install the legacy ComfyUI-Boogu without a special reason: the current instructions recommend native ComfyUI nodes and repackaged models.
  — <https://raw.githubusercontent.com/boogu-project/ComfyUI-Boogu/main/README.md>
- For dense bilingual typography, start with Base at 2K; for photorealistic T2I, choose Turbo by default.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/README.md>
- For Edit-Turbo, use hotfix-1k-20260708 rather than the original checkpoint: the authors call 1K more stable.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/README.md>
- Start with the default pipeline: prompt tuning is marked as an optional research path and is less stable than a normal run.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/INFERENCE_GUIDE.md>
- Do not enable several offload modes at the same time; first achieve a stable run without cache acceleration, and disable torch.compile if you get black frames.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/INFERENCE_GUIDE.md>
- Do not use it in production without your own moderation, validation and compliance checks: the project explicitly limits the release to research use.
  — <https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/README.md>

## Superseded by this

- 2026-06-18: treating this date as the launch date is outdated — the official log dates Base, Edit and Turbo to 2026-06-16.
- 2026-06-25: the original Turbo should be replaced with revision hotfix-20260625 when there are problems with aspect-ratio and background artifacts.
- 2026-07-08: the original Edit-Turbo should be replaced with hotfix-1k-20260708; a 1.5K hotfix exists, but 1K is recommended as more stable.
- 2026-06-17: installing the legacy custom node ComfyUI-Boogu is no longer the recommended path; the native ComfyUI workflow is current.

## Still unknown

- The official README simultaneously publishes code and weights under Apache-2.0 and calls Boogu-Image-0.1 a research project rather than an official model release; the practical meaning of this wording for commercial use is not explained.
- The official landing page describes Boogu-Image-0.1-Pro as a fifth variant, but no separate checkpoint or dated Pro announcement was found in the verified Hugging Face model list.
- The documentation is inconsistent on the number of reference images: the early release note and the vLLM recipe fix one, while the general inference guide describes several paths; until a separate reproducible test, one reference is the safe portable limit.
- The primary documents were checked, but independent replication of the claimed arena and benchmark results was not performed.
- The data do not indicate two different projects under the name Boogu-Image: the links and current official surfaces lead to the same 0.1 family.

## Sources

| source | title | read |
|---|---|---|
| https://boogu.org/ | Boogu-Image-0.1 — official project page | 2026-09-05 |
| https://github.com/boogu-project/Boogu-Image | boogu-project/Boogu-Image | 2026-09-05 |
| https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/README.md | Boogu-Image README | 2026-09-05 |
| https://huggingface.co/Boogu | Boogu on Hugging Face | 2026-09-05 |
| https://huggingface.co/Boogu/Boogu-Image-0.1-Edit-Turbo/tree/hotfix-1k-20260708 | Boogu-Image-0.1-Edit-Turbo hotfix-1k-20260708 | 2026-09-05 |
| https://raw.githubusercontent.com/Boogu-Project/Boogu-Image/main/INFERENCE_GUIDE.md | Boogu Inference Guide | 2026-09-05 |
| https://raw.githubusercontent.com/boogu-project/ComfyUI-Boogu/main/README.md | ComfyUI-Boogu README | 2026-09-05 |
| https://raw.githubusercontent.com/vllm-project/vllm-omni/main/recipes/Boogu/Boogu-Image.md | vLLM-Omni Boogu-Image recipe | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:boogu-image`, thread `boogu-image-development`, 1 dated events 2026-06-18 → 2026-06-18.
- **Practical note:** As of 2026-06-18, practitioners should use the linked project site, repository, Hugging Face organization, demos, and gallery as the initial entry points for evaluating Boogu-Image.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
