---
title: XVerse — Public resources and demo
category: projects
date: 2025-11-12
tags: [project, public-resources-and-demo, xverse]
aliases: ["XVerse"]
---

# XVerse — Public resources and demo

**Development line:** `project:xverse` · thread `public-resources-and-demo`  
**Last event:** 2025-11-12 · 2 dated since 2025-06-30 · **Researched:** 2026-09-05 · confidence: high

## What it is

XVerse is an open implementation based on FLUX.1-dev for artists and developers who need controllable text-to-image generation with one or more references. Capabilities: separate identity control for subjects; control of pose, style and lighting; local Gradio and CLI; XVerseBench. Limit: the base mode requires 24 GB VRAM for two conditions, and the CPU-offload mode requires 16 GB for three, with a noticeable loss of speed. Verdict: applicable locally for multi-subject personalisation, but the published web demo currently shows a runtime error.

## Development line

- **2025-06-30 — XVerse public resources were linked.** The article was published on 2025-06-26, and the code was released on 2025-06-26; the model applies token-specific text-stream modulation in DiT. Addition to the event: the article names the exact preprint arXiv:2506.21416 and the ByteDance authors; XVerseBench includes 20 human identities, 74 objects, 45 animals and 300 test prompts (project page, without its own publication date).
- **2025-11-12 — XVerse Hugging Face Space was highlighted.** The repository dates the demo release to 2025-07-10. When checked on 2026-09-05, the Space returns a runtime error, so it cannot be considered an available working path.

## What changed

2025-06-30 — the public start of XVerse: the article was published on 2025-06-26, and the code was released on 2025-06-26; the model applies token-specific text-stream modulation in DiT. Addition to the event: the article names the exact preprint arXiv:2506.21416 and the ByteDance authors; XVerseBench includes 20 human identities, 74 objects, 45 animals and 300 test prompts (project page, without its own publication date). 2025-11-12 — the link led to the official Hugging Face Space, but this does not mark a new model release: the repository dates the demo release to 2025-07-10. When checked on 2026-09-05, the Space returns a runtime error, so it cannot be considered an available working path.

New standalone events: 2025-07-08 — low-VRAM inference added, with a declared launch on 24 GB VRAM; 2025-07-10 — Hugging Face Space released; 2025-07-18 — quantised diffusion models and group offload added, with a declared launch from 16 GB VRAM; 2025-09-19 — the work was accepted at NeurIPS 2025. All four dates are published in the changelog of the official repository.

## How to use this

From 2025-06-30, practitioners could locate XVerse's official project, code and model resources together; by 2025-11-12, they should also check the official Hugging Face Space as its public interactive entry point, while treating the Space's launch or change date as unverified.

1. Clone the repository, create a Python 3.10.16 environment, install the pinned PyTorch 2.6.0/CUDA 12.4, requirements, FlashAttention and httpx, then download the checkpoints and separately add model_ir_se50.pth.
  — <https://github.com/bytedance/XVerse>
2. Set the paths to Florence-2, SAM2, InsightFace, CLIP, FLUX.1-dev, DPG-VQA and DINO; start the local interface with the command python run_gradio.py.
  — <https://github.com/bytedance/XVerse>
3. For a reproducible run, pass the prompt, images, captions and idips flags to inference_single_sample.py; for several references, the counts of images, captions and idips must match.
  — <https://github.com/bytedance/XVerse>
4. When memory is short, enable use_low_vram or use_lower_vram; for quantised FLUX, use the documented bnb-nf4 or GGUF path and select the weights again.
  — <https://github.com/bytedance/XVerse>

## Best practices

- Include an exact description of each active reference in the main prompt, or use ENT1/ENT2: without it, generation fails with an error.
  — <https://github.com/bytedance/XVerse>
- Do not enable CPU offload without need: the documentation explicitly warns about a substantial drop in speed.
  — <https://github.com/bytedance/XVerse>
- After switching to quantised FLUX, select weight_id, weight_ip and LoRA scales again: quantisation may worsen the result.
  — <https://github.com/bytedance/XVerse>
- To evaluate changes, run the supplied XVerseBench script; it saves the results in results.
  — <https://github.com/bytedance/XVerse>

## Superseded by this

- 2025-07-08: the earlier requirement of the full mode with more memory was partly replaced by the low-VRAM mode on 24 GB for up to two conditions.
- 2025-07-18: the low-VRAM guidance of 2025-07-08 was extended with quantisation and group offload; the declared minimum became 16 GB VRAM for up to three conditions.
- 2026-09-05: the recommendation to use the official Space as the working path is obsolete until the service is restored: the page shows a runtime error; local launch remains the documented path.

## Still unknown

- The official README marks the ComfyUI implementation and the Benchmark Leaderboard as not yet released; a separate supported ComfyUI path cannot be confirmed.
- The Hugging Face Space in the supplied 2025-11-12 event has no dated changelog of its own, so it cannot be reliably established what changed on that day beyond the presence of a link to the demo.
- The name XVerse is also used by the unrelated organisation xverse for language models; this history concerns only ByteDance's XVerse for image generation.

## Sources

| source | title | read |
|---|---|---|
| https://bytedance.github.io/XVerse/ | XVerse: Consistent Multi-Subject Control of Identity and Semantic Attributes via DiT Modulation | 2026-09-05 |
| https://github.com/bytedance/XVerse | ByteDance/XVerse official implementation | 2026-09-05 |
| https://huggingface.co/ByteDance/XVerse/tree/main | ByteDance/XVerse model repository | 2026-09-05 |
| https://huggingface.co/spaces/ByteDance/XVerse | ByteDance XVerse Hugging Face Space | 2026-09-05 |
| https://arxiv.org/abs/2506.21416 | XVerse: Consistent Multi-Subject Control of Identity and Semantic Attributes via DiT Modulation | 2026-09-05 |
| https://raw.githubusercontent.com/bytedance/XVerse/main/README.md | XVerse README | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:xverse`, thread `public-resources-and-demo`, 2 dated events 2025-06-30 → 2025-11-12.
- **Practical note:** From 2025-06-30, practitioners could locate XVerse's official project, code, and model resources together; by 2025-11-12, they should also check the official Hugging Face Space as its public interactive entry point, while treating the Space's launch or change date as unverified.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
