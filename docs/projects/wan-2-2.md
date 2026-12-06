---
title: WAN 2.2 — WAN
category: projects
date: 2025-07-28
tags: [project, wan, wan-2-2]
aliases: ["WAN 2.2"]
---

# WAN 2.2 — WAN

**Development line:** `project:wan-2-2` · thread `wan`  
**Last event:** 2025-07-28 · 2 dated since 2025-07-28 · **Researched:** 2026-09-05 · confidence: medium

## What it is

WAN 2.2 is a line of open video-diffusion models for developers and creators: text-to-video, image-to-video, text-image-to-video, speech-to-video and character animation. Limit: TI2V-5B is stated for 720p at 24 fps; T2V-A14B in the official single-GPU example requires at least 80 GB VRAM. Verdict: for 720p on limited hardware, it is more practical to start with TI2V-5B, and to choose A14B for T2V/I2V when you have access to substantially more VRAM.

## Development line

- **2025-07-28 — Official WAN social post recorded.** T2V-A14B, I2V-A14B and TI2V-5B; on the same day, integrations appeared in ComfyUI, Diffusers and Space for TI2V-5B. Addition to the event: A14B is a two-expert MoE series with 27B total and about 14B active parameters per step; TI2V-5B combines T2V and I2V through a VAE with 16×16×4 compression.
- **2025-07-28 — WAN model collection reference recorded.** T2V-A14B, I2V-A14B and TI2V-5B; on the same day, integrations appeared in ComfyUI, Diffusers and Space for TI2V-5B. Addition to the event: A14B is a two-expert MoE series with 27B total and about 14B active parameters per step; TI2V-5B combines T2V and I2V through a VAE with 16×16×4 compression.

## What changed

2025-07-28 — the WAN 2.2 inference code and weights were published: T2V-A14B, I2V-A14B and TI2V-5B; on the same day, integrations appeared in ComfyUI, Diffusers and Space for TI2V-5B. Addition to the event: A14B is a two-expert MoE series with 27B total and about 14B active parameters per step; TI2V-5B combines T2V and I2V through a VAE with 16×16×4 compression. 2025-08-26 — Wan2.2-S2V-14B was added: video generation from an image and audio, with weights, code and a technical report. 2025-09-05 — support for CosyVoice speech synthesis was added for speech-to-video. 2025-09-19 — Wan2.2-Animate-14B was added for animation and character replacement by motion and expression. 2025-11-13 — Wan2.2-Animate-14B was integrated into Diffusers. The new steps extend the family; they are not refinements of the 2025-07-28 event.

## How to use this

As of 2025-07-28, practitioners should consult the official Wan-AI Hugging Face model collection and the linked official WAN update when locating WAN 2.2 artifacts; the available dated links alone do not establish a specific model, capability, or workflow change.

1. Clone the official repository, install the dependencies with PyTorch 2.4 or newer, and download the required checkpoint through the Hugging Face CLI.
  — <https://github.com/Wan-Video/Wan2.2>
2. For text-to-video choose Wan2.2-T2V-A14B; for image-to-video, I2V-A14B; for mixed T2V/I2V at 720p, TI2V-5B.
  — <https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B>
3. Run generate.py with the matching --task, --ckpt_dir, size and prompt; for multi-GPU use the documented torchrun launch with FSDP and Ulysses.
  — <https://github.com/Wan-Video/Wan2.2>

## Best practices

- Start with a basic run without prompt extension, then add extension only when needed; the official project supports DashScope and local Qwen.
  — <https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B>
- When memory is short, enable --offload_model True, --convert_model_dtype and, if needed, --t5_cpu; these are the officially recommended measures against OOM.
  — <https://github.com/Wan-Video/Wan2.2>
- For speech-to-video, install the additional requirements_s2v.txt; do not assume that the base requirements.txt contains CosyVoice.
  — <https://github.com/Wan-Video/Wan2.2>

## Superseded by this

- 2025-07-28 — treating Wan 2.1 as the current open base line of Wan is obsolete for T2V, I2V and TI2V tasks: WAN 2.2 replaced it as the next published main line.
- 2025-11-13 — the earlier recommendation to use Wan2.2-Animate-14B only through custom code is obsolete for Diffusers users: an officially recorded integration now exists.

## Still unknown

- The body of the X post was unavailable at the time of checking, so it cannot reliably be credited with a narrower claim than the date and URL of the original event.
- The Hugging Face page listing the models reflects the organization's current state, but does not give the original publication date of each checkpoint.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Wan-Video/Wan2.2 | Wan-Video/Wan2.2 — official repository and usage guide | 2026-09-05 |
| https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B | Wan-AI/Wan2.2-T2V-A14B — official model card | 2026-09-05 |
| https://huggingface.co/Wan-AI/models | Wan-AI — Hugging Face model collection | 2026-09-05 |
| https://x.com/Alibaba_Wan/status/1949332715071037862 | Alibaba Wan X post linked to the 2025-07-28 event | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:wan-2-2`, thread `wan`, 2 dated events 2025-07-28 → 2025-07-28.
- **Practical note:** As of 2025-07-28, practitioners should consult the official Wan-AI Hugging Face model collection and the linked official WAN update when locating WAN 2.2 artifacts; the available dated links alone do not establish a specific model, capability, or workflow change.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
