---
title: "NCM-based Russian TTS model"
category: "projects"
date: 2026-12-09
tags: ["ncm-russian-tts", "ncm-russian-tts-open-model", "project"]
aliases: ["NCM-based Russian TTS model"]
---

# NCM-based Russian TTS model

NCM-based Russian TTS model (Mat-TTS v2) is a Russian 24 kHz text-to-speech model for local synthesis and short-reference voice cloning.

**Development line:** project:ncm-russian-tts · thread ncm-russian-tts-open-model  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Mat-TTS v2 is for developers who need local Russian speech synthesis or voice cloning from a short reference. It does the following:

- Studio voices: deterministic output.
- Zero-shot cloning: works without a reference transcript.
- CPU inference: runs through ONNX.
- Stress control: manual stress markers.

A generated chunk is about 13.6 seconds long before automatic sentence splitting. The model is Russian-only and experimental, but usable in practice. Its published quality figures come from a small benchmark run by the author.

## Development line

- **2026-12-09 — First open NCM-architecture TTS model for Russian speech.** A developer published the first open text-to-speech model built on the Next-Concept Modeling architecture. Stanford Hazy Research introduced that architecture for fast parallel text generation. Here it is adapted to synthesize Russian speech via multi-scale Residual VQ-VAE.
- **2026-12-09 — First open TTS model built on the NCM architecture for Russian speech.** A write-up describes the first open text-to-speech model using the Next-Concept Modeling (NCM) architecture. It adapts an approach introduced by Stanford Hazy Research for text generation to Russian speech synthesis via multiscale Residual VQ-VAE.
- **2026-12-09 — other reporting on this date.**
  - The release is named Mat-TTS v2. Its model card lists 1,110.7 hours of Russian training audio and 168 deterministic studio-narrator voices. It also lists optional 3-10 second reference-audio cloning without a transcript, and a 584 MB ONNX INT8-hybrid CPU bundle. (2026-12-09) — <https://habr.com/ru/articles/1117840/>

## What changed

Mat-TTS v2 is documented as the successor to Mat-TTS v1. It combines a multiscale NCM generator with a Conditional Flow Matching decoder and a Vocos vocoder.

## How to use this

1. Clone the model repository and install its requirements. Install a CUDA-compatible PyTorch build first when using a GPU.
  — <https://huggingface.co/matreek/mat-tts-v2>
2. For a deterministic studio voice, run infer.py with a precision setting, text, a voice seed, gender, and an output WAV path.
  — <https://huggingface.co/matreek/mat-tts-v2>
3. For cloning, pass a clean 3-10 second single-speaker reference through --ref-wav. No reference transcript is needed.
  — <https://huggingface.co/matreek/mat-tts-v2>
4. For a CPU deployment without PyTorch, run onnx/infer\_onnx.py with the ONNX bundle and the ONNX Runtime dependencies.
  — <https://huggingface.co/matreek/mat-tts-v2>

## Best practices

- Put explicit '\+' stress markers on ambiguous Russian words. For difficult diction, raise n\_candidates to 4-6 when latency permits.
  — <https://huggingface.co/matreek/mat-tts-v2>
- Keep speed at the default 1.0, because values below 0.9 can introduce unnatural pauses.
  — <https://huggingface.co/matreek/mat-tts-v2>
- Use a clean, dry, single-speaker 3-10 second reference clip. Music, reverb and clipping reduce cloning fidelity.
  — <https://huggingface.co/matreek/mat-tts-v2>
- Clone a voice only with consent, in line with the OpenRAIL responsible-use terms of the model weights.
  — <https://huggingface.co/matreek/mat-tts-v2>

## What practitioners say

- One practitioner reports that the design keeps CPU inference usable and allows cloning without a transcript. It also makes explicit quality-speed compromises and leaves style control unresolved. (2026-12-09)
  — <https://habr.com/ru/articles/1117840/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent benchmark or third-party reproduction was found. The published latency and quality figures are the author's own measurements on a 10-sentence suite.
- The model-card page shows no stable publication date, so the exact release timestamp cannot be established from it.
- The two dated entries point to the same public article on the same date. They look like duplicates, not separate development steps.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/articles/1117840/ | Первая открытая TTS-модель на архитектуре NCM: перенос подхода Стэнфорда в синтез русской речи | 2026-12-10 |
| https://huggingface.co/matreek/mat-tts-v2 | matreek/mat-tts-v2 · Hugging Face | 2026-12-10 |
| https://github.com/HazyResearch/ncm | GitHub - HazyResearch/ncm: NCM: Next Concept Modeling | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:ncm-russian-tts, thread ncm-russian-tts-open-model, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
