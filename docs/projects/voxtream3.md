---
title: "Voxtream3"
category: "projects"
date: 2026-12-07
tags: ["project", "voxtream3", "voxtream3-model-release"]
aliases: ["Voxtream3"]
---

# Voxtream3

VoXtream3 is a zero-shot streaming text-to-speech model for developers who need local multilingual speech generation.

**Development line:** project:voxtream3 · thread voxtream3-model-release  
**Last event:** 2026-12-07 · 1 dated since 2026-12-07 · **Researched:** 2026-12-08 · confidence: high

## What it is

VoXtream3 is a zero-shot, full-stream text-to-speech model for local multilingual speech generation. It takes a short voice prompt and streams text and audio. It supports cross-language prompting and adjustable speech rate.

The public configuration needs about 3 GB of VRAM. GGUF inference runs in real time on one CPU core. Code is MIT, model weights are CC BY-NC 4.0.

It fits local research, demos and non-commercial prototypes, once voice consent and licensing are checked.

## Development line

- **2026-12-07 — VoXtream3 streaming multilingual TTS model released on arXiv.** VoXtream3 is a zero-shot streaming text-to-speech model covering 80 languages. It was posted to arXiv on 2026-12-07. A hybrid head generates the 32 Mimi codec codebooks in four steps per frame. Text is represented as IPA phonemes, split into shared root phonemes and attributes. Reported results: character error rate below 10% in 71 of 72 FLEURS languages, 11x faster than real time, and 20 ms first-packet latency on a consumer GPU. Code and model weights are linked from the source.
  - The technical report gives a 0.47B-parameter model trained on 103.3k hours of speech. Training has two stages: English initialization from VoXtream2.5, then multilingual training with the acoustic side frozen. (2026-12-04) — <https://arxiv.org/abs/2612.07804>
  - The public release keeps MIT-licensed code apart from CC BY-NC 4.0 model weights. The repository documents 3 GB VRAM for the model, and another 2 GB when prompt enhancement is enabled. (2026-12) — <https://github.com/herimor/voxtream>

## What changed

VoXtream3 is now the current public configuration in the VoXtream family. It replaces the repository default previously used for VoXtream2.5. It adds 80-language support, a factored multilingual phoneme representation, a hybrid codec head, longer five-minute generation limits, and CPU-oriented GGUF inference.

## How to use this

1. Install eSpeak NG and use Python 3.10 or later. Then install the released package with `pip install voxtream==0.3.0`.
  — <https://github.com/herimor/voxtream>
2. Prepare a 3-15 second voice prompt; audio beyond 20 seconds is trimmed. Provide the text and a language code such as `de` or `cmn`.
  — <https://github.com/herimor/voxtream>
3. Run the `voxtream` CLI for file output. Pass `--full-stream` when text arrives incrementally and audio frames must come out during generation.
  — <https://github.com/herimor/voxtream>
4. For CPU deployment, use the supplied GGUF components through llama.cpp. The first run downloads weights and warms the model graph.
  — <https://huggingface.co/herimor/voxtream3>

## Best practices

- Get consent before synthesizing a person's voice; the project prohibits non-consensual speech generation.
  — <https://github.com/herimor/voxtream>
- Set the text language explicitly for non-English input, and keep prompts within the documented 3-15 second range.
  — <https://github.com/herimor/voxtream>
- Count the first-run download and warm-up time before measuring latency or deploying an interactive endpoint.
  — <https://github.com/herimor/voxtream>

## Superseded by this

- Use the VoXtream3 default generator configuration, not VoXtream2.5. The repository names VoXtream3 as the latest model and gives its release as December 2026.
  — <https://github.com/herimor/voxtream>

## Still unknown

- No independent practitioner report evaluating VoXtream3 was found in the public sources reviewed.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2612.07804 | VoXtream3: Efficient Streaming Multilingual TTS | 2026-12-08 |
| https://github.com/herimor/voxtream | GitHub - herimor/voxtream: VoXtream is a Multilingual Full-Stream Zero-shot TTS model with Extremely Low Latency and Speaking rate Control | 2026-12-08 |
| https://huggingface.co/herimor/voxtream3 | herimor/voxtream3 | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:voxtream3, thread voxtream3-model-release, 1 dated events 2026-12-07 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
