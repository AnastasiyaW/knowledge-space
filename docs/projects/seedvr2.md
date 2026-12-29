---
title: SeedVR2
category: projects
date: 2026-07-30
tags: [project, seedvr, seedvr2, seedvr2-development-and-distribution]
aliases: ["SeedVR2"]
---

# SeedVR2

**Development line:** `project:seedvr2` · thread `seedvr2-development-and-distribution`  
**Last event:** 2026-07-30 · 3 dated since 2025-06-09 · **Researched:** 2026-09-04 · confidence: high

## What it is

SeedVR2 is the successor to SeedVR for prompt-free restoration of video and images: one-step upscaling, adaptive window attention, 3B and 7B models, and a third-party 1.44B distillation for less capable hardware. Limitation: the official launch targets a multi-process GPU inference scheme; the 1.4B variant supports only images and requires separate ComfyUI loader support. Verdict: for maximum accuracy, take the official 3B/7B; the 1.4B is a deliberate trade-off between speed and detail.

## Development line

- **2025-06-09 — SeedVR2 project page was linked.** On 2025-06-09, a link to the SeedVR2 project page was recorded. The dated link establishes a public reference point for the project, but does not itself establish a release, model availability, or implementation details.
- **2025-06-11 — SeedVR code and model repositories were linked.** On 2025-06-11, links to the ByteDance-Seed/SeedVR source repository and the SeedVR model repository on Hugging Face were recorded. This is an upstream distribution and reference event for the SeedVR2 line, although the supplied links alone do not prove the exact relationship between SeedVR and SeedVR2 or a release state on that date.
- **2026-07-30 — SeedVR2-1.4B ComfyUI package was linked.** On 2026-07-30, a Hugging Face repository named SeedVR2-1.4B and its ComfyUI directory were linked. This records a practical ComfyUI-oriented distribution path for the named model, although the dated links alone do not verify its provenance, completeness, or compatibility.

## What changed

2025-06-09 — SeedVR2 was presented as one-step adversarial diffusion video restoration; input sizes must be multiples of 32. 2025-06-11 — the official repository with launch code and the SeedVR2-3B/7B checkpoint models was created. 2026-07-30 — a third-party 1.44B six-layer distillation of SeedVR2-7B with ready ComfyUI integration for upscaling still images was published.

## How to use this

As of 2026-07-30, practitioners should treat SeedVR2 as a versioned deployment path: consult the official project and repository references first, then independently assess the linked 1.4B ComfyUI package before using it in a workflow.

1. For an official launch, clone the repository, create a Python 3.10 environment, and install the requirements, FlashAttention and a compatible Apex.
  — <https://github.com/ByteDance-Seed/SeedVR>
2. Download the official checkpoint, for example ByteDance-Seed/SeedVR2-3B, into the local ckpts/ folder via snapshot_download.
  — <https://github.com/ByteDance-Seed/SeedVR>
3. Run projects/inference_seedvr2_3b.py via torchrun, specifying the input folder, output resolution, seed and sequence-parallel degree; input sizes must be multiples of 32.
  — <https://github.com/ByteDance-Seed/SeedVR>
4. For the 1.4B variant in ComfyUI, put the ComfyUI checkpoint in models/diffusion_models, the VAE in models/vae, copy the support folder into custom_nodes, and restart ComfyUI.
  — <https://huggingface.co/lvladikov/SeedVR2-1.4B>
5. Load the ready-made workflow and start with 4×; use one step, CFG 1, Euler/simple and denoise 1.
  — <https://huggingface.co/lvladikov/SeedVR2-1.4B/blob/main/comfyui/seedvr2_1.4b_upscale_image.json>

## Best practices

- Do not use the 1.4B checkpoint in the standard SeedVR2 loader: its six blocks require an added architecture-detection branch.
  — <https://huggingface.co/lvladikov/SeedVR2-1.4B>
- For ComfyUI, take the checkpoint from the comfyui/ subfolder, not the root: it has the conditioning tensors the loader requires.
  — <https://huggingface.co/lvladikov/SeedVR2-1.4B>
- Start with 4×; 8× lowers quality. Do not raise VAE tile_size above 512; if memory runs short, reduce it to 256.
  — <https://huggingface.co/lvladikov/SeedVR2-1.4B/blob/main/comfyui/seedvr2_1.4b_upscale_image.json>
- Check results on light degradations and small resolutions: the official project warns about over-sharpened details and weak robustness to heavy degradations and large motion.
  — <https://github.com/ByteDance-Seed/SeedVR>

## Superseded by this

- Not confirmed: SeedVR (CVPR 2025) has not been declared outdated; the official repository keeps SeedVR and SeedVR2 as separate models.
- 2026-07-30: the 1.4B distillation does not replace the official 3B/7B in fidelity; it is intended for memory and latency constraints.

## Still unknown

- SeedVR2-1.4B is a third-party distillation by lvladikov, not an official ByteDance Seed checkpoint; its numerical measurements and comparisons are not an independent validation.
- In the historical link to ByteDance-Seed/SeedVR-Models, the current URL redirects to SeedVR2-3B, so the exact state of the original model tree on 2025-06-11 was not recovered from this page.
- The official documentation describes multi-GPU launch; practical support for single-GPU, offload and ComfyUI is developed in separate community implementations and is not confirmed by this official instruction.

## Sources

