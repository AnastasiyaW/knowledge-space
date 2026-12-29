---
title: "Sophon-Realtime v2"
category: "projects"
date: 2026-12-09
tags: ["project", "sophon-realtime-release-line", "sophon-realtime-v2"]
aliases: ["Sophon-Realtime v2"]
---

# Sophon-Realtime v2

Sophon-Realtime v2 is an Apache-2.0 full-duplex voice model for developers, with support for OpenAI-Realtime-style clients.

**Development line:** project:sophon-realtime-v2 · thread sophon-realtime-release-line  
**Last event:** 2026-12-09 · 3 dated since 2026-11-16 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Sophon-Realtime v2 is a full-duplex audio-language release. It listens, produces speech and keeps a private reasoning stream. The released system is 29B, with 27B in the audio-language model. It runs locally or through its hosted interface. Its performance claims are mostly self-reported, in a technical preprint and project materials.

## Development line

- **2026-11-16 — Sophon-Realtime v2 update.** Sophon-Realtime v2 was publicly described as in training. Thinking while speaking was planned as the main change, and release was targeted for roughly ten days later.
- **2026-12-08 — Sophon-Realtime v2 update.** Sophon-Realtime v2.0.0 was released alongside the unchanged v1 family, with 29B, 4-bit and MLX builds. It adds a parallel thinking stream and streamed thought events.
- **2026-12-09 — Sophon-Realtime v2 introduces anchor-producer full-duplex voice architecture.** An arXiv preprint \(2612.12517\) describes Sophon-Realtime v2 as a single 27B full-duplex audio-language model that reasons privately while speaking. A commitment policy raises spoken answer accuracy on Big Bench Audio from 83.1% to 97.6%. The authors report a released 29B system with weights, code and evaluation scripts under Apache-2.0.
  - The preprint separates the 97.6% commitment-policy result from the released system's 97.1% score, which is judged on speech actually produced. It identifies a single 27B audio-language model inside the released 29B system. Weights, code and evaluation scripts are released under Apache-2.0. (2026-12-08) — <https://arxiv.org/abs/2612.12517>
  - The open-package update adds tool calling, Live mode, vision, zero-shot voice cloning, half-duplex typed input and chat completions to the v2 29B and 4-bit packages. It requires duplexjev-vllm 0.6.0. (2026-12-09) — <https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md>

## What changed

Sophon-Realtime v2 adds an anchor-producer architecture. A private reasoning role feeds a spoken role. A commitment policy delays numbers and conclusions until the reasoning supports them.

## How to use this

1. Choose the deployment target. The full model needs one 80 GB GPU, the 4-bit build one 32 GB GPU, and the MLX build about 23 GB of Apple-silicon memory.
  — <https://github.com/adventists-ai/sophon-realtime>
2. Download the matching v2 weights and create the documented Python 3.12 environment. Install the pinned vLLM, vLLM-Omni and duplexjev-vLLM dependencies.
  — <https://github.com/adventists-ai/sophon-realtime>
3. Start the supplied service. Connect an OpenAI-Realtime-style client to the documented WebSocket endpoint, or use the included audio client example.
  — <https://github.com/adventists-ai/sophon-realtime>
4. For voice flows with tools, declare the tools through the documented gateway. Test the wait-for-decision behavior before deployment.
  — <https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md>

## Best practices

- Evaluate the spoken output, not only an internal reasoning trace. The paper measures the commitment policy on 1,000 Big Bench Audio questions and reports a latency trade-off.
  — <https://arxiv.org/abs/2612.12517>
- Keep the documented dependency version for the v2 open package, duplexjev-vllm 0.6.0. Use the build that matches the GPU or Apple-silicon memory you have.
  — <https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md>
- Treat tool calling as turn-management configuration. With tools declared, the gateway waits for a decision and emits a brief spoken status. It then creates a new response from the tool result.
  — <https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md>

## What practitioners say

- One voice-agent practitioner reports RAM bandwidth as a latency constraint on a DGX Spark. They ask for a smaller or swappable-backbone option. This is a hardware-fit concern, not a verified model comparison. (2026-12-09)
  — <https://www.reddit.com/r/speechtech/comments/1ygctq1/sophonrealtime_v2_openweight_29b_fullduplex_voice/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The preprint reports 97.6% for a commitment-policy experiment and 97.1% for released-system spoken output. Project materials report nearby but different values. The public materials do not fully reconcile every evaluation configuration.
- Independent public evidence for production latency, concurrency, safety behavior and task quality outside the project evaluations was not found.
- The project materials are still changing after release. Check package features and model claims against the current changelog before deployment.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2612.12517 | Speak Early, Commit Late: An Anchor-Producer Architecture for Thinking While Speaking in a Full-Duplex Voice Model | 2026-12-10 |
| https://github.com/adventists-ai/sophon-realtime | GitHub - adventists-ai/sophon-realtime: Open full-duplex voice models that hear your tone and speak with one. | 2026-12-10 |
| https://github.com/adventists-ai/sophon-realtime/blob/main/CHANGELOG.md | sophon-realtime/CHANGELOG.md at main | 2026-12-10 |
| https://github.com/adventists-ai/sophon-realtime/blob/main/README_CN.md | sophon-realtime/README\_CN.md at main | 2026-12-10 |
| https://github.com/adventists-ai/sophon-realtime/issues/6 | \[Feature Request\] Consider Qwen3.8-27B and Future Qwen4 Backbones for Sophon-Realtime · Issue \#6 | 2026-12-10 |
| https://www.reddit.com/r/speechtech/comments/1ygctq1/sophonrealtime_v2_openweight_29b_fullduplex_voice/ | Sophon-Realtime v2: open-weight 29B full-duplex voice model that thinks while it talks. 97.1 on Big Bench Audio, runs on one GPU | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:sophon-realtime-v2, thread sophon-realtime-release-line, 3 dated events 2026-11-16 → 2026-12-09.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above say what is obsolete.
