---
title: Zeta-Chroma
category: projects
date: 2026-03-18
tags: [project, zeta-chroma, zeta-chroma-base-model]
aliases: ["Zeta-Chroma"]
---

# Zeta-Chroma

**Development line:** `project:zeta-chroma` · thread `zeta-chroma-base-model`  
**Last event:** 2026-03-18 · 1 dated since 2026-03-18 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Zeta-Chroma is a pixel diffusion transformer for text-to-image, derived from Tongyi-MAI/Z-Image.

- Generates the image directly in RGB and does not use a VAE.
- Distributed under Apache-2.0.
- Works in ComfyUI; SD.Next added support on 28.04.2026.

Measure: the published BF16 checkpoint is about 13 GB in size.

Verdict: the model is suitable for experimental generation, but remains WIP with regularly replaced weights and unstable quality.

## Development line

- **2026-03-18 — Zeta-Chroma base-model artifact recorded.** On 2026-03-18, the Zeta-Chroma development line recorded a link to a Safetensors artifact in the project's Hugging Face repository. Linked social and repository-discussion URLs associate the item with the same project line. The supplied links do not establish the artifact's capabilities, training, licensing, or release terms.

## What changed

18.03.2026 — the early checkpoint `zeta-chroma-base-x0-pixel-dino-distance.safetensors` became available; a later repository description clarifies that Zeta-Chroma is a WIP text-to-image model based on Tongyi-MAI/Z-Image.

01.03.2026 — the repository owner instructed converting the early checkpoint to Comfy format before loading it into ComfyUI.

23.04.2026 — this requirement became outdated: a ComfyUI user reported that the current build loads the model without a separate conversion.

28.04.2026 — SD.Next released support for Zeta-Chroma and noted that the model needs a large number of steps for an acceptable result.

09–10.06.2026 — the repository received updated BF16 weights `full_1024_20M_dataset_run`; one file was renamed from the `dino-distance-1024` variant to `no-dino-1024`.

## How to use this

As of 2026-03-18, practitioners evaluating Zeta-Chroma should track the linked base Safetensors artifact as a dated candidate and verify its repository metadata and discussion before relying on it.

1. Download the current checkpoint from the Zeta-Chroma repository and put it in the `diffusion_models` folder of your chosen installation.
  — <https://github.com/mcmonkeyprojects/SwarmUI/blob/master/docs/Obscure%20Model%20Support.md>
2. In the current ComfyUI, load the model directly; for older builds check compatibility, since the early instruction required conversion of the weights.
  — <https://huggingface.co/lodestones/Zeta-Chroma/discussions/9>
3. Start with 1024 px on the side, Euler, a standard scheduler, CFG 4–7 and about 20 steps; if the result is weak, increase the number of steps.
  — <https://github.com/mcmonkeyprojects/SwarmUI/blob/master/docs/Obscure%20Model%20Support.md>

## Best practices

- Treat the model as experimental: record the checkpoint hash and workflow, because the weights in the repository are updated during training.
  — <https://huggingface.co/lodestones/Zeta-Chroma/tree/main>
- Do not attach a VAE and do not transfer LoRAs from Z-Image: for Zeta-Chroma that is an incompatible scheme.
  — <https://github.com/mcmonkeyprojects/SwarmUI/blob/master/docs/Obscure%20Model%20Support.md>
- For the current weights, prefer more steps over a usual short run: early training can give weak or hallucinated results.
  — <https://github.com/vladmandic/sdnext/discussions/4808>

## Superseded by this

- 01.03.2026 — a separate conversion of `zeta-chroma-base-x0-pixel-dino-distance.safetensors` to Comfy format is no longer the current general recommendation: on 23.04.2026 direct loading in the current ComfyUI was reported.
- 09–10.06.2026 — the name `zeta-chroma-base-x0-pixel-dino-distance-1024.safetensors` was replaced by `zeta-chroma-base-x0-pixel-no-dino-1024.safetensors`; do not select the file by the old name alone.

## Still unknown

- The post of 18.03.2026 cannot be read through X, so its exact wording is not confirmed; the date is confirmed by the post identifier, and the technical description by separate sources.
- The repository has no stable version or immutable release tag; the current branch contains ongoing weight updates.
- The report of direct loading without conversion is a user's practical evidence, not a documented guarantee from ComfyUI for all versions.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/lodestones/Zeta-Chroma/blob/main/zeta-chroma-base-x0-pixel-dino-distance.safetensors | zeta-chroma-base-x0-pixel-dino-distance.safetensors — Zeta-Chroma | 2026-09-05 |
| https://huggingface.co/lodestones/Zeta-Chroma/tree/main | lodestones/Zeta-Chroma model repository | 2026-09-05 |
| https://huggingface.co/lodestones/Zeta-Chroma/raw/main/README.md | Zeta-Chroma README | 2026-09-05 |
| https://huggingface.co/lodestones/Zeta-Chroma/discussions/9 | Is there a working workflow for this model? | 2026-09-05 |
| https://github.com/mcmonkeyprojects/SwarmUI/blob/master/docs/Obscure%20Model%20Support.md | SwarmUI obscure model support: Zeta Chroma | 2026-09-05 |
| https://github.com/vladmandic/sdnext/discussions/4808 | SD.Next Release 2026-04-28 | 2026-09-05 |
| https://huggingface.co/lodestones/Zeta-Chroma/commit/53a5aa59f875b3b9ee31ef1a6afb9a480f9c62f1 | full_1024_20M_dataset_run (bf16) | 2026-09-05 |
| https://huggingface.co/lodestones/Zeta-Chroma/commit/eb27e547dcf324b4ecf219ea3fdd9e913422d5cb | Rename zeta-chroma-base-x0-pixel-dino-distance-1024.safetensors to zeta-chroma-base-x0-pixel-no-dino-1024.safetensors | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:zeta-chroma`, thread `zeta-chroma-base-model`, 1 dated events 2026-03-18 → 2026-03-18.
- **Practical note:** As of 2026-03-18, practitioners evaluating Zeta-Chroma should track the linked base Safetensors artifact as a dated candidate and verify its repository metadata and discussion before relying on it.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
