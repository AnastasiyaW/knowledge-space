---
title: "Xeiron"
category: "projects"
date: 2026-12-07
tags: ["project", "xeiron", "xeiron-polar-weight-compression-format"]
aliases: ["Xeiron"]
---

# Xeiron

**Development line:** project:xeiron · thread xeiron-polar-weight-compression-format  
**Last event:** 2026-12-07 · 3 dated since 2026-12-05 · **Researched:** 2026-12-08 · confidence: medium

## What it is

Xeiron is a post-training compression and inference system for running supported image diffusion transformers locally. The public release covers the Z-Image-Turbo and Krea-2-Turbo transformer weights. It provides:

- polar-form weight quantization
- signed .xeiron files
- GPU-time decoding
- int8 tensor-core matrix multiplication
- a ComfyUI custom node

The repository does not include the converter for making new .xeiron files. For now it suits testing the published model variants, not converting a user's own checkpoint.

## Development line

- **2026-12-05 — Xeiron update.** Xeiron v1.0.0 was published as a Zenodo record. It describes a three-part system: a compressor, signed .xeiron files, and a GPU inference engine. The record reports evaluation on Z-Image-Turbo and Krea-2-Turbo.
- **2026-12-07 — Xeiron releases polar-form weight compression for image generation models.** Xeiron introduced a polar-form weight compression method for image generation models. It comes with an .xeiron format signed with Ed25519, int8 tensor-core execution, and weights for Z-Image Turbo and Krea2 Turbo with ComfyUI support. Reported results on an RTX 5090 are 1.5-1.9x faster image generation than GGUF and 70% smaller weights. The 4-bit Z-Image variant trails Q4\_K\_M.
- **2026-12-07 — Xeiron releases polar-form weight compression for image generation models.** On 2026-12-07 the project announced a compression method that stores paired angle and radius values and rebuilds the weights before multiplication. The post reports the .xeiron format with Ed25519 signing, ComfyUI support, and released Z-Image turbo and Krea2 turbo weights. Its benchmark claims, on an RTX 5090, are 1.5-1.9x faster image generation than GGUF, about 70% smaller weights and 59-63% lower peak VRAM.
- **2026-12-07 — other reporting on this date.**
  - The first-party repository says the release is v1.0.0, a first version tested on few machines, and that formats and instructions may change. It also confirms the public repository holds inference only, not the tool that produces .xeiron files. (undated repository snapshot read 2026-12-08) — <https://github.com/Aishor/xeiron>
  - The project documentation names the released targets as Z-Image-Turbo and Krea-2-Turbo. Each has its own published .xeiron variants and depends on the original model. (undated repository snapshot read 2026-12-08) — <https://github.com/Aishor/xeiron>
  - The repository documents a Windows quick-start, experimental Linux scripts, a ComfyUI custom-node install path, and Ed25519 download verification. (undated repository snapshot read 2026-12-08) — <https://github.com/Aishor/xeiron>
  - The repository limits the vendor benchmarks. They were measured on an RTX 5090 with 100 prompts, 1024x1024 images, eight steps, CFG 0 and no kernel fusion. PSNR shows closeness to the original model output, not aesthetic quality. (undated repository snapshot read 2026-12-08) — <https://github.com/Aishor/xeiron>

## What changed

Xeiron v1.0.0 is the first public implementation. It has a polar-form quantization scheme, a signed .xeiron weight format, an inference runtime, and released variants for Z-Image-Turbo and Krea-2-Turbo. It is inference-only, so users can run the published files but cannot create new Xeiron conversions from the public repository.

## How to use this

1. Check that the workflow uses Z-Image-Turbo or Krea-2-Turbo and that an NVIDIA GPU is available. Windows is the documented primary platform; Linux support is marked experimental.
  — <https://github.com/Aishor/xeiron>
2. Clone the repository and run its setup script. It creates the environment and installs dependencies.
  — <https://github.com/Aishor/xeiron>
3. Download the matching original-model components. Then download a published .xeiron variant into the model-export directory the project specifies.
  — <https://github.com/Aishor/xeiron>
4. Run the matching inference script. Or install the repository under ComfyUI/custom\_nodes and follow the plugin workflow instructions.
  — <https://github.com/Aishor/xeiron>
5. Verify downloaded official .xeiron files with the repository's verifier before use.
  — <https://github.com/Aishor/xeiron>

## Best practices

- Treat v1.0.0 as an early implementation. Test it on the target machine and expect formats or instructions to change.
  — <https://github.com/Aishor/xeiron>
- Pick a variant by the quality needed, disk size and total pipeline VRAM, not file size alone. Activations and other pipeline components also use VRAM.
  — <https://github.com/Aishor/xeiron>
- Do not read general speed or quality from the published RTX 5090 figures. Reproduce the comparison on the target GPU, since timing and VRAM depend on the card.
  — <https://github.com/Aishor/xeiron>
- Use the supplied signature verifier to confirm file origin and integrity. A valid signature says nothing about image quality.
  — <https://github.com/Aishor/xeiron>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent benchmark publication was found. The speed, VRAM, file-size and quality figures are project measurements, not independently reproduced results.
- The repository says its converter is not included, so the available evidence does not support a bring-your-own-model workflow.
- No dated practitioner discussion with an independently reported use result was found in the qualified sources.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Aishor/xeiron | GitHub - Aishor/xeiron | 2026-12-08 |
| https://zenodo.org/records/24864290 | XEIRON: AI Tensor Quantization in Transformed Space. Polar Geometry with Clifford-Torus Angles and the .xeiron Binary Format on Consumer GPUs | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:xeiron, thread xeiron-polar-weight-compression-format, 3 dated events 2026-12-05 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
