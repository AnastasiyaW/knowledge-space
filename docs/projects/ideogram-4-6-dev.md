---
title: "Ideogram"
category: "projects"
date: 2026-12-10
tags: ["ideogram", "ideogram-4-6-dev", "ideogram_3_0", "model-and-product-releases", "project"]
aliases: ["Ideogram"]
---

# Ideogram

Ideogram 4.6 Dev is an open-weights text-to-image and image-editing model for people who run it locally on their own GPU.

**Development line:** project:ideogram-4-6-dev · thread model-and-product-releases  
**Last event:** 2026-12-10 · 5 dated since 2024-03-01 · **Researched:** 2026-12-18 · confidence: medium

## What it is

Ideogram 4.6 Dev is a 9.3B-parameter open-weights Diffusion Transformer (DiT) model. It is built for people who want local text-to-image generation and multi-turn image editing, without closed cloud APIs.

- Generates images up to 4K resolution in 12 steps, without Classifier-Free Guidance (CFG).
- Edits images in multiple steps, by element, and with multiple references. A snapback and reference-latent mechanism keeps untouched pixels intact.
- Renders multi-language typography, complex text layouts, and hex-specified color palettes. It uses a Qwen3-VL-8B text encoder and Magic Prompt expansion.
- Ships in bf16, and in quantized INT8, FP8, and NF4 single-file builds for ComfyUI.

Full bf16 needs roughly 80 GB of VRAM. Quantized single-file weights (9 GB to 18 GB) run on a 24 GB VRAM GPU. Built-in safety filters are baked into the weights.

The Ideogram 4.6 Non-Commercial License limits commercial use to entities under $1M USD in annual revenue. It also bars public API hosting without an enterprise agreement.

It is viable on a single 24 GB GPU for local typography and iterative edits, provided the revenue cap and the non-deterministic Magic Prompt expansion fit the workflow.

## Development line

