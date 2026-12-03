---
title: "H3 Ncnn Vulkan: h3-ncnn-vulkan-release-line — H3 Ncnn Vulkan Release Line"
category: "projects"
date: 2026-12-02
tags: ["h3-ncnn-vulkan", "h3-ncnn-vulkan-release-line", "project"]
aliases: ["H3 Ncnn Vulkan: h3-ncnn-vulkan-release-line"]
---

# H3 Ncnn Vulkan: h3-ncnn-vulkan-release-line — H3 Ncnn Vulkan Release Line

H3 Ncnn Vulkan is a portable Vulkan runtime for local MiniMax-H3 video and stereo-audio generation. It is for users without CUDA.

**Development line:** project:h3-ncnn-vulkan · thread h3-ncnn-vulkan-release-line  
**Last event:** 2026-12-02 · 2 dated since 2026-11-27 · **Researched:** 2026-12-03 · confidence: high

## What it is

H3 Ncnn Vulkan is a portable ncnn command-line runtime and converted MiniMax-H3 model package. It generates local video and stereo audio on Vulkan GPUs.

It supports:

- text-to-video-and-audio
- first/last-frame conditioning
- multimodal references
- LoRA adapters
- dynamic frame counts
- WebM or Matroska output

The complete model directory is about 206 GB. The text-to-video-and-audio download is about 128 GB. It is an alternative to CUDA-first MiniMax-H3 workflows when the Vulkan requirements and model storage fit the machine.

## Development line

- **2026-11-27 — H3 Ncnn Vulkan: h3-ncnn-vulkan-release-line update.** The repository lists an earlier 20261127 release. Its release note says the workflow version format and draft status were corrected. (found in research)
- **2026-12-02 — h3-ncnn-vulkan open-source Vulkan runtime for MiniMax-H3 released.** On 2026-12-01 \(release 20261201\), nihui released h3-ncnn-vulkan, an Apache-2.0 native Vulkan runtime for MiniMax-H3. It runs without CUDA, PyTorch, Python, or FFmpeg. Converted ncnn weights were posted on Hugging Face and ModelScope. The post reports memory figures and speedups versus the stable-diffusion.cpp Vulkan backend on RTX 3060 and RX 9060 XT.
  - GitHub release metadata identifies the published build as release 20261201, created on 2026-12-01 at 15:23, with five release assets. This confirms the release identifier and published binary package scope. (2026-12-01) — <https://github.com/nihui/h3-ncnn-vulkan/releases/tag/20261201>
  - The implementation documentation specifies these MiniMax-H3 modes: text-to-video-and-audio, first/last-frame-to-video-and-audio, and multimodal-reference-to-video-and-audio. It also documents a 128 GB text-to-video-and-audio download, optional 2.9 GB keyframe support, optional roughly 70 GB reference support, and a roughly 206 GB complete model folder. (undated) — <https://github.com/nihui/h3-ncnn-vulkan>

## What changed

H3 Ncnn Vulkan added a packaged ncnn/Vulkan execution path for MiniMax-H3. It includes converted runtime assets, portable binaries, and workload-specific model downloads.

The documented workflow uses weight streaming and selectable RAM/VRAM budgets. Supported generation modes therefore do not need the project’s stated CUDA, PyTorch, Python, or FFmpeg inference dependencies.

## How to use this

1. Download the platform release package. Put the selected model files in a models directory next to the executable; the default model path is models/h3.  
   — <https://github.com/nihui/h3-ncnn-vulkan>
2. Download the converted h3 directory with the Hugging Face CLI. Point the executable at models/h3.  
   — <https://huggingface.co/nihui-szyl/h3-ncnn>
3. Choose text-to-video-and-audio, keyframe conditioning, or multimodal-reference mode. Set the resolution, frame count, and output path for the required clip.  
   — <https://github.com/nihui/h3-ncnn-vulkan>
4. Before a large render, run the documented memory estimate with explicit RAM and VRAM budgets. Use those same budgets for generation.  
   — <https://github.com/nihui/h3-ncnn-vulkan>

## Best practices

- Download only the model files needed for the chosen workflow first. Keyframe and reference modes need additional assets beyond the base text-to-video-and-audio set.  
  — <https://github.com/nihui/h3-ncnn-vulkan>
- Keep the fixed-build files. The runtime uses them to validate prepared modulation banks and compute other schedules.  
  — <https://github.com/nihui/h3-ncnn-vulkan>
- Set H3\_WEIGHT\_TMPDIR to a disk-backed location with tens of GiB free when streamed weights must page to disk.  
  — <https://github.com/nihui/h3-ncnn-vulkan>
