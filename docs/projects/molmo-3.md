---
title: "Molmo 3: molmo-vision-language-models — Molmo Vision Language Models"
category: "projects"
date: 2026-12-03
tags: ["molmo-3", "molmo-vision-language-models", "project"]
aliases: ["Molmo 3: molmo-vision-language-models"]
---

# Molmo 3: molmo-vision-language-models — Molmo Vision Language Models

Molmo 3 is an open vision-language model family from Ai2 for visual grounding and 3D spatial perception, in 4B and 8B variants.

**Development line:** project:molmo-3 · thread molmo-vision-language-models  
**Last event:** 2026-12-03 · 1 dated since 2026-12-03 · **Researched:** 2026-12-04 · confidence: high

## What it is

Molmo 3 is an open vision-language model family for researchers and developers working with visual grounding and spatial perception. It comes in 4B and 8B variants.

What it does:

- image, video and multi-image understanding
- point, mask and 3D-box grounding
- depth, surface-normal and multi-view correspondence estimation

It does not target direct robot-action prediction or computer-use tasks. It is a practical open starting point for structured visual-spatial outputs, subject to task-specific validation.

## Development line

- **2026-12-03 — Molmo 3 open vision-language model released with 3D understanding and grounding.** On 2026-12-03, Ai2 published the Molmo 3 announcement. It describes an open vision-language model with 3D understanding and grounding.
  - The technical report names the released family Molmo3. Its training contribution is 11 new datasets, native segmentation-mask generation and a 2D-to-3D augmentation method. (2026-12-03) — <https://allenai.org/papers/molmo3>
  - The 4B model card lists the outputs a practitioner can get: 2D points, segmentation masks, points with depth or surface normals, and 3D bounding boxes from referring expressions. (2026-12) — <https://huggingface.co/allenai/Molmo3-4B>

## What changed

Molmo 3 adds geometric perception, 2D and 3D grounding, native segmentation, and spatial and embodied reasoning to the earlier Molmo visual-understanding line. Image, video and multi-image support stays.

## How to use this

1. Create a Python 3.11 environment. Install PyTorch, torchvision, Transformers 5.2 or later, NumPy and Pillow. Add torchcodec or PyAV to process video.
  — <https://huggingface.co/allenai/Molmo3-4B>
2. Load the model and processor with trust\_remote\_code enabled. Then pass images, video or multi-image messages with a natural-language request.
  — <https://huggingface.co/allenai/Molmo3-4B>
3. Read points, masks, depth, normals or 3D boxes from the processor-decoded multimodal output, so you do not extract coordinates from free-form text.
  — <https://huggingface.co/allenai/Molmo3-4B>

## Best practices

- Use the documented processor path to encode grounding inputs and decode outputs, so point, mask and geometry representations survive.
  — <https://huggingface.co/allenai/Molmo3-4B>
- Carrying a grounded response into a multi-turn exchange: keep the same images in the same order and the same max\_crops setting across turns.
  — <https://huggingface.co/allenai/Molmo3-4B>
- Use SDPA, FlexAttention or eager attention. The model card says Flash Attention is unsupported.
  — <https://huggingface.co/allenai/Molmo3-4B>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No qualifying practitioner discussion of Molmo 3 itself turned up in the community surfaces searched.
- The public materials inspected give no stable hardware requirement for deploying each variant.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/blog/allenai/molmo3 | Molmo 3: Bringing 3D understanding and grounding to an open vision-language model | 2026-12-04 |
| https://allenai.org/papers/molmo3 | Molmo3: Unifying Visual Grounding and 3D Understanding in a Fully Open Vision-Language Model | 2026-12-04 |
| https://huggingface.co/allenai/Molmo3-4B | allenai/Molmo3-4B | 2026-12-04 |
| https://fai.fashion/items/q7ko6z4545wd6bcn2ikc24b91 | Molmo 3 发布：为开源视觉语言模型引入 3D 理解与定位 | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:molmo-3, thread molmo-vision-language-models, 1 dated events 2026-12-03 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