| source | title | read |
|---|---|---|
| https://iceclear.github.io/projects/seedvr2/ | SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training | 2026-09-05 |
| https://arxiv.org/abs/2506.05301 | SeedVR2: One-Step Video Restoration via Diffusion Adversarial Post-Training | 2026-09-05 |
| https://github.com/ByteDance-Seed/SeedVR | ByteDance-Seed/SeedVR — Repo for SeedVR2 and SeedVR | 2026-09-05 |
| https://huggingface.co/ByteDance-Seed/SeedVR-Models/tree/main | ByteDance-Seed/SeedVR2-3B model tree | 2026-09-05 |
| https://huggingface.co/lvladikov/SeedVR2-1.4B | lvladikov/SeedVR2-1.4B | 2026-09-05 |
| https://huggingface.co/lvladikov/SeedVR2-1.4B/tree/main/comfyui | SeedVR2-1.4B ComfyUI files | 2026-09-05 |
| https://huggingface.co/lvladikov/SeedVR2-1.4B/blob/main/comfyui/seedvr2_1.4b_upscale_image.json | SeedVR2-1.4B ComfyUI upscale workflow | 2026-09-05 |
| https://www.reddit.com/r/StableDiffusion/comments/1va0dxy/seedvr214b_a_6layer_distillation_of_seedvr27b/ | SeedVR2-1.4B — a 6-layer distillation of SeedVR2-7B | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:seedvr2`, thread `seedvr2-development-and-distribution`, 3 dated events 2025-06-09 → 2026-07-30.
- **Practical note:** As of 2026-07-30, practitioners should treat SeedVR2 as a versioned deployment path: consult the official project and repository references first, then independently assess the linked 1.4B ComfyUI package before using it in a workflow.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- authored-live-update:8c58cec247991662f3b16a987bbace4205f20ba435517274aa6d2da0aaa171bb -->
# SeedVR2 TensorRT Studio

VRGDG SeedVR2 TensorRT Studio is a Windows application around SeedVR2, not an official ByteDance release. Its public home is the [creator repository](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio). The GitHub Releases page had no release when checked, so install and updates come from the repository's `main` path. [Releases](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/releases)

The Studio uses a compatible SeedVR2 integration derived from NumZ's ComfyUI project. The creator says its own additions include TensorRT encoder handoff, latent capture, and a fast path that stops before VAE decoding. This is a wrapper and integration layer. [Third-party notices](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/blob/main/THIRD_PARTY_NOTICES.md)

## What the workflow adds

- A short preview before a full render.
- Original, restored, wipe comparison, and side-by-side views.
- Local TensorRT VAE decoding on supported NVIDIA RTX hardware.
- Per-job output folders with media, manifests, and logs.
- Resumable chunks for one long video.

The intended order is simple: load one clip, choose the target, render a representative preview, use the wipe or side-by-side view, and inspect faces, freckles, moles, and other permanent marks before the full render. [Workflow](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/blob/main/README.md)

The TensorRT path exposes temporal batches 5 and 21. Those are frame-group choices inside one render. They do not prove that the Studio has a multi-file batch queue. An open 2 September issue requested processing several files one after another, so call multi-file batching unverified for now. [Issues](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/issues)

## Installation boundary

The packaged setup targets Windows 11, a current NVIDIA RTX driver, and at least 35 GB of free space. It builds TensorRT engine plans locally for the installed GPU and TensorRT runtime. Do not copy TensorRT plan files from another GPU or runtime. [Installation guide](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/blob/main/docs/INSTALLATION.md)

If TensorRT decoding fails after the restoration pass, the Studio says it can retry saved latents with its Stable decoder. That avoids repeating restoration, but it is a fallback path, not evidence of the same speed or output as the accelerated decode. [Workflow](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/blob/main/README.md)

## Chunking needs an output check

The documentation offers automatic chunk choice or manual chunks from 30 seconds to 30 minutes. Completed chunks are meant to survive an interruption, and retry resumes at the first unfinished section.

That recovery behavior does not prove that the assembled file is usable. An open issue describes a 60-second input split into two chunks: both chunk files played, while the assembled video froze halfway through. The reporter says this was before file-size fixes and did not know whether the fix was related. Treat the fault as unresolved for current `main`. Our delivery caution is to check the final duration, audio duration, every join, and a full decode. [Issue #30](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/issues/30)

## The RTX 5090 example

The creator reports one run: an 8-second 360p clip to 2K in about 8 minutes on an RTX 5090 with 7B Sharp FP16. Treat it as one published scenario, not a benchmark. The source does not give enough detail about frame rate, temporal batch, driver, TensorRT version, source degradation, or output validation to predict another job. [README](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/blob/main/README.md)

There are early setup risks too. One issue records CUDA ONNX-export OOM while allocating 38,050,725,888 bytes on a GPU with 25,756,696,576 bytes total memory, then a CPU-export fallback. A Reddit commenter also reports flicker after adding extra filters. Both are reports from named configurations or users, not a universal limit or preset. [Issue #26](https://github.com/vrgamegirl19/VRGDG-SeedVR2-TensorRT-Studio/issues/26) · [Community report](https://www.reddit.com/r/comfyui_elite/comments/1w6muu7/seedvr2_video_upscaler_suite_github_linked_in_post/)

## Still unknown

No packaged Studio release was found. No independent Studio benchmark or verified multi-file queue was found. The Simplified-Chinese evidence is still incomplete: the bounded research found only directory and aggregation pages, not a creator-maintained Chinese document or reproducible Chinese operating report.


<!-- Retained base: 10a1a74b58eb65fd5b18c6a04e3d1b0dcadb09ea; article blob: 19e5cf206339f2bebe4cc872fb877cca05957b85 -->
