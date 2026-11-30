---
title: "Selective Image Analogy (SIA): selective-image-analogy-release — Selective Image Analogy Release"
category: "projects"
date: 2026-11-29
tags: ["project", "selective-image-analogy", "selective-image-analogy-release"]
aliases: ["Selective Image Analogy (SIA): selective-image-analogy-release"]
---

# Selective Image Analogy \(SIA\): selective-image-analogy-release — Selective Image Analogy Release

Selective Image Analogy is an open image-editing research implementation for practitioners who want to transfer selected changes between image pairs.

**Development line:** project:selective-image-analogy · thread selective-image-analogy-release  
**Last event:** 2026-11-29 · 3 dated since 2026-11-25 · **Researched:** 2026-11-30 · confidence: high

## What it is

Selective Image Analogy transfers a selected subset of changes from a before/after pair to a target image. It uses AnaLoRA, token-gated ExLoRA and concept-suppression vectors. The released weights support English edit descriptions with two to four edits, but excluded edits may leak and retained edits may apply weakly. Use it for non-commercial research and evaluate each output.

## Development line

- **2026-11-25 — Selective Image Analogy \(SIA\): selective-image-analogy-release update.** The SIA paper was posted to arXiv. It defines selective image analogy and reports its multi-edit dataset and masked suppression method.
- **2026-11-29 — Selective Image Analogy adds per-edit toggling for image analogy transfer.** Presented at SIGGRAPH Asia 2026, it lets users choose which edits from a before/after image pair to transfer to another image. A word-based mask weakens extraneous edit words in the text embedding, and an adapter directs the work only to selected edits. The code is released under MIT with a demo that has per-edit switches.
- **2026-11-29 — Selective Image Analogy releases per-edit toggling at SIGGRAPH Asia 2026.** It lets users transfer only chosen edits from a before-and-after image pair instead of the whole pair. It uses a word-based mask to weaken irrelevant edit words and an adapter to direct work to selected edits. The code is released under MIT with a demo that includes toggles.
- **2026-11-29 — other reporting on this date.**
  - The implementation supports two released backbones, FLUX.2-Klein and Qwen-Image-2.1. Its supplied dataset and inference workflow target demonstrations with two, three or four simultaneous edits. — <https://github.com/alimohammadiamirhossein/selective-image-analogy>
  - The public paper describes the selection mechanism precisely. During denoising, a token-gated LoRA handles suppressed edit tokens, while a concept-suppression vector works in the text embedding. Its publication predates the release record and does not establish a separate same-day announcement. **2026-11-25** — <https://arxiv.org/abs/2611.33894>

## What changed

Selective Image Analogy now has public code, weights and a demo for selective multi-edit image analogy on FLUX.2-Klein and Qwen-Image-2.1 backbones.

## How to use this

1. Choose one backbone. Create its separate virtual environment, install the matching requirements, and install the package from the repository root. — [Repository](https://github.com/alimohammadiamirhossein/selective-image-analogy)
2. Download the matching released ExLoRA checkpoint. For FLUX.2-Klein, accept the gated base-model license and authenticate with Hugging Face before first use. — [Repository](https://github.com/alimohammadiamirhossein/selective-image-analogy)
3. Run `scripts/infer.py` with source image A, edited source A-prime, target image B, and ordered text descriptions of the edits. Inspect the generated suppression-subset grid. — [Repository](https://github.com/alimohammadiamirhossein/selective-image-analogy)

## Best practices

- Keep a separate environment per backbone because their diffusers and transformers requirements differ. — [Repository](https://github.com/alimohammadiamirhossein/selective-image-analogy)
- For FLUX.2-Klein, use 3:4 portrait inputs where possible. The released workflow resizes inputs to 384x512 without preserving aspect ratio. — [Repository](https://github.com/alimohammadiamirhossein/selective-image-analogy)
- Check outputs for excluded-edit leakage and weak retained edits. The weight card lists both as known limitations and limits the release to non-commercial research use. — [SIA weights](https://huggingface.co/selective-image-analogy/SIA-weights)

## Superseded by this

- Treating every before/after pair as an all-or-nothing transformation is no longer the applicable SIA workflow. Its method selects a subset of the demonstrated edits. — <https://arxiv.org/abs/2611.33894>

## Still unknown

- No accessible public source distinguishes the two same-day intake references as separate announcements.
- No practitioner discussion or independent user report about SIA was located in the reviewed community surfaces.
- The repository does not state a page publication date, so its release details cannot be independently dated to the reviewed same-day records.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/alimohammadiamirhossein/selective-image-analogy | alimohammadiamirhossein/selective-image-analogy | 2026-11-30 |
| https://arxiv.org/abs/2611.33894 | SIA: Selective Image Analogy | 2026-11-30 |
| https://huggingface.co/selective-image-analogy/SIA-weights | SIA weights | 2026-11-30 |
| https://selective-image-analogy.github.io/ | SIA: Selective Image Analogy · SIGGRAPH Asia 2026 | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:selective-image-analogy, thread selective-image-analogy-release, 3 dated events 2026-11-25 → 2026-11-29.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. The dated superseded entries above determine what is obsolete.