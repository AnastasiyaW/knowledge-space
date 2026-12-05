---
title: "Pi H3: pi-h3-acceleration — Pi H3 Acceleration"
category: "projects"
date: 2026-11-22
tags: ["pi-h3", "pi-h3-acceleration", "project"]
aliases: ["Pi H3: pi-h3-acceleration"]
---

# Pi H3: pi-h3-acceleration — Pi H3 Acceleration

**Development line:** project:pi-h3 · thread pi-h3-acceleration  
**Last event:** 2026-11-22 · 3 dated since 2026-11-22 · **Researched:** 2026-11-24 · confidence: high

## What it is

pi-H3 is an open-source distilled adapter and inference pipeline for MiniMax H3 video generation. It is for researchers and creative practitioners who run video generation locally or on a cluster.

- Fewer steps: sampling drops from twenty steps to two or four.
- Audio: synchronized stereo audio is kept.
- Decoding Without a Decoder (DWD): predicts output pixels directly, with no full VAE video decoder.
- Quantization: INT8 ConvRot is available for consumer GPUs.

It runs on ComfyUI 0.45.0 or later with the ComfyUI-piFlow extension, or with the LakonLab standalone inference scripts. At few steps it is faster than Sol-H3. Two-step motion fidelity still depends on the prompt and the conditioning setup.

## Development line

- **2026-11-22 — pi-H3 1.0 released with weights, inference code, and ComfyUI support.** On 2026-11-22 the pi-H3 1.0 video model came out as the fastest MiniMax H3 variant. It predicts pixels directly and uses a lightweight refiner instead of a full VAE decoder. Weights, inference code and ComfyUI support through the piFlow extension were published. Version 1.0 fixed minor motion and coherence problems at two steps.
- **2026-11-22 — pi-H3 1.0 released with faster video generation.** pi-H3 1.0 is a faster variant of the MiniMax H3 video model. It predicts pixels directly with a lightweight refiner, with no full VAE decoder. Weights, inference code and ComfyUI support through the piFlow extension were published, along with fixes to motion and coherence at two steps.
- **2026-11-22 — pi-H3 adapters released to speed up MiniMax H3 video generation.** Stanford researchers released pi-H3 adapters for MiniMax H3 that cut video generation to 2 to 4 steps. They cover text-to-video, image-to-video and first+last frame, with synchronized stereo audio. The adapters come in 2-step and 4-step variants, each with and without a DWD decoder-free option. The authors report 2.4 to 2.7 times faster than Sol-H3 at two steps on B200. They also report about 14.6 s for 480p/5 s on an RTX 3090 with ComfyUI int8.
- **2026-11-22 — other reporting on this date.**
  - The documentation says ComfyUI-piFlow needs ComfyUI 0.45.0 or later. It ships ready-to-use JSON workflows for the standard and the DWD decoder-free pipelines, with motion stabilization. (2026-11-22) — <https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md>
  - The model repository confirms separate 2-step and 4-step adapters in the weights. The DWD variants use pi-Flow v2 distillation plus a lightweight refiner to skip the full VAE decoder. (2026-11-22) — <https://huggingface.co/Lakonik/pi-H3>
  - The benchmarks show a 2.4x to 2.7x speedup over Sol-H3 at two steps on NVIDIA B200. They also confirm that the INT8 ConvRot quantized model generates 480p 5-second video in 14.6 seconds on a desktop RTX 3090. (2026-11-22) — <https://hanshengchen.com/blog/pi-h3/>

## What changed

The first goal was few-step distillation of MiniMax H3, to remove the delay of iterative twenty-step diffusion sampling. The design then split into standard distilled adapters and DWD decoder-free variants, which skip the heavy video VAE stage. ComfyUI support followed through dedicated piFlow nodes. After that came INT8 ConvRot quantization so the model fits consumer GPUs, plus adjustments to keep two-step motion coherent.

## How to use this

1. Update ComfyUI to 0.45.0 or later so the custom pi-Flow nodes work.
  — <https://github.com/Lakonik/ComfyUI-piFlow>
2. Install the ComfyUI-piFlow custom node package by cloning the repository into the `custom_nodes` directory.
  — <https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md>
3. Download the pi-H3 2-step or 4-step adapter weights from Hugging Face. The optional DWD decoder-free refiner checkpoint is there too.
  — <https://huggingface.co/Lakonik/pi-H3>
4. Load the bundled pi-H3 or pi-H3-DWD workflow JSON into ComfyUI, set the text prompts or reference frames, and run the sampling.
  — <https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md>

## Best practices

- On VRAM-constrained hardware, use the DWD decoder-free adapter so the full video VAE does not take the memory.
  — <https://huggingface.co/Lakonik/pi-H3>
- For local generation on consumer 24 GB GPUs such as the RTX 3090, use the INT8 ConvRot weights. That gives roughly 14 seconds for a 480p clip.
  — <https://hanshengchen.com/blog/pi-h3/>
