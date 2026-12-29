---
title: ComfyUI-PuLID-Flux2 — PuLID-Flux2 ComfyUI integration
category: projects
date: 2026-03-16
tags: [comfyui-pulid-flux2, project, pulid, pulid-flux2-comfyui-integration]
aliases: ["ComfyUI-PuLID-Flux2"]
---

# ComfyUI-PuLID-Flux2 — PuLID-Flux2 ComfyUI integration

**Development line:** `project:comfyui-pulid-flux2` · thread `pulid-flux2-comfyui-integration`  
**Last event:** 2026-03-16 · 1 dated since 2026-03-16 · **Researched:** 2026-09-05 · confidence: high

## What it is

ComfyUI-PuLID-Flux2 is an adaptation of PuLID for ComfyUI and FLUX.2: it loads InsightFace AntelopeV2, EVA-CLIP and PuLID weights, then applies identity to the model before sampling. Capabilities: Klein 4B/9B and Dev, face selection by index, debug preview, a ready-made Klein workflow. Limitation: EVA-CLIP downloads about 800 MB automatically, and the training scripts were removed as unstable. Verdict: applicable to identity-preserving portrait workflows, but use the native Flux.2 weights and check compatibility for the specific model.

## Development line

- **2026-03-16 — ComfyUI-PuLID-Flux2 setup resources were linked.** On 2026-03-16, the ComfyUI-PuLID-Flux2 repository was linked together with its workflow directory and external PuLID and antelopev2 model resources. This records a practical integration reference point for the project, but the available evidence does not establish a release, version, or specific implementation change.

## What changed

2026-03-16 — v0.2.1 fixed a dimension mismatch when switching between Flux.2 Klein and Dev; on the same day the connections and names in the example workflow were fixed. 2026-03-17 — the FP16/BF16 dtype conflict was fixed. 2026-03-20 — v0.3.0 fixed single blocks, half/bfloat16, sigma range and EVA-CLIP 3D; a training pipeline for Vast.ai was added. 2026-03-21 — v0.4.0 added safetensors, weights on Hugging Face and updated settings. 2026-03-25—2026-03-28 — v0.5.0 added new weights; v0.6.0 added native v1/v2; v0.6.2 restored Dev32 support. 2026-03-30 and 2026-04-24 — a detection bypass via model_function_wrapper and protection against cumulative monkey-patching of block.forward were introduced.

## How to use this

From 2026-03-16, practitioners should use the linked project workflows together with the referenced PuLID and antelopev2 model sources when preparing a ComfyUI-PuLID-Flux2 setup, while verifying exact version and installation requirements separately.

1. Clone the custom node into ComfyUI/custom_nodes and install the listed dependencies; do not run the full requirements.txt in an already working ComfyUI installation.
  — <https://github.com/iFayens/ComfyUI-PuLID-Flux2>
2. Download the native PuLID-Flux2 checkpoint and place it in ComfyUI/models/pulid/.
  — <https://huggingface.co/Fayens/Pulid-Flux2>
3. Place the AntelopeV2 files in ComfyUI/models/insightface/models/antelopev2/.
  — <https://huggingface.co/MonsterMMORPG/InstantID_Models/tree/main/models/antelopev2>
4. Import the Klein workflow, and connect the reference photo, the Flux.2 model, the PuLID model, EVA-CLIP and InsightFace to Apply PuLID Flux.2.
  — <https://github.com/iFayens/ComfyUI-PuLID-Flux2/tree/main/workflows>

## Best practices

- Start with strength 1.0; the author's documentation gives 1.4 as the recommended setting, but raise the value only after visually checking identity and artifacts.
  — <https://github.com/iFayens/ComfyUI-PuLID-Flux2>
- For Flux.2, use the native v1/v2 checkpoint weights, not the original PuLID-FLUX v0.9.x: the latter belong to the earlier FLUX line.
  — <https://huggingface.co/Fayens/Pulid-Flux2>
- Do not install eva_clip directly from GitHub; the project's loader obtains EVA-CLIP automatically.
  — <https://github.com/iFayens/ComfyUI-PuLID-Flux2>

## Superseded by this

- 2026-03-16: guidance for workflows that assumed Klein and Dev could be switched without rebuilding PuLID module is obsolete; v0.2.1 fixed the dimension mismatch.
- 2026-03-17: hard assumptions about a single FP16/BF16 path are obsolete; the dtype mismatch was fixed.
- 2026-03-26: pre-native-weight guidance is superseded for Flux.2 by native PuLID-Flux2 v1/v2 weights.

## Still unknown

- The repository reports support for Klein and Dev but provides no independent identity benchmark, VRAM profile or stability guarantee for all FLUX.2 variants.
- The original guozinan/PuLID publishes PuLID-FLUX-v0.9.0/v0.9.1 for the early FLUX line; this is not the same checkpoint as the native PuLID-Flux2 v1/v2.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/iFayens/ComfyUI-PuLID-Flux2 | iFayens/ComfyUI-PuLID-Flux2 README | 2026-09-05 |
| https://github.com/iFayens/ComfyUI-PuLID-Flux2/commits/main | iFayens/ComfyUI-PuLID-Flux2 commit history | 2026-09-05 |
| https://github.com/iFayens/ComfyUI-PuLID-Flux2/tree/main/workflows | ComfyUI-PuLID-Flux2 workflows | 2026-09-05 |
| https://huggingface.co/Fayens/Pulid-Flux2 | Fayens/Pulid-Flux2 model repository | 2026-09-05 |
| https://huggingface.co/MonsterMMORPG/InstantID_Models/tree/main/models/antelopev2 | MonsterMMORPG/InstantID_Models AntelopeV2 files | 2026-09-05 |
| https://huggingface.co/guozinan/PuLID | guozinan/PuLID model card | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:comfyui-pulid-flux2`, thread `pulid-flux2-comfyui-integration`, 1 dated events 2026-03-16 → 2026-03-16.
- **Practical note:** From 2026-03-16, practitioners should use the linked project workflows together with the referenced PuLID and antelopev2 model sources when preparing a ComfyUI-PuLID-Flux2 setup, while verifying exact version and installation requirements separately.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
