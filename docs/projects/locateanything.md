---
title: LocateAnything — Model release
category: projects
date: 2026-05-29
tags: [locateanything, model-release, project]
aliases: ["LocateAnything"]
---

# LocateAnything — Model release

**Development line:** `project:locateanything` · thread `model-release`  
**Last event:** 2026-05-29 · 1 dated since 2026-05-29 · **Researched:** 2026-09-05 · confidence: high

## What it is

LocateAnything is an NVIDIA research 3B model from the Eagle family for visual grounding: object detection, referring-expression grounding, GUI grounding, OCR/text localization, layout grounding and pointing. It predicts a whole bounding box in parallel rather than coordinates one token at a time; 12.7 boxes/s on a single H100 in Hybrid Mode is claimed. Verdict: suitable for R&D and local integration of localization tasks, but the published weights have a non-commercial license.

## Development line

- **2026-05-29 — NVIDIA published LocateAnything resources and a LocateAnything-3B model page.** On 2026-05-29, NVIDIA's LocateAnything research page and the linked NVIDIA LocateAnything-3B Hugging Face model page were shared. This marks a public project-and-model availability step in LocateAnything's development history.

## What changed

2026-05-29 — LocateAnything became available as LocateAnything-3B; the primary materials specify that the publication of code, weights, demo, web page and report is dated 2026-05-26, not 29 May. The model combines MoonViT-SO-400M, Qwen2.5-3B-Instruct and an MLP projector; Parallel Box Decoding predicts x1,y1,x2,y2 as one block. Training data: 12M images, 138M+ queries and 785M boxes. 2026-06 — Eagle added batch inference on FlashAttention for A100/RTX 4090 and a LoRA script for visual-prompt fine-tuning; however, the base public checkpoint still does not support visual-prompt inference without fine-tuning.

## How to use this

From 2026-05-29, practitioners can assess LocateAnything through NVIDIA's public research resource and the linked LocateAnything-3B model page before choosing it for object-location workflows.

1. Clone NVlabs/Eagle, go to Embodied and install the package with the command pip install -e .
  — <https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md>
2. Load nvidia/LocateAnything-3B through LocateAnythingWorker, pass an RGB image, and call detect, ground_multi, detect_text, ground_gui or point.
  — <https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md>
3. Parse the response: box coordinates lie in the range 0–1000, so scale them to the width and height of the source image.
  — <https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md>
4. For batch processing, download the model repository and run batch_infer.py with --attn la_flash and a suitable batch size.
  — <https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md>

## Best practices

- For a normal run, use Hybrid Mode: Fast Mode applies by default, and problematic blocks are reprocessed in Slow Mode.
  — <https://research.nvidia.com/labs/lpr/locate-anything/>
- For a complete answer, set max_new_tokens=8192; the model card recommends Hybrid Mode as a trade-off between speed and accuracy.
  — <https://huggingface.co/nvidia/LocateAnything-3B>
- On A100 and other non-Hopper/Blackwell GPUs, use the la_flash batch runtime instead of dense SDPA; the published A100 example reduces peak reserved memory from 35.12 GB to 11.71 GB.
  — <https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md>
- Do not count on visual-prompt inference from the original nvidia/LocateAnything-3B: this task requires your own fine-tuning with the published code.
  — <https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Primary sources date the initial publication to 2026-05-26, whereas the event is recorded as 2026-05-29; the available materials do not explain the three-day gap.
- For the June Eagle updates, only the month is published, not exact days, so they cannot be reliably tied to individual daily events.
- No primary confirmation was found that the public weights received commercial permission; the model card still restricts them to academic and non-commercial research.

## Sources

| source | title | read |
|---|---|---|
| https://research.nvidia.com/labs/lpr/locate-anything/ | LocateAnything: Fast and High-Quality Vision-Language Grounding with Parallel Box Decoding | 2026-09-05 |
| https://huggingface.co/nvidia/LocateAnything-3B | nvidia/LocateAnything-3B model card | 2026-09-05 |
| https://github.com/NVlabs/EAGLE | NVlabs/Eagle repository | 2026-09-05 |
| https://github.com/NVlabs/EAGLE/blob/main/Embodied/README.md | LocateAnything implementation and usage guide | 2026-09-05 |
| https://arxiv.org/abs/2605.27365 | LocateAnything: Fast and High-Quality Vision-Language Grounding with Parallel Box Decoding | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:locateanything`, thread `model-release`, 1 dated events 2026-05-29 → 2026-05-29.
- **Practical note:** From 2026-05-29, practitioners can assess LocateAnything through NVIDIA's public research resource and the linked LocateAnything-3B model page before choosing it for object-location workflows.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