- Pick the 4-step adapter over the 2-step one when a scene has fast, complex motion or needs precise fine detail.
  — <https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md>

## Superseded by this

- Standard 20-step iterative diffusion sampling with full VAE decoding, which MiniMax H3 needed for high-quality video with synchronized audio.
  — <https://huggingface.co/Lakonik/pi-H3>

## Still unknown

- Links to community discussion threads on Reddit and Discord could not be verified through search redirects, so none are listed.
- The training recipes and source code for the pi-Flow v2 distillation itself are not fully disclosed in the inference repositories.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/Lakonik/pi-H3 | Lakonik/pi-H3 · Hugging Face | 2026-11-24 |
| https://github.com/Lakonik/ComfyUI-piFlow | Lakonik/ComfyUI-piFlow: Custom nodes for pi-Flow and pi-H3 acceleration in ComfyUI | 2026-11-24 |
| https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md | ComfyUI-piFlow/docs/piH3.md at main · Lakonik/ComfyUI-piFlow | 2026-11-24 |
| https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md | LakonLab/docs/piH3.md at main · Lakonik/LakonLab | 2026-11-24 |
| https://hanshengchen.com/blog/pi-h3/ | pi-H3: Accelerating MiniMax H3 Video Generation | 2026-11-24 |

## Agent brief {#agent-brief}

- **Subject:** project:pi-h3, thread pi-h3-acceleration, 3 dated events 2026-11-22 → 2026-11-22.
- **Practical note:** See the usage and best-practice sections above, including their limits.
- **Confidence:** high. The dated "Superseded by this" entries are the authority for what is obsolete.

<!-- live-update:165fba503e7739d4c772b7d0d72a0b0fa9eeadccbd7918858f9a0d133a80d956 -->
## 2026-11-23 — Lakonik releases open pi-H3 distilled video model

Lakonik published pi-H3, an open project that distills MiniMax H3 into a fast 768p video generator. It samples in 2 to 4 steps. Its Decoding Without a Decoder \(DWD\) skips video VAE decoding by predicting pixels directly at the final step. The release ships adapter weights on Hugging Face, code in LakonLab, custom nodes in ComfyUI-piFlow, and an interactive Hugging Face Space demo.

### Usage and practices

