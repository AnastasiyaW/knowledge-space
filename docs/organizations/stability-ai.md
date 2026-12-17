---
title: Stability AI
category: organizations
date: 2025-10-24
tags: [organization, sdxl_launch, stability-ai, stability-ai-development, stability_ai, stability_ai:stable_diffusion, stability_ai_blender, stability_ai_leadership, stability_ai_sdxl, stable_diffusion, stable_diffusion_3]
aliases: ["Stability AI"]
---

# Stability AI

**Development line:** `organization:stability-ai` · thread `stability-ai-development`  
**Last event:** 2025-10-24 · 8 dated since 2022-12-07 · **Researched:** not yet · confidence: unresearched

## What it is

We track Stability AI as a development line. We have not run present-state research yet, so this page carries only the dated events and the practical note.

## Development line

- **2022-12-07 — Stability AI made Stable Diffusion 2.1 available.** Stability AI published Stable Diffusion 2.1 on its Hugging Face model page to update the Stable Diffusion line.
- **2023-03-03 — Stability AI documented a Blender integration for its API.** Stability AI documented DreamStudio API access for Blender so users can connect image generation to their workflow.
- **2023-04-26 — Stability AI released an image upscaling API.** Stability AI released an image upscaling API and documented it on the platform as an available capability.
- **2023-07-26 — Stability AI launched Stable Diffusion XL.** Stability AI launched Stable Diffusion XL and linked community distribution through the Stable Diffusion Discord to expand its image-generation line.
- **2024-03-05 — Stability AI published the Stable Diffusion 3 research paper.** Stability AI published the Stable Diffusion 3 research paper to document its next-generation image-model research.
- **2024-09-27 — Stability AI published a Stable Diffusion 3 Medium fine-tuning tutorial.** Stability AI published a fine-tuning tutorial for Stable Diffusion 3 Medium so practitioners have a documented post-release adaptation path.
- **2024-09-27 — James Cameron joined Stability AI's board of directors.** Stability AI added James Cameron to its board of directors for corporate governance and creative industry work.
- **2025-10-24 — Stability AI and Electronic Arts announced a game-development partnership.** Stability AI partnered with Electronic Arts to expand its focus into game development.

## How to use this

Treat Stability AI model releases, API integrations, fine-tuning guidance, and industry partnerships as separate checkpoints as of 2025-10-24. Verify the dated release or documentation link before changing a production workflow.

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

We have not researched the present state. The timeline above is dated, but we have not checked it against first-party sources yet.

## Sources

| source |
|---|
| https://beta.dreamstudio.ai/membership?tab=apiKeys |
| https://discord.gg/stablediffusion |
| https://huggingface.co/stabilityai/stable-diffusion-2-1 |
| https://platform.stability.ai/docs/features/image-upscaling?tab=typescript |
| https://platform.stability.ai/docs/integrations/blender |
| https://stability.ai/blog/stability-ai-releases-image-upscaling-api |
| https://stability.ai/news/james-cameron-joins-stability-ai-board-of-directors |
| https://stability.ai/news/stability-ai-and-ea-partner-to-reimagine-game-development |
| https://stability.ai/news/stable-diffusion-3-research-paper |
| https://stabilityai-public-packages.s3.us-west-2.amazonaws.com/Stable+Diffusion+3+Paper.pdf |
| https://stabilityai.notion.site/Stable-Diffusion-3-Medium-Fine-tuning-Tutorial-17f90df74bce4c62a295849f0dc8fb7e |
| https://youtu.be/y8INJQQ96YU?si=LsZbtKUXByxFjtEc |

## Agent brief {#agent-brief}

- **Subject:** `organization:stability-ai`, thread `stability-ai-development`, 8 dated events 2022-12-07 → 2025-10-24.
- **Practical note:** As of 2025-10-24, treat model releases, API integrations, fine-tuning guidance, and industry partnerships as separate checkpoints. Verify the dated release or documentation link before changing a production workflow.
- **Confidence:** unresearched. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:68c43f066ea1fc725602ce13cd37fc81601af7bbf381a3c3cdd9a581994cbf98 -->
## 2023-03-03 — Stability AI releases Stability for Blender add-on

Stability for Blender is an official, open-source Blender add-on from Stability AI. It is built on the Stability SDK and brings Stable Diffusion into Blender without local GPU requirements.

It generates textures and images in Blender's image editor. It transforms 3D viewport renders with text-prompt post-processing. It keyframes generation properties on Blender's native animation timeline.

Generation runs remotely on Stability AI cloud APIs. You need an internet connection, a personal API key, and paid API credits. The legacy direct v1/v2beta image and 3D API endpoints were later deprecated.

### Usage and practices

- Download and install the add-on from the official Stability-AI/stability-blender-addon-public repository on GitHub. [Source](https://github.com/Stability-AI/stability-blender-addon-public)
- Connect it to Stability AI cloud APIs with a personal API key and purchased credits. Generation then runs remotely, so you do not need high local GPU VRAM. [Source](https://github.com/Stability-AI/stability-blender-addon-public)
- Generate textures and images in the image editor, transform viewport renders with text prompts, or keyframe generation properties on the animation timeline. [Source](https://github.com/Stability-AI/stability-blender-addon-public)

### Additional evidence

- 2023-03-03: The add-on was branded as Stability for Blender, built on the Stability SDK, and published on GitHub as an open-source repository (Stability-AI/stability-blender-addon-public). Cloud execution removes local GPU VRAM requirements. The Animation workflow keyframes generation properties directly on Blender's native timeline, so prompt and setting changes can be automated across frames. [Source](https://github.com/Stability-AI/stability-blender-addon-public)

### Limits and open questions

- Verifiable page URLs and primary-source dates could not be cited for later developments that appeared in search summaries. These are: Stable Diffusion 3.5 distribution on Amazon Bedrock, Amazon SageMaker JumpStart, and Runware; James Cameron joining the board in 2024; Stable Audio 3.0 and 2.5; Signature Models; SV4D 2.0; and the reported December 2026 retirement of legacy image, 3D, and v1/v2beta API endpoints. The search results only exposed domain labels and grounding redirects.
- Whether https://platform.stability.ai/docs/integrations/blender, https://beta.dreamstudio.ai/membership?tab=apiKeys, and the Stability for Blender add-on work with Stability AI's current APIs could not be confirmed without direct page inspection.
- The exact creation and latest commit timestamps on https://github.com/Stability-AI/stability-blender-addon-public were not printed in search summaries. The recorded source date is the March 2023 release date.
- Community comparisons (such as against AI Render or local Stable Diffusion plugins) and concrete best-practice benchmarks had no verifiable exact page URLs in the two search results.
- Scope: the subject is Stability AI as an organization and product line. The only item reviewed is the single March 2023 Blender add-on release.

<!-- Retained base: 077467fdc2fa214d877f1ce0abf52147291110a7; article blob: 1bc7e501d575d69f33c237fd5578b9829c68f403 -->
