---
title: "Ideogram"
category: "projects"
date: 2026-12-11
tags: ["ideogram", "ideogram-4-6", "ideogram_3_0", "model-and-product-releases", "project"]
aliases: ["Ideogram"]
---

# Ideogram

Ideogram is an image generation and editing line for app and API teams, with Ideogram 4.6 Dev as open weights for local GPUs.

**Development line:** project:ideogram-4-6 · thread model-and-product-releases  
**Last event:** 2026-12-11 · 5 dated since 2024-03-01 · **Researched:** 2026-12-12 · confidence: medium

## What it is

Ideogram 4.6 is an image generation and editing model for teams that use an app or the API. Ideogram 4.6 Dev is the version for people who run it on their own GPU.

- Text-to-image
- Multi-reference editing
- Sequential edits
- LoRA fine-tuning

The 9.3B Dev weights fit one 24 GB GPU in fp8 or nf4. Hosted Precise Edit includes systems that Dev does not have. Use Dev for local customization, not as a guarantee of output equal to the API.

## Development line

- **2024-03-01 — Ideogram announced Ideogram 1.0.** Ideogram published the Ideogram 1.0 announcement on 2024-03-01. The source confirms a named product version. It does not give enough to describe its capabilities.
- **2025-03-26 — Ideogram announced Ideogram 3.0.** Ideogram published the Ideogram 3.0 announcement on 2025-03-26 and linked its image-generation product and iOS app. The sources confirm a product version and no further technical details.
- **2025-07-31 — Ideogram published its Character feature page.** A dated Ideogram source on 2025-07-31 linked to the Character page, so Character is part of the product line. The link alone does not show what the feature does, how far it has rolled out, or who can use it.
- **2026-12-09 — Ideogram update.** Ideogram released Ideogram 4.6 Dev, an open-weights image generation and editing model with 9.3B parameters. It ships in bf16, fp8 and nf4 variants for local inference and LoRA fine-tuning.
- **2026-12-11 — Ideogram 4.6 developers hold AMA on LoRA training and model plans.** Ideogram's founder and head of ML held an AMA about Ideogram 4.6. Topics:
  - LoRA training on the distilled model
  - guidance on caption dropout and CFG settings
  - no non-distilled base checkpoint
  - multi-reference editing
  - no planned artistic variant
  - 3D first, then video
  - The AMA is about Ideogram 4.6 Dev, the 9.3B open-weights local model, not a release of the hosted 4.6 service. Dev can be run and fine-tuned locally. Hosted Precise Edit has extra systems and can give different results. (2026-12-09) — <https://ideogram.ai/models/4.6-dev/>

## What changed

Ideogram 4.6 Dev adds a local, fine-tunable open-weights path next to the hosted 4.6 service. The two have separate capabilities and licensing.

## How to use this

1. Choose hosted Ideogram 4.6 for API operation and commercial use at any company size. Choose Dev for local execution or fine-tuning.
  — <https://ideogram.ai/models/4.6-dev/>
2. For Dev, install the repository package and accept the gated Hugging Face model license. Then authenticate with Hugging Face and run the inference script.
  — <https://github.com/ideogram-oss/ideogram4.6>
3. For an edit, pass a reference image and describe one change. Feed the result back as the next reference image for a multi-step workflow.
  — <https://github.com/ideogram-oss/ideogram4.6>
4. For text-to-image, leave out reference images and set width and height. Use a structured JSON caption or the local magic-prompt option for more control over composition.
  — <https://github.com/ideogram-oss/ideogram4.6>
5. In ComfyUI, use the native text-to-image or image-edit template. Set the Ideogram 4 Scheduler for the 12-step no-CFG workflow.
  — <https://comfyui-wiki.com/zh/models/ideogram/ideogram-4-6>

## Best practices

- Make one focused edit at a time and state what must stay unchanged. Check the result, then use it as the next source image.
  — <https://github.com/ideogram-oss/ideogram4.6>
- Use structured JSON prompts for the most control over composition, layout, palette and typography. Turn magic prompt off when the user's exact wording must reach the model.
  — <https://github.com/ideogram-oss/ideogram4.6>
- Use the official 12-step, no-CFG base workflow. LoRA inference is a separate workflow, so do not assume it shares the base-model settings.
  — <https://github.com/ideogram-oss/ideogram4.6>
- Check the weight license before deployment. The code is Apache-2.0, but the weights carry separate revenue and hosted-service restrictions.
  — <https://ideogram.ai/models/4.6-dev/>

## What practitioners say

- One practitioner said a LoRA-trained Dev workflow worked, but facial edits were less precise than in their comparison with Ideogram 4.5. (2026-12-11)
  — <https://www.reddit.com/r/StableDiffusion/comments/1yhoehw/ideogram_46_dev_ama_with_ideogram_ceo_and_head_of/>
- One practitioner found the model weaker than alternatives in an anime-to-realism test. They argued that the missing raw base checkpoint makes fine-tuning harder. (2026-12-12)
  — <https://www.reddit.com/r/StableDiffusion/comments/1yi893k/my_thoughts_on_ideogram_46/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The vendor says a technical report will cover more of the training recipe. Its publication date and final contents are not established.
- The AMA describes 3D before video. No dated roadmap or release commitment was found.

## Sources

| source | title | read |
|---|---|---|
| https://www.reddit.com/r/StableDiffusion/comments/1yhoehw/ideogram_46_dev_ama_with_ideogram_ceo_and_head_of/ | Ideogram 4.6 Dev AMA with Ideogram CEO and Head of ML, Now | 2026-12-12 |
| https://ideogram.ai/models/4.6-dev/ | Ideogram 4.6 Dev: Open-Weights Image Editing Model \| Ideogram | 2026-12-12 |
| https://github.com/ideogram-oss/ideogram4.6 | GitHub - ideogram-oss/ideogram4.6: Ideogram 4.6 dev: Open image model at the frontier of precise editing | 2026-12-12 |
| https://comfyui-wiki.com/zh/models/ideogram/ideogram-4-6 | Ideogram 4.6 Dev：面向 ComfyUI 的 9.3B 开源图像编辑模型 \| ComfyUI Wiki | 2026-12-12 |
| https://www.reddit.com/r/StableDiffusion/comments/1yi893k/my_thoughts_on_ideogram_46/ | My thoughts on ideogram 4.6. | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:ideogram-4-6, thread model-and-product-releases, 5 dated events 2024-03-01 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