- Use the modulation bank matching the selected workflow and reference modalities. Use a current executable when loading portable banks across machines.  
  — <https://huggingface.co/nihui-szyl/h3-ncnn>

## Superseded by this

- The 20261127 release workflow behavior is superseded by the 20261201 published release package. The earlier release note records a correction to version formatting and draft status.  
  — <https://github.com/nihui/h3-ncnn-vulkan/releases>

## Still unknown

- The supplied Hugging Face h3 tree URL was inaccessible through this research surface. The model-card root was used instead.
- No qualifying first-hand practitioner report about h3-ncnn-vulkan itself was found, so community\_views is empty.
- Published benchmark figures are project measurements on specified GPUs and configurations, not independent performance validation.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/nihui/h3-ncnn-vulkan | nihui/h3-ncnn-vulkan — MiniMax-H3 ncnn Vulkan | 2026-12-03 |
| https://github.com/nihui/h3-ncnn-vulkan/releases | Releases · nihui/h3-ncnn-vulkan | 2026-12-03 |
| https://github.com/nihui/h3-ncnn-vulkan/releases/tag/20261201 | Release 20261201 · nihui/h3-ncnn-vulkan | 2026-12-03 |
| https://huggingface.co/nihui-szyl/h3-ncnn | nihui-szyl/h3-ncnn — MiniMax H3 for ncnn Vulkan | 2026-12-03 |
| https://comfyui-wiki.com/zh/news/2026-12-01-h3-ncnn-vulkan | 任意 Vulkan GPU 运行 MiniMax H3：无需 CUDA、PyTorch 与 Python | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:h3-ncnn-vulkan, thread h3-ncnn-vulkan-release-line, 2 dated events 2026-11-27 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:835bb5e98c291bb77e240d543557194c3c9d8f5080ff06dc7beeba9da07f6fda -->
# 2026-12-02 — H3 Ncnn Vulkan adds a native Vulkan path for MiniMax-H3

H3 Ncnn Vulkan is a native Vulkan runtime for MiniMax-H3 video and stereo-audio generation on local machines.

Release 20261201 provides a standalone ncnn/Vulkan runtime and converted MiniMax-H3 weights. The documented text workflow needs about 128 GB of model files. The complete model folder is about 206 GB.

### Usage and practices

- Download a platform package or build from source. Put the model directory beside the executable; the default model path is models/h3. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Download only the converted files needed for the selected workflow. Start with the documented text-to-video-and-audio subset. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Run the executable with a prompt, output size, frame count, output path, and optional workflow, keyframe, reference, seed, or Vulkan-device options. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Run --estimate-memory with explicit RAM and VRAM budgets before a larger generation. Then run the same parameters without that flag. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Start with the smallest documented workflow-specific download. Do not begin with the full approximately 206 GB model folder. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Set H3\_WEIGHT\_TMPDIR to a disk-backed location with tens of GiB free when weight streaming is needed. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Treat rough modes as a speed-quality trade-off. They reuse K/V data and can change movement and sound. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Use a matching portable modulation bank for the workflow and reference modalities. Keep the fixed-build files because the runtime validates them and regenerates modulations from them. [Source](https://huggingface.co/nihui-szyl/h3-ncnn)

### Additional evidence

- 2026-12-02: Release 20261201 is the latest GitHub release and follows release 20261127. The repository documents Linux x86-64, macOS universal, and Windows x86-64 packages. The runtime README identifies MiniMax-H3 support for video plus stereo-audio generation. [Source](https://github.com/nihui/h3-ncnn-vulkan/releases)
- 2026-12-02: The runtime documentation narrows the scope. The default text-to-video-and-audio model subset is about 128 GB, first/last-frame support adds about 2.9 GB, and the complete model folder is about 206 GB. Converted weights remain subject to the MiniMax H3 Community License, not the source-code Apache-2.0 license. [Source](https://github.com/nihui/h3-ncnn-vulkan)

### Subsequent developments

- 2026-11-27: Release 20261127 was published with five assets before the later 20261201 release. Its visible release note concerns release-version formatting and draft status. [Source](https://github.com/nihui/h3-ncnn-vulkan/releases)

### Superseded guidance (retained for history)

- 2026-12-01: Release 20261127 is the current project release. [Source](https://github.com/nihui/h3-ncnn-vulkan/releases)

### Limits and open questions

- No qualified practitioner report with a reproducible hardware configuration was found. The repository's speed comparisons are therefore not generalized into a hardware-independent recommendation.
- The public documentation says that more features and optimizations are in progress. Confirm exact support for unlisted MiniMax-H3 workflows against the current README before deployment.


<!-- Retained base: c513a3f3803cf2b7987f23dc82391f85a713b4c8; article blob: 203b2ce90f3d7a4866473b67e72d425996800605 -->
