---
title: Roblox
category: organizations
date: 2026-02-05
tags: [model_releases, organization, roblox, roblox-ai, roblox-ai-creation]
aliases: ["Roblox"]
---

# Roblox

**Development line:** `organization:roblox` · thread `roblox-ai-creation`  
**Last event:** 2026-02-05 · 2 dated since 2023-02-18 · **Researched:** 2026-09-05 · confidence: high

## What it is

Roblox is a game platform and Roblox Studio for developers. In this line, Cube provides: — a local Cube 3D v0.5 for generating OBJ from text; — GenerationService for a static Body1 or a composite Car5 directly inside an experience; — CubePart for named parts for game code. Local fast inference requires 24 GB VRAM, the regular mode 16 GB; 4D Generation remains beta, and the current documents explicitly describe Car5 and Body1. Conclusion: use GenerationService for Roblox objects with a pre-designed schema, and Cube 3D v0.5 for local prototypes, not for a promised but not yet proven generator of arbitrary scenes.

## Development line

- **2023-02-18 — Wired Reports on Roblox's Generative-AI Direction.** On 2023-02-18, Wired published a report connecting Roblox with generative AI and its gaming universe. The dated linked source marks an early public milestone in Roblox's generative-AI development direction, although the supplied evidence does not establish a specific released product or capability.
- **2026-02-05 — Roblox Advances Creation with the Cube Foundation Model.** The schema defines the parts, and the scripts adapt to their size and shape.

## What changed

2023-02-18 — Roblox tested natural-language input for creating and changing the code, appearance and behavior of game objects; this was an early experimental line. 2025-03-17 — Roblox introduced and opened Cube 3D v0.1: a model and starter code for text-to-shape, plus beta Mesh Generation in Studio and the Lua API. 2025-07 (found today) — Cube 3D v0.5 became the repository's current default: text matching and bounding-box control were improved. 2026-02-05 — the 4D Generation beta shifted the focus from a static mesh to a functional multi-component model: the schema defines the parts, and the scripts adapt to their size and shape. 2026-05-28 (found today) — CubePart added generation and segmentation of named parts according to an open user-defined schema; direct access in Studio is still announced as future.

## How to use this

As of 2026-02-05, practitioners evaluating Roblox creation tooling should treat Roblox Cube as a separately documented foundation-model route and consult the linked official, GitHub, and Hugging Face resources for current access and usage details.

1. For an object inside Roblox, use `GenerationService:GenerateModelAsync` with `TextPrompt` and a schema; start with the documented `Car5` or `Body1`.
  — <https://create.roblox.com/docs/reference/engine/classes/GenerationService>
2. Process the result with `pcall`, then scale and position the model, anchor its parts, and only after that attach game behavior.
  — <https://create.roblox.com/docs/reference/engine/classes/GenerationService>
3. For local text-to-3D, clone `Roblox/cube`, install the dependencies into a virtual environment, download the weights `Roblox/cube3d-v0.5` and run `cube3d.generate`; the result is saved as OBJ.
  — <https://github.com/Roblox/cube>
4. If the object must fit a given size, pass `--bounding-box-xyz`; to check the visual result, use the repository's examples or a turntable render.
  — <https://github.com/Roblox/cube>

## Best practices

- First design the schema from the names of the parts the game code depends on; for a car, that is the body and the individual wheels, not one monolithic mesh.
  — <https://about.roblox.com/newsroom/2026/05/cubepart-roblox-open-vocabulary-part-controllable-3d-generator>
- Start new local integrations with Cube 3D v0.5, and keep v0.1 only to reproduce an old result.
  — <https://github.com/Roblox/cube>
- Plan for at least 16 GB VRAM, or 24 GB for `--fast-inference`; if decoding is slow, lower `resolution-base` into the range 4.0–9.0.
  — <https://github.com/Roblox/cube>
- Do not set extreme bounding boxes without checking: v0.5 may return disconnected or diagonal components.
  — <https://github.com/Roblox/cube>
- Do not publish a CubePart result without checking intersections and spatial relations of the parts: Roblox explicitly states that overlap and distinguishing directions still need improvement.
  — <https://about.roblox.com/newsroom/2026/05/cubepart-roblox-open-vocabulary-part-controllable-3d-generator>

## Superseded by this

- 2023-02-18 — treating the early natural-language code/object generation experiment as a working contract is outdated; it was replaced by the documented Cube and GenerationService.
- 2025-03-17 — using Cube 3D v0.1 as the current default is outdated with the release of Cube 3D v0.5 in July 2025.
- 2025-03-17 — assuming only a static single-mesh workflow is outdated for Roblox integration: the 4D beta added Car5 and Body1, but did not prove a general arbitrary-schema workflow.
- 2026-09-04 — `GenerationService:GenerateMeshAsync` is marked deprecated; a new integration must use `GenerateModelAsync`.

## Still unknown

- 4D Generation is marked as beta; current sources do not confirm availability by region, account, quota or cost for a specific experience.
- The company-level AI Assistant and the Cube model API line are related, but this is not a complete list of Roblox's AI features; the practical steps above apply only to Cube, CubePart and GenerationService.
- CubePart is announced as a future Roblox Studio feature, but the sources found give no date for a public Studio release or a separate Studio API.

## Sources

| source | title | read |
|---|---|---|
| https://www.wired.com/story/roblox-generative-ai-gaming-universe/ | Roblox Is Bringing Generative AI to Its Gaming Universe | WIRED | 2026-09-04 |
| https://about.roblox.com/newsroom/2025/03/introducing-roblox-cube | Introducing Roblox Cube: Our Core Generative AI System for 3D and 4D | Roblox | 2026-09-04 |
| https://about.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model | Accelerating Creation, Powered by Roblox’s Cube Foundation Model | Roblox | 2026-09-04 |
| https://github.com/Roblox/cube | Cube: Generative AI System for 3D | 2026-09-04 |
| https://huggingface.co/Roblox/cube3d-v0.1 | Roblox/cube3d-v0.1 · Hugging Face | 2026-09-04 |
| https://about.roblox.com/newsroom/2026/05/cubepart-roblox-open-vocabulary-part-controllable-3d-generator | CubePart: An Open-Vocabulary Part-Controllable 3D Generator | Roblox | 2026-09-04 |
| https://create.roblox.com/docs/reference/engine/classes/GenerationService | GenerationService | Documentation - Roblox Creator Hub | 2026-09-04 |
| https://create.roblox.com/docs/zh-cn/parts/model-generation | 模型生成 | 文档 - Roblox 创作者中心 | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `organization:roblox`, thread `roblox-ai-creation`, 2 dated events 2023-02-18 → 2026-02-05.
- **Practical note:** As of 2026-02-05, practitioners evaluating Roblox creation tooling should treat Roblox Cube as a separately documented foundation-model route and consult the linked official, GitHub, and Hugging Face resources for current access and usage details.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