- **2024-03-01 — Ideogram announced Ideogram 1.0.** On 2024-03-01, Ideogram published its Ideogram 1.0 announcement. The dated source names a product version. It gives no further detail on what that version can do.
- **2025-03-26 — Ideogram announced Ideogram 3.0.** On 2025-03-26, Ideogram published its Ideogram 3.0 announcement and linked its image-generation product and iOS app. The dated sources name a version milestone. They give no further technical detail.
- **2025-07-31 — Ideogram published its Character feature page.** On 2025-07-31, a dated Ideogram source linked to its Character page, which puts Character in the product line. The link alone does not show what the feature does, its rollout status, or its availability.
- **2026-12-10 — Ideogram 4.6 Dev open weights released.** Ideogram released open weights for Ideogram 4.6 Dev, a 9.3B-parameter DiT model with a Qwen3-VL-8B-Instruct text encoder. It runs 12 steps without CFG. It supports element-level and multi-step editing, and multiple references up to 20,480 tokens. It generates up to 4K, with aspect ratios up to 6:1. Quantized builds are provided: bf16 at 38 GB, fp8 at 21 GB, and nf4 at 14 GB. The post also cites API pricing.
- **2026-12-10 — Ideogram 4.6 Dev open weights released.** Ideogram released version 4.6 Dev open weights and skipped 4.5. It is a distilled model with 9.3B parameters. The release includes a text encoder, a VAE, and a magic-prompt model. It comes in bf16 (38 GB), fp8 (21 GB), and nf4 (14 GB) quantizations for local use on a 24 GB GPU. It adds multi-reference and sequential editing. It also ships ComfyUI nodes with a 12-step V4_6_TURBO_12 mode.
- **2026-12-10 — Other sources, same date.**
  - Hugging Face documentation says the weights are gated. Access needs an account login and license acceptance. The weights fall under the Ideogram 4.6 Non-Commercial License. That license allows personal use, and commercial use below $1M USD in annual revenue. It bars public API or commercial service hosting without an enterprise agreement. The documentation also specifies a 12-step CFG-free Euler flow-matching sampler, Flux2 VAE reuse, reference attention paths, and safety filters baked into the weights. (2026-12-10) — [Hugging Face model page](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
  - The model documentation describes a snapback and reference-latent mechanism for targeted editing. It preserves untouched areas such as skin, hair, and background. It also covers multi-language typography and hex-code color palette control. (2026-12-10) — [Ideogram model page](https://ideogram.ai/models/4.6-dev)
  - The official GitHub repository, ideogram-oss/ideogram4.6, goes with the Hugging Face weights. It supports quantized builds sized for 24 GB VRAM consumer GPUs. (2026-12-10) — [GitHub repository](https://github.com/ideogram-oss/ideogram4.6)
  - Hugging Face model terms say the weights are gated under the Ideogram 4.6 Non-Commercial License. Commercial use is limited to under $1M USD in annual revenue. Public API hosting needs an enterprise agreement. The Qwen3-VL-8B Magic Prompt integration works with Flux2 VAE compatibility and a 12-step CFG-free Euler flow-matching layout. (2026-12-10) — [Hugging Face model page](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
  - Targeted multi-turn editing uses a snapback and reference-latent design. Unedited areas stay the same across sequential changes, so the full image is not regenerated. (2026-12-10) — [Ideogram model page](https://ideogram.ai/models/4.6-dev)

## What changed

Ideogram skipped version 4.5. It released Ideogram 4.6 dev as a distilled 9.3B open-weights model. The model ships with its Qwen3-VL-8B-Instruct text encoder, VAE, and Magic Prompt component, in bf16, fp8, and nf4 quantizations.

Distribution grew. It started on the core Hugging Face and GitHub repositories and early third-party ComfyUI custom nodes. It now includes single-file ComfyUI weights and native ComfyUI core integration. That integration reuses the existing Qwen3-VL, Flux2 VAE, and flow-matching sampler paths.

## How to use this

1. Log in to Hugging Face and accept the gated Ideogram 4.6 Non-Commercial License terms on the model repository before you download.
   — [Hugging Face model page](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
2. Download either the full bf16 weights (for ~80 GB VRAM), or the single-file INT8, FP8, or NF4 quantized weights (9 GB to 18 GB for 24 GB VRAM GPUs), from the ComfyUI-formatted repository.
   — [Hugging Face Comfy repository](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)
3. Follow the code and setup instructions in the official repository. Update ComfyUI to use native support, which reuses the Qwen3-VL text loader, Flux2 VAE, BasicGuider, and SamplerCustomAdvanced nodes.
   — [GitHub repository](https://github.com/ideogram-oss/ideogram4.6)
4. Set 12-step CFG-free Euler flow-matching sampling. Give short natural-language prompts for generation or targeted edits. Magic Prompt expands them internally through Qwen3-VL-8B.
   — [Hugging Face model page](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)

## Best practices

- Use single-file INT8, FP8, or NF4 quantized weights (9 GB to 18 GB) on 24 GB VRAM consumer GPUs such as the RTX 3090 or RTX 4090. Keep full bf16 for ~80 GB VRAM hardware.
  — [Hugging Face Comfy repository](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy)
- Run 12 sampling steps without Classifier-Free Guidance, using an Euler flow-matching sampler setup.
  — [Hugging Face model page](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)
- Write targeted edits in natural language. That triggers the snapback and reference-latent mechanism, which keeps unedited skin, hair, and background pixels intact. When you need deterministic seed reproducibility, manage the Qwen3-VL Magic Prompt expansion.
  — [Ideogram model page](https://ideogram.ai/models/4.6-dev)
- Check revenue eligibility under the Ideogram 4.6 Non-Commercial License (under $1M USD in annual revenue). Get an enterprise agreement before you host the model as a public API or commercial service.
  — [Hugging Face model page](https://huggingface.co/ideogram-ai/Ideogram-4.6-dev)

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The project URLs https://www.benchmark.ai/multi-step-image-edit and https://github.com/Silmas-Labs/ComfyUI-Ideogram46 did not come up in web search, and they could not be inspected directly. So the benchmark claims (such as multi-step edit rankings), the API pricing figures, the 20,480-token reference limit, the 6:1 aspect ratio limit, and the V4_6_TURBO_12 node name are not independently verified from the fetched search summaries.
- The exact file-by-file contents of ideogram-oss/ideogram4.6, and the exact byte size of each quantized file in ideogram-ai/Ideogram-4.6-dev-Comfy, were not read directly under tool constraints.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/ideogram-ai/Ideogram-4.6-dev | ideogram-ai/Ideogram-4.6-dev · Hugging Face | 2026-12-18 |
| https://huggingface.co/ideogram-ai/Ideogram-4.6-dev-Comfy | ideogram-ai/Ideogram-4.6-dev-Comfy · Hugging Face | 2026-12-18 |
| https://github.com/ideogram-oss/ideogram4.6 | ideogram-oss/ideogram4.6 · GitHub | 2026-12-18 |
| https://ideogram.ai/models/4.6-dev | Ideogram 4.6 dev | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:ideogram-4-6-dev, thread model-and-product-releases, 5 dated events from 2024-03-01 to 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
