---
title: "Xiaomi Lens-0: xiaomi-lens-0-release — Xiaomi Lens 0 Release"
category: "projects"
date: 2026-12-01
tags: ["project", "xiaomi-lens-0", "xiaomi-lens-0-release"]
aliases: ["Xiaomi Lens-0: xiaomi-lens-0-release"]
---

# Xiaomi Lens-0 — Xiaomi Lens 0 Release

Xiaomi Lens-0 is a 4B multimodal model for developers who need text answers tied to image regions.

**Development line:** project:xiaomi-lens-0 · thread xiaomi-lens-0-release  
**Last event:** 2026-12-01 · 9 dated since 2026-10-16 · **Researched:** 2026-12-02 · confidence: medium

## What it is

Xiaomi Lens-0 is built on Qwen3.5-4B. It handles referring comprehension, pixel masks, multi-instance grounding, reasoning segmentation, embodied referring, and fine-grained perception.

Inference requires a CUDA GPU with bfloat16 and FlashAttention-2 support. The package combines language generation and mask decoding instead of using a separate segmentation encoder.

## Development line

- **2026-10-16 — Technical report published.** The Xiaomi-Lens-0 Technical Report appeared on arXiv. It documents the shared-backbone mask-decoding approach and the reported benchmark methodology.
- **2026-10-19 — Model weights and LensBench released.** Model weights and the LensBench benchmark dataset became publicly available on Hugging Face.
- **2026-10-20 — Online demonstration released.** An online demonstration became available on Hugging Face Spaces.
- **2026-10-22 — Training code released.** Training code for both stages, launch scripts, and example data became open source.
- **2026-11-28 — Fine-tuning guidance added.** The project added guidance for full-parameter and LoRA fine-tuning of the released checkpoint.
- **2026-12-01 — Xiaomi releases Lens-0 open-weights multimodal model.** Xiaomi released Lens-0, a 4-billion-parameter multimodal model that can locate recognized objects in images down to the pixel. It includes open weights and source code and is available on Hugging Face.
- **2026-12-01 — Xiaomi releases open-weight Lens-0 multimodal model.** Xiaomi released Lens-0, a 4-billion-parameter multimodal model that localizes objects in images down to the pixel. Its open weights and source code are available on Hugging Face.
- **2026-12-01 — Xiaomi releases open multimodal model Lens-0 with pixel-level masking.** Xiaomi Lens-0 is an open 4B multimodal model built on Qwen3.5-4B with a lightweight mask decoder. It can ground and segment objects during reasoning. Model and code links were listed on Hugging Face and GitHub.
- **2026-12-01 — Xiaomi releases open 4B multimodal model Xiaomi Lens-0.** Xiaomi published Xiaomi Lens-0, an open multimodal model with 4B parameters built on Qwen3.5-4B with a lightweight mask decoder. It supports pixel-level masking during reasoning, referring segmentation, and region-grounded answers. Model, code, and demo links were shared.
- **2026-12-01 — other reporting on this date.**
  - The first-party repository records a staged public release: weights and LensBench were available on 2026-10-19, and training code followed on 2026-10-22. The release therefore covers more than a model announcement, but code availability did not arrive in the same dated step as the weights. — <https://github.com/xiaomi-research/xiaomi-lens-0>

## What changed

2026-10-16 — the technical report described a 4B Qwen3.5-based architecture that decodes region masks from shared visual representations. 2026-10-19 — model weights and the LensBench dataset became available on Hugging Face. 2026-10-20 — an online demonstration became available on Hugging Face Spaces. 2026-10-22 — training code, launch scripts, and example data were opened. 2026-11-28 — the project added full-parameter and LoRA fine-tuning guidance for the released checkpoint.

## How to use this

1. Clone the inference repository, install its requirements and editable package, then load the Hugging Face checkpoint.  
   — <https://github.com/xiaomi-research/xiaomi-lens-0>
2. Run infer.py with an image and a grounding instruction. Request boxes and masks when region output is needed.  
   — <https://github.com/xiaomi-research/xiaomi-lens-0>
3. Inspect the saved overlay or per-mask output before integrating predicted regions into a downstream workflow.  
   — <https://github.com/xiaomi-research/xiaomi-lens-0>
4. For serving, start separate vLLM text-generation and mask-decoding processes. Query both through the supplied client.  
   — <https://github.com/xiaomi-research/xiaomi-lens-0>

## Best practices

- Provision CUDA hardware with bfloat16 and FlashAttention-2 support before attempting inference.  
  — <https://huggingface.co/xiaomi-research/xiaomi-lens-0>
- Keep the same MAX\_PIXELS value on both vLLM services. Run the client on the same machine because it passes an image path to the mask service.  
  — <https://github.com/xiaomi-research/xiaomi-lens-0>
- Validate final-answer masks separately from masks emitted during reasoning. The supplied inference path excludes masks inside think blocks from its final overlay.  
  — <https://huggingface.co/xiaomi-research/xiaomi-lens-0>
- Use a fresh output directory for each fine-tuning experiment. Retain the recorded base-model revision when resuming or merging adapters.  
  — <https://github.com/xiaomi-research/xiaomi-lens-0>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The first-party project timeline dates weights to 2026-10-19 and code to 2026-10-22. Chinese reporting dates a public open-source announcement to 2026-11-30, while the reviewed material is dated 2026-12-01. Public sources do not explain the difference.
- No independent practitioner evaluation or issue discussion with a dated, substantive deployment finding was verified.
- The reported benchmark results are project and paper claims. No independent reproduction was located.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/xiaomi-research/xiaomi-lens-0 | xiaomi-research/xiaomi-lens-0 | 2026-12-02 |
| https://huggingface.co/xiaomi-research/xiaomi-lens-0 | xiaomi-research/xiaomi-lens-0 model card | 2026-12-02 |
| https://arxiv.org/abs/2610.23279 | Xiaomi-Lens-0 Technical Report | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:xiaomi-lens-0, thread xiaomi-lens-0-release, 9 dated events 2026-10-16 → 2026-12-01.
- **Confidence:** medium.
