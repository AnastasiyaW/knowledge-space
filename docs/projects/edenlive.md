---
title: "EdenLive"
category: "projects"
date: 2026-12-09
tags: ["edenlive", "edenlive-release", "project"]
aliases: ["Edenlive"]
---

# EdenLive

**Development line:** project:edenlive · thread edenlive-release  
**Last event:** 2026-12-09 · 2 dated since 2026-10-18 · **Researched:** 2026-12-10 · confidence: high

## What it is

EdenLive is a generative renderer for developers who keep game or simulation state in an upstream program. It converts that program's reference video into stylized output.

Abilities:

- Proxy or recorded-video conditioning
- Target-first-frame appearance control
- Text-prompt guidance
- Offline inference
- Real-time streaming

The authors report more than 24 FPS at 720p on one GPU. It is an open research implementation, and it needs substantial hardware and deployment effort.

## Development line

- **2026-10-18 — Edenlive update.** EdenLive was released as open source. It comes with 5B and 14B weights in bidirectional and few-step chunk-wise autoregressive variants. The release also has real-time streaming inference code, EdenGolem v0.1, and a prompt-to-game frontend.
- **2026-12-09 — EdenLive real-time generative video renderer announced.** On 2026-12-09, an arXiv preprint 2612.11880v1 introduced EdenLive, a real-time generative video renderer for the Project Eden series. It renders stylized video from reference videos of varying geometric granularity. It uses a few-step chunk-wise autoregressive model with a one-chunk lookahead serving pipeline. It reports 720P generation at over 24 FPS on a single GPU.
  - The paper takes a reference video, a target first frame and a text prompt as input. The upstream program keeps the game logic and world state, and EdenLive renders the video. The paper also names a vision encoder for heterogeneous references and a one-chunk-lookahead serving pipeline. (2026-12-07) — <https://arxiv.org/abs/2612.11880>

## What changed

EdenLive splits explicit upstream state simulation from neural visual rendering. It conditions on a reference video, a target first frame and a text prompt. It streams output through a few-step chunk-wise autoregressive pipeline.

## How to use this

1. Clone the repository, create the documented Python 3.10 environment, and install the pinned real-time and offline inference dependencies.
  — <https://github.com/VAST-AI-Research/EdenLive>
2. Download the EdenLive weights into the repository's model directory.
  — <https://github.com/VAST-AI-Research/EdenLive>
3. Provide a reference video, a target first frame and a text prompt. The reference sets layout and motion, and the other two inputs set appearance.
  — <https://www.tripo3d.ai/research/edenlive>
4. For interactive streaming, configure the real-time service and connect a game-frame source over WebRTC.
  — <https://github.com/VAST-AI-Research/EdenLive>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent benchmark or practitioner report was found to validate the authors' throughput claim.
- The documented real-time setup has material hardware, network relay, model-download and dependency requirements. No hosted general-access service was verified.
- No practitioner discussion with a concrete post-use assessment was found in the reviewed public results.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2612.11880 | EdenLive: Real-Time Generative Rendering from Any Visual Reference | 2026-12-10 |
| https://www.tripo3d.ai/research/edenlive | EdenLive: Real-Time Generative Rendering from Any Visual Reference | 2026-12-10 |
| https://github.com/VAST-AI-Research/EdenLive | GitHub - VAST-AI-Research/EdenLive: Real-time generative rendering for interactive worlds, from any visual reference. | 2026-12-10 |
| https://news.nweon.com/143883 | EdenLive发布：开源实时生成式渲染器，面向交互体验 | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:edenlive, thread edenlive-release, 2 dated events 2026-10-18 → 2026-12-09.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
