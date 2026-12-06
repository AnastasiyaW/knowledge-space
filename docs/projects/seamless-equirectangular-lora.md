---
title: Seamless-Equirectangular LTX-2.3 LoRA — Seamless-Equirectangular LoRA release
category: projects
date: 2026-07-07
tags: [project, seamless-equirectangular-lora, seamless-equirectangular-lora-release]
aliases: ["Seamless-Equirectangular LTX-2.3 LoRA"]
---

# Seamless-Equirectangular LTX-2.3 LoRA — Seamless-Equirectangular LoRA release

**Development line:** `project:seamless-equirectangular-lora` · thread `seamless-equirectangular-lora-release`  
**Last event:** 2026-07-07 · 1 dated since 2026-07-07 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Seamless-Equirectangular LTX-2.3 LoRA is a rank-128 adapter for creating 360° equirectangular video in LTX-2.3 through ComfyUI.

Capabilities:

- text-to-video with the trigger `Equirectangular`;
- seam removal through circular VAE and per-step latent roll;
- pole handling through EquiRoPE and geometric CFG;
- outpainting of an ordinary video to 360° through a separate VR-Outpaint workflow.

Limitation: the LoRA was trained for 15,000 steps; according to the author, the base LTX-2.3 without it does not produce equirectangular output, and no hosted inference provider exists.

Verdict: this is a practical local ComfyUI pipeline, not a standalone cloud model.

## Development line

- **2026-07-07 — Public resources linked for Seamless-Equirectangular LTX-2.3 LoRA.** Seamless-Equirectangular LTX-2.3 LoRA and a ComfyUI node pack. The model card specifies the adapter parameters: rank 128, 15,000 steps, trigger `Equirectangular`; the repository specifies that the LoRA handles the equirectangular representation, while circular VAE and per-step roll close the seam. Later current README materials add support for Krea2 and MiniMax H3, but the primary pages give no reliable date for these extensions, so they are not assigned to a separate dated event.

## What changed

2026-07-07 — the linked set was published: Seamless-Equirectangular LTX-2.3 LoRA and a ComfyUI node pack. The model card specifies the adapter parameters: rank 128, 15,000 steps, trigger `Equirectangular`; the repository specifies that the LoRA handles the equirectangular representation, while circular VAE and per-step roll close the seam. Later current README materials add support for Krea2 and MiniMax H3, but the primary pages give no reliable date for these extensions, so they are not assigned to a separate dated event.

## How to use this

From 2026-07-07, practitioners should treat the linked Hugging Face LoRA and ComfyUI extension as a paired starting point when evaluating seamless equirectangular LTX-2.3 workflows.

1. Install ComfyUI-Seamless-Equirectangular into the ComfyUI custom nodes directory and restart ComfyUI.
  — <https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular>
2. Load the adapter as a regular LTX-2.3 LoRA and add the word `Equirectangular` to the prompt.
  — <https://huggingface.co/TheBurgstall/Seamless-Equirectangular-LTX2.3-LoRA>
3. Open the attached T2V workflow and use the node pack: it adds EquiRoPE, geometric CFG, per-step roll, circular VAE and wrapped noise.
  — <https://huggingface.co/TheBurgstall/Seamless-Equirectangular-LTX2.3-LoRA>
4. To turn a perspective clip into 360°, use the separate VR-Outpaint workflow and ComfyUI-VR-Outpaint-Tools; this LoRA is applied together with the VR-Outpaint IC-LoRA.
  — <https://huggingface.co/TheBurgstall/Seamless-Equirectangular-LTX2.3-LoRA>

## Best practices

- For LTX, start with the LoRA + per-step roll + circular VAE: positional patches improve geometry but do not replace the LoRA.
  — <https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular/blob/main/README.md>
- For repeating or mirrored objects, do not use `dual_average`; switch to `random_per_step` or disable the roll.
  — <https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular/blob/main/README.md>
- For fast panning, set `start_percent` to 0.2–0.3, so the scene structure is fixed first and the seam is treated afterwards.
  — <https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular/blob/main/README.md>
- Do not treat a latent or image seam blend as a fix for mismatched objects: it is only a narrow cosmetic fallback for a residual color seam.
  — <https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular/blob/main/README.md>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The primary pages give no reliable dates for the later Krea2 and MiniMax H3 extensions, so they are not recorded as new dated events.
- Claims about quality, production use and component comparison come from the project author; no independent reproducible evaluation exists in the sources used.
- The recorded link was not used: the page did not open through the available web access.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/TheBurgstall/Seamless-Equirectangular-LTX2.3-LoRA | TheBurgstall/Seamless-Equirectangular-LTX2.3-LoRA — model card | 2026-09-05 |
| https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular | Burgstall-labs/ComfyUI-Seamless-Equirectangular | 2026-09-05 |
| https://github.com/Burgstall-labs/ComfyUI-Seamless-Equirectangular/blob/main/README.md | ComfyUI-Seamless-Equirectangular README | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:seamless-equirectangular-lora`, thread `seamless-equirectangular-lora-release`, 1 dated events 2026-07-07 → 2026-07-07.
- **Practical note:** From 2026-07-07, practitioners should treat the linked Hugging Face LoRA and ComfyUI extension as a paired starting point when evaluating seamless equirectangular LTX-2.3 workflows.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
