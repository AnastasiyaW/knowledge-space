---
title: Lucida
category: projects
date: 2026-07-21
tags: [lucida, lucida-development, project]
aliases: ["Lucida"]
---

# Lucida

**Development line:** `project:lucida` · thread `lucida-development`  
**Last event:** 2026-07-21 · 1 dated since 2026-07-21 · **Researched:** 2026-09-05 · confidence: high

## What it is

Lucida is an MIT segmentation and alpha matting model for users whom RMBG-2.0 or a standard background remover fails on semi-transparent and fine details.

Capabilities: RGBA output, local Python/CLI/HTTP runs, Transformers and ComfyUI.

Measure: a published test on 203 images gives an average MAE of 0.0257 for the current v7 weights.

Verdict: choose it for text, prints, camouflage patterns and illustrations; for fine structures, complex scenes and hair, measured competitors remain stronger.

## Development line

- **2026-07-21 — Lucida development resources were linked.** A print-design/sticker category was added, the average MAE became 0.0257 on 203 images, and the model appeared in ComfyUI's official model collection.

## What changed

2026-07-13 — Lucida v1.0 was released: the first public version with MIT weights, Transformers support and a test on 191 images in eight categories. 2026-07-18 — v1.1 added training on 9,426 pairs to preserve opaque parts of transparent objects and objects cut off by the frame edge; transparency MAE worsened from 0.0376 to 0.0403. 2026-07-21 — at this step, the current release was Lucida v1.2 from 2026-07-20: a print-design/sticker category was added, the average MAE became 0.0257 on 203 images, and the model appeared in ComfyUI's official model collection. 2026-07-23 — v1.3 published v13 with a loss for background cleanliness and "checkpoint soup"; the claimed average MAE was 0.0250. 2026-07-24 — v13 weights were withdrawn because of a regression on multi-layer real illustrations; the model again serves v7 weights, and v14 is marked as work in progress.

## How to use this

From 2026-07-21, practitioners should treat Lucida's GitHub repository, Hugging Face model page, and linked showcase/demo Spaces as the dated starting points for evaluating or reproducing the project, while independently verifying versions and capabilities.

1. Install the project with Python 3.12+ via uv and run `uv run bgr remove input.jpg -o output.png --model lucida`; save the result as PNG so the alpha channel is not lost.
  — <https://github.com/egeorcun/lucida>
2. For Python, load `egeorcun/lucida` via `AutoModelForImageSegmentation` or a pipeline with `trust_remote_code=True`; convert the input to RGB.
  — <https://huggingface.co/egeorcun/lucida>
3. For ComfyUI, download `lucida.safetensors` to `ComfyUI/models/background_removal/` and open the attached Remove Background (BiRefNet) workflow.
  — <https://github.com/egeorcun/lucida>
4. For a quick check without a local install, upload an image to the Gradio demo running on ZeroGPU.
  — <https://huggingface.co/spaces/egeorcun/lucida-demo>

## Best practices

- Use 1024×1024 for inference: this is the recommended and training resolution; then scale the alpha back to the original size.
  — <https://github.com/egeorcun/lucida>
- For complex multi-object frames, thin structures and hair, compare the result with InSPyReNet or RMBG-2.0, rather than assume a universal advantage of Lucida.
  — <https://github.com/egeorcun/lucida>
- Do not switch to v13: the published weights were rolled back to v7 after a regression was found on real layered-design images.
  — <https://github.com/egeorcun/lucida/releases>
- Before commercial use, assess the licensing risk yourself: some training sets are listed as research-only, although the code and weights are released under MIT.
  — <https://github.com/egeorcun/lucida>

## Superseded by this

- 2026-07-18: v1.0 was replaced by v1.1 for transparent objects with opaque parts and objects at the frame edge.
- 2026-07-20: v1.1 was replaced by v1.2/v7 for print-design and sticker-art tasks.
- 2026-07-24: the guidance to use v13 is obsolete; the published weights were rolled back to v7 because of a regression on multi-layer illustrations.

## Still unknown

- The full 2026-07-21 publication has no text, so its exact author thesis is not recovered; the link of this step to v1.2 is established from the nearest primary release from 2026-07-20 and references to the same repository, weights and demo.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/egeorcun/lucida | egeorcun/lucida — README | 2026-09-05 |
| https://huggingface.co/egeorcun/lucida | egeorcun/lucida — Hugging Face model card | 2026-09-05 |
| https://huggingface.co/spaces/egeorcun/lucida-demo | Lucida — Background Removal demo | 2026-09-05 |
| https://github.com/egeorcun/lucida/releases | egeorcun/lucida — GitHub releases | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:lucida`, thread `lucida-development`, 1 dated events 2026-07-21 → 2026-07-21.
- **Practical note:** From 2026-07-21, practitioners should treat Lucida's GitHub repository, Hugging Face model page, and linked showcase/demo Spaces as the dated starting points for evaluating or reproducing the project, while independently verifying versions and capabilities.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
