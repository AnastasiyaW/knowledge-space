---
title: "Wearact"
category: "projects"
date: 2026-12-11
tags: ["project", "wearact", "wearact-virtual-tryon-release"]
aliases: ["Wearact"]
---

# Wearact

WearAct is a Wan2.2-5B video virtual try-on model for developers who need to change the outfit in a source video.

**Development line:** project:wearact · thread wearact-virtual-tryon-release  
**Last event:** 2026-12-11 · 5 dated since 2026-12-08 · **Researched:** 2026-12-12 · confidence: high

## What it is

WearAct is a causal video virtual try-on framework for developers, built on Wan2.2-5B. It takes a source video and a garment image and streams the video with the new outfit. It can handle supported garment interactions without action-specific prompts. The open checkpoint is WearAct-480p, while the hosted demo runs at 720p. The reported full-speed setup uses five GPUs. Benchmark and performance numbers are the authors' own until someone reproduces them.

## Development line

- **2026-12-08 — Wearact update.** The technical report was submitted to arXiv. It introduces the framework and WearAct-Bench, which measures garment fidelity, long-term consistency and interaction correctness.
- **2026-12-09 — Wearact update.** The project released the WearAct-480p checkpoint, unified inference code, benchmark code and web-studio code. WearAct-Bench went up on Hugging Face and ModelScope. A 720p hosted interactive demo came with it.
- **2026-12-11 — WearAct real-time video virtual try-on model released.** The Taobao/Tmall algorithm products team announced WearAct, a video virtual try-on model built on Wan2.2-5B. It reports about 35 fps at 480p with roughly 537 ms latency on five GPUs. It handles gestures without prompts. On the authors' benchmark it scores 91.12 against 84.84 for Decart Lucy. Links to code and Hugging Face weights are given.
- **2026-12-11 — WearAct virtual try-on model for video released.** WearAct was announced as a virtual try-on model for video, built on Wan2.2-5B. It changes clothing with about 0.5 s latency and reports 35 FPS at 480p on five GPUs. On its own benchmark it claims 91.12 versus 84.84 for Decart Lucy. Code and Hugging Face weights were linked.
- **2026-12-11 — WearAct real-time virtual try-on video model released.** WearAct was announced as a virtual try-on model for video, built on Wan2.2-5B. It reports real-time generation: about 35 fps at 480p and 537 ms latency on five GPUs. It edits by gesture. It reports a benchmark score of 91.12 versus 84.84 for Decart Lucy. Code and a 480p Hugging Face model were linked.
- **2026-12-11 — other reporting on this date.**
  - The repository says the released local checkpoint is WearAct-480p, not the 720p model behind the hosted demo. It also records a fix for ignored causal-window and tokencat\_y\_timestep\_zero settings. Earlier clones may show inference errors, color drift or face drift until updated. (2026-12-11) — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
  - The project describes WearAct as a causal streaming model built on Wan2.2-5B and names WearAct-480p as the released local checkpoint. The same-day repository update fixes ignored configuration settings that could degrade inference. (2026-12-11) — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
  - The release is more than weights. The repository has streaming inference, benchmark and web-studio code. It also notes a same-day repair to configuration initialization that affected causal settings. (2026-12-11) — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
  - The paper says WearAct takes a generic try-on instruction, and no action-specific prompt is provided. (2026-12-08) — <https://arxiv.org/abs/2612.13700>

## What changed

The public release came in steps. First a technical report and project page. Then the WearAct-480p checkpoint, unified inference, benchmark and web-studio code, WearAct-Bench, and a separate 720p hosted demo. The repository later corrected a configuration initialization bug. It ignored causal-window settings and could cause inference errors or degraded output.

## How to use this

1. Clone the repository, create its Python 3.11 environment, and install CUDA-matched PyTorch and the listed dependencies.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
2. Download both Wan2.2-TI2V-5B base components and the WearAct-480p checkpoint into the documented weights layout.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
3. Run inference/main.py with a source video, a garment reference image, a prompt, the base-model path and the WearAct checkpoint. The bundled 15-second examples give a starting set of inputs.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
4. For interactive use, launch demo/run.sh. Single-GPU mode gives a lightweight 480p setup. The documented five-GPU mode is the reported full-speed configuration.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>

## Best practices

- Use the released 480p checkpoint for local reproduction. It is not the 720p model behind the hosted demo.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
- Install flash-attn only as an optional speedup. The documented inference and demo path can use PyTorch SDPA instead. Keep ffmpeg available when running benchmark scoring.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
- Pull the latest repository revision before diagnosing quality regressions. The December 11 fix corrects causal configuration settings that were ignored before.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>
- Generate and score separately. The published scoring command needs a Gemini API key and sends outputs through the selected VLM evaluator.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>

## Superseded by this

- Earlier guidance to use an unupdated clone is obsolete, because WanDiffusionWrapper ignored the causal-window and tokencat\_y\_timestep\_zero settings.
  — <https://github.com/TaobaoTmall-AlgorithmProducts/wearact>

## Still unknown

- The public materials do not show independent reproduction of the reported throughput, latency or benchmark scores.
- The repository describes a five-GPU full-speed deployment and a single-GPU lightweight mode. It gives no comparable measured single-GPU throughput in the reviewed material.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/TaobaoTmall-AlgorithmProducts/wearact | GitHub - TaobaoTmall-AlgorithmProducts/wearact | 2026-12-12 |
| https://github.com/TaobaoTmall-AlgorithmProducts/wearact/blob/main/README_zh.md | wearact/README\_zh.md at main · TaobaoTmall-AlgorithmProducts/wearact · GitHub | 2026-12-12 |
| https://arxiv.org/abs/2612.13700 | WearAct: Streaming, High-Quality and Interactive Video Virtual Try-On | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:wearact, thread wearact-virtual-tryon-release, 5 dated events 2026-12-08 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