- Install the custom nodes by cloning ComfyUI-piFlow into the ComfyUI custom\_nodes directory, or through ComfyUI-Manager. It needs ComfyUI v0.45.0 or later. [Source](https://github.com/Lakonik/ComfyUI-piFlow)
- Download the pi-H3 distilled adapters from Hugging Face, for example the 2-step or 4-step DWD checkpoints with int8\_convrot. Put them in the ComfyUI models directory next to the base MiniMax H3 weights. [Source](https://huggingface.co/Lakonik/pi-H3)
- Load a bundled workflow template from ComfyUI-piFlow/workflows/ onto the canvas, such as pi-H3.json or pi-H3-DWD.json. [Source](https://github.com/Lakonik/ComfyUI-piFlow)
- Set the text prompt, the resolution (up to 768p) and, if needed, a first or last frame image. Then sample at 2 to 4 steps to get video with synchronized audio. [Source](https://huggingface.co/Lakonik/pi-H3)
- To try the model without a local setup, use the official Hugging Face Space. [Source](https://huggingface.co/spaces/Lakonik/pi-H3)
- Pick the DWD \(Decoding Without a Decoder\) checkpoint when speed matters most, since it removes the video VAE decoding step. [Source](https://huggingface.co/Lakonik/pi-H3)
- Pick the int8\_convrot adapters in ComfyUI to use less memory while keeping 768p fidelity. [Source](https://huggingface.co/Lakonik/pi-H3)
- Update ComfyUI to v0.45.0 or higher before running the ComfyUI-piFlow workflows, so the custom nodes do not break. [Source](https://github.com/Lakonik/ComfyUI-piFlow)
- Use 2-step sampling for quick prototypes and draft reviews. Switch to 4-step when you need better motion coherence and temporal detail. [Source](https://huggingface.co/Lakonik/pi-H3)

### Additional evidence

- 2026-11-23: The release adds Decoding Without a Decoder \(DWD\), which predicts pixels directly at the final step. It provides 2-step and 4-step adapters with int8\_convrot quantization, and keeps standard MiniMax H3 conditioning for synchronized stereo audio. [Source](https://huggingface.co/Lakonik/pi-H3)
- 2026-11-23: The ComfyUI-piFlow node suite packages the official workflows, including pi-H3.json and pi-H3-DWD.json. Running the 2-step and 4-step pipelines requires ComfyUI v0.45.0 or higher. [Source](https://github.com/Lakonik/ComfyUI-piFlow)
- 2026-11-23: LakonLab holds the few-step flow-matching distillation code. It was developed by researchers from Stanford University and Luma AI using the pi-Flow v2 method. [Source](https://github.com/Lakonik/LakonLab)

### Superseded guidance (retained for history)

- 2026-11-23: Running MiniMax H3 required full multi-step diffusion sampling and a heavy video VAE decode after generation. [Source](https://huggingface.co/Lakonik/pi-H3)

### Limits and open questions

- No third-party benchmarks or community discussion are linked, because no direct URLs could be verified.
- The repository documentation does not give the training compute budget or the dataset used for the MiniMax H3 distillation.

<!-- Retained base: bd528c6aadec69219a947c341001d834feead933; article blob: aca1af4815abb806d55aff017b88753218e40b30 -->

<!-- live-update:e862e4089c978bf3c9a33a465e4a21ea77b7eddbc66da424864e5f9db9345c78 -->
## 2026-12-04 — Pi H3 1.5 update for MiniMax H3

Pi H3 1.5 ships 2-step and 4-step adapters with DWD or VAE-decoded video output. It updates the shared sampling schedule and works best with detailed prompts in the MiniMax H3 format.

### Usage and practices

- Install the current ComfyUI-piFlow release and load a current pi-H3 1.5 workflow, not a legacy 1.0 one. [Source](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)
- Use a MiniMax H3 FL2VA base. Pick the 2-step or 4-step pi-H3 1.5 adapter in the pi-H3 Adapter node. [Source](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)
- For DWD output, set the shared 1.5 scheduler values max\_raw\_t 1.0 and final\_step\_size\_scale 0.5. Write detailed prompts in the official MiniMax H3 format. [Source](https://huggingface.co/Lakonik/pi-H3/blob/main/README.md)
- Prefer the DWD adapters. Use VAE-decoded output only when a shot needs a comparison. The project recommends DWD, and its workflows skip the video VAE decoder. [Source](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)
- Keep prompts detailed and structured. Short or loosely formatted prompts can give worse 1.5 results than 1.0. [Source](https://huggingface.co/Lakonik/pi-H3/blob/main/README.md)
- Use the Spark-Attn workflow that matches the GPU architecture, when one exists. The official workflow documentation names it as the closest of its sparse-attention options to dense attention. [Source](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)

### What practitioners say

- One practitioner ran an unsupported reference-image experiment and found the 2-step configuration much faster. They also saw coarse fast motion and repeated breakdowns in backs and small objects. They suggest comparing against a slower baseline in your own scenes. (2026-11-27) [Source](https://zenn.dev/maruhana/articles/minimax-h3-pi-h3-ref2va-two-step?locale=en)
- One practitioner found 2-step pi-H3 plus Spark-H3 fast for drafts. In a small blind comparison they still preferred PDMD for final shots, especially with fast movement. (2026-11-24) [Source](https://stuubzzz.studio/blog/pi-h3-spark-h3-minimax-h3-speed-test/)

### Additional evidence

- 2026-12-04: The 1.5 line has four adapters: 2-step and 4-step DWD, and 2-step and 4-step VAE-decoded. All four take text, first-frame and last-frame conditioning. The INT8 ConvRot builds run in ComfyUI only. The project recommends the DWD variants. [Source](https://huggingface.co/Lakonik/pi-H3/blob/main/README.md)
- 2026-12-04: The Kijai file in question is a 582 MB FP16 rank-64 1.5 4-step FL2VA LoRA. Its published SHA-256 is 006f59cc049730722ef74126f109724d33680a48eea20963d5e5f686873c2ae7. [Source](https://huggingface.co/Kijai/MiniMax-H3_comfy/blob/main/loras/pi-H3/minimax_pi_h3_1_5_4step_fl2va_pruned_rank_64_fp16.safetensors)
- 2026-12-04: According to the linked news page, version 1.0 shipped plain 2-step and 4-step adapters plus 2-step and 4-step DWD adapters. [Source](https://cm.q258.de5.net/en/news/2026-11-21-pi-h3)

### Subsequent developments

- 2026-11-21: Pi-H3 1.0 adapters were released. The repository history labels the change as the release of pi-H3 1.0 adapters. [Source](https://huggingface.co/Lakonik/pi-H3/commits/main/README.md)
- 2026-11-21: The linked news page says the weights, inference code and ComfyUI nodes went out on November 21, 2026. [Source](https://cm.q258.de5.net/en/news/2026-11-21-pi-h3)

### Superseded guidance (retained for history)

- 2026-12-03: Use the pi-H3 1.0 workflows with pi-H3 1.5 adapters. [Source](https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md)
- 2026-12-03: Use the earlier 2-step and 4-step scheduler settings, max\_raw\_t 0.93 or 0.96 and final\_step\_size\_scale 0.6, for pi-H3 1.5. [Source](https://huggingface.co/Lakonik/pi-H3/blob/main/README.md)

### Limits and open questions

- The Kijai file is confirmed as a 1.5 4-step FL2VA file. Its conversion procedure is not publicly documented, and nothing shows it is an official pi-H3 distribution.
- No useful Simplified Chinese source about pi-H3 turned up in the Chinese-language queries.


<!-- Retained base: ee066b8f18764621b487e9175453e56423a07a3f; article blob: f1884e2a3eadd93278f24d059404b9a431b8efc3 -->
