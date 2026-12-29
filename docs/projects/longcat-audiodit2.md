---
title: "LongCat"
category: "projects"
date: 2026-12-12
tags: ["longcat", "longcat-2-0", "longcat-audiodit2", "project"]
aliases: ["LongCat"]
---

# LongCat

LongCat-AudioDiT2 is an MIT-licensed Chinese and English text-to-speech model family for local TTS, voice cloning and LoRA training.

**Development line:** project:longcat-audiodit2 · thread longcat-2-0  
**Last event:** 2026-12-12 · 4 dated since 2026-06-30 · **Researched:** 2026-12-18 · confidence: high

## What it is

LongCat-AudioDiT2 is an MIT-licensed Chinese and English diffusion TTS family. It is for teams that need local text-to-speech, reference-audio voice cloning and LoRA adaptation.

It ships two models. One is a 3.5B non-autoregressive model. The other is a 2.5B block-autoregressive model. Both come with 16-step quality-oriented and 2-step distilled checkpoints.

Output is mono 24 kHz audio.

The practical choice is between the 16-step NFT checkpoint and the faster 2-step DMDR checkpoint, rather than a hosted speech API.

## Development line

- **2026-06-30 — LongCat made LongCat 2.0 publicly discoverable.** On 2026-06-30, LongCat linked a versioned LongCat 2.0 page next to its source repository and model-hosting page. This was a real development step. The version can now be found in documentation, code and model distribution.
- **2026-12-10 — LongCat update.** The technical paper was posted. It covers a unified post-training framework for AR and NAR diffusion TTS. That includes block-wise flow matching for the AR variant and LoRA-based post-training.
- **2026-12-12 — Meituan releases open LongCat-AudioDiT2 text-to-speech models.** Meituan published the open LongCat-AudioDiT2 models in two versions: a 2.5B block-autoregressive model and a 3.5B non-autoregressive model. Distillation and reinforcement learning give a claimed 7-20x speedup. Each checkpoint has 2-step and 16-step modes. The models support English and Chinese. They are released under the MIT license, with LoRA training code.
- **2026-12-12 — Meituan releases open LongCat-AudioDiT2 speech synthesis models.** Meituan published the open LongCat-AudioDiT2 TTS models in two versions: 2.5B block-autoregressive and 3.5B non-autoregressive. Distillation and reinforcement learning give a claimed 7-20x speedup. The release is MIT-licensed and supports English and Chinese. It includes LoRA training code.
- **2026-12-12 — more on this date.**
  - The release includes Hugging Face-compatible weights, one unified inference API, and PEFT LoRA post-training code. It extends the earlier LongCat-AudioDiT line with a block-autoregressive variant. (undated) — <https://github.com/meituan-longcat/LongCat-AudioDiT2>
  - The NAR 3.5B checkpoint has two complete subfolders you can select. nft runs 16 denoising steps with APG. dmdr runs 2 denoising steps for faster inference. (undated) — <https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B>

## What changed

On 2026-12-12, LongCat-AudioDiT2 made two open-weight TTS variants available: LongCat-AudioDiT2-NAR-3.5B and LongCat-AudioDiT2-AR-2.5B. Inference and PEFT LoRA training code came with them.

## How to use this

1. Install the repository with Python 3.10 or newer, from the directory that contains pyproject.toml and configs/.
  — <https://github.com/meituan-longcat/LongCat-AudioDiT2>
2. Choose the NAR 3.5B or AR 2.5B model. Select nft for the 16-step checkpoint or dmdr for the 2-step checkpoint.
  — <https://github.com/meituan-longcat/LongCat-AudioDiT2>
3. Run `longcat-audiodit infer` with text and an output WAV path. Add prompt audio and its transcript to clone a voice.
  — <https://github.com/meituan-longcat/LongCat-AudioDiT2>
4. To adapt the model, install the train extra. Then use the shared training entry point with a mode-specific NAR or AR preset.
  — <https://github.com/meituan-longcat/LongCat-AudioDiT2>

## Best practices

- Use nft when quality comes first. Use dmdr when fewer steps matter more. These are separate complete checkpoints, not flags you switch on one weight directory.
  — <https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B>
- For voice cloning, give both reference audio and its matching transcript. For text-only synthesis, leave both prompt fields empty in batch metadata.
  — <https://github.com/meituan-longcat/LongCat-AudioDiT2>
- Use a new output path for each training run. Resume with --resume so optimizer state, EMA and the training step are restored.
  — <https://github.com/meituan-longcat/LongCat-AudioDiT2>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public sources document local weights and code. They do not establish an official hosted inference service or an independent production-quality evaluation.
- The Hugging Face Space we were given could not be opened with our research tools. Its current demo behavior is not verified.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/meituan-longcat/LongCat-AudioDiT2 | GitHub - meituan-longcat/LongCat-AudioDiT2 | 2026-12-13 |
| https://huggingface.co/meituan-longcat/LongCat-AudioDiT2-NAR-3.5B | meituan-longcat/LongCat-AudioDiT2-NAR-3.5B · Hugging Face | 2026-12-13 |
| https://arxiv.org/abs/2612.16022 | LongCat-AudioDiT2: Unified Post-Training for Autoregressive and Non-Autoregressive Diffusion TTS | 2026-12-13 |

## Agent brief {#agent-brief}

- **Subject:** project:longcat-audiodit2, thread longcat-2-0, 4 dated events from 2026-06-30 to 2026-12-12.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. For what is obsolete, the dated supersedes above decide.
