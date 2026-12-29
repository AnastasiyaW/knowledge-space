---
title: "Qwen4-35B-A3B Cyber"
category: "projects"
date: 2026-12-09
tags: ["project", "qwen4-35b-a3b-cyber", "qwen4-35b-a3b-cyber-release"]
aliases: ["Qwen4-35B-A3B Cyber"]
---

# Qwen4-35B-A3B Cyber

Qwen4-35B-A3B Cyber is a community build of Qwen4-35B-A3B for authorized security research and local security work.

**Development line:** project:qwen4-35b-a3b-cyber · thread qwen4-35b-a3b-cyber-release  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Qwen4-35B-A3B Cyber is a community adaptation of Qwen4-35B-A3B for authorized cybersecurity research and local security workflows. It ships as BF16 weights, GGUF quantizations, a vision projector and a GGUF LoRA. Qwen4-35B-A3B is a MoE model with 35B total parameters and 3B active. It runs locally. Its benchmark results come from the publisher and nobody has validated them independently.

## Development line

- **2026-12-09 — Cybersecurity modification of Qwen4-35B-A3B released.** A modified Qwen4-35B-A3B for cybersecurity tasks came out in GGUF and LoRA formats. The developers say it matches the original model's performance. They also say they tested it on long-running tasks to avoid endless loops and repetitions.
- **2026-12-09 — Uncensored Cyber-Security Variant of Qwen4-35B-A3B Released.** A community variant of Qwen4-35B-A3B with refusals removed, meant for authorized security testing, was announced. It is a Q4\_K\_M GGUF (about 30 GB) plus a LoRA of roughly 74 MB, under Apache 2.0. The poster gives refusal-rate and benchmark figures from small samples (24 to 200 prompts). They are self-reported and unverified.
- **2026-12-09 — other reporting on this date.**
  - The release is based on Qwen/Qwen4-35B-A3B in BF16, with 35B total parameters and 3B active MoE parameters. The related repository lists six ready-to-run GGUF quantization families and a 74 MB LoRA. (undated) — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber>
  - The GGUF model card says refusal behavior was reduced on purpose for authorized technical-security work. It warns against deploying the model unfiltered to untrusted end users. (undated) — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF>

## What changed

Public evidence shows one community adaptation, shipped as full BF16 weights, standalone GGUF quantizations and a LoRA. The two same-day entries cannot be shown to be separate development steps.

## How to use this

1. Install llama.cpp. Then run the Q4\_K\_M GGUF locally with the repository identifier, or download the GGUF and the vision projector first.
  — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF>
2. To get a local OpenAI-compatible endpoint, start llama-server with the Q4\_K\_M GGUF, the supplied mmproj file and a suitable context setting.
  — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF>
3. If a compatible stock Qwen4-35B-A3B GGUF is already installed, load the supplied Cyber LoRA with llama-server. That saves downloading a standalone Cyber quantization.
  — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF>

## Best practices

- Use it only for authorized assessments, lab simulations, detection engineering or other controlled security work. Do not expose its reduced-refusal behavior directly to untrusted users.
  — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF>
- Leave a large completion budget for hard prompts. The publisher reports that some responses in its small smoke test reached a 3,072-token cap.
  — <https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The two same-day entries share one public URL and date but differ in emphasis. Public evidence does not show whether they are separate announcements or duplicate coverage of one release.
- The model-card benchmark, refusal-rate, latency and loop claims are publisher-reported. They were not independently reproduced.
- No dated public source was found that establishes a later revision, replacement or superseding guidance for this release.
- No qualified Simplified Chinese source about this specific community release was found.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber-GGUF | sergiogmn/Qwen4-35B-A3B-Cyber-GGUF · Hugging Face | 2026-12-10 |
| https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber | sergiogmn/Qwen4-35B-A3B-Cyber · Hugging Face | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:qwen4-35b-a3b-cyber, thread qwen4-35b-a3b-cyber-release, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
