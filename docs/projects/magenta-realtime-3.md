---
title: "Magenta RealTime 3"
category: "projects"
date: 2026-12-09
tags: ["magenta-realtime", "magenta-realtime-3", "project"]
aliases: ["Magenta RealTime 3"]
---

# Magenta RealTime 3

**Development line:** project:magenta-realtime-3 · thread magenta-realtime  
**Last event:** 2026-12-09 · 6 dated since 2026-12-08 · **Researched:** 2026-12-10 · confidence: high

## What it is

Magenta RealTime 3 is a local 2.3B-parameter model for musicians and developers that generates live accompaniment from an audio stream.

- Audio-to-audio streaming.
- Style prompts, as text or as audio.
- Role controls: bass, drums or other roles.

It emits 40 ms stereo 48 kHz frames. It fits interactive accompaniment. It has not been evaluated as a replacement for offline full-song generation.

## Development line

- **2026-12-08 — Magenta RealTime 3 update.** Google publicly introduced Magenta RealTime 3 as an open-weights local model. It does full-duplex live accompaniment from an incoming audio stream.
- **2026-12-08 — Magenta RealTime 3 update.** The `magenta-rt` 3.0.0 source distribution and universal Python wheel were published through PyPI Trusted Publishing. They carry provenance for the Magenta repository.
- **2026-12-09 — Magenta RealTime 3 released as new version of Google's music generator.** Magenta RealTime 3, a new version of Google's music generation model, was announced. It has 2.3B parameters and streams full-duplex on Apple Silicon. It has a 320 ms look-ahead for latency compensation, style and role controls (accompaniment, layer, counterpoint) and an 8-bit quantized C++/MLX engine. Model and demo links were provided.
- **2026-12-09 — Magenta RealTime 3 music accompaniment model released.** Magenta RealTime 3, a new version of Google's music generation model, was announced. It has 2.3B parameters and streams full-duplex accompaniment on Apple Silicon. It has a 320 ms look-ahead, style and role controls, 40 ms frames, 8-bit quantization and a C++ and MLX engine. Links to the Hugging Face model, GitHub repository and demo space were included.
- **2026-12-09 — Magenta RealTime 3 music generation model released.** A new version of Google's Magenta RealTime music generator, Magenta RealTime 3, was announced. It has 2.3B parameters and streams full-duplex on Apple Silicon. It has style and role control and a 320 ms look-ahead for latency compensation. Code and model links were shared.
- **2026-12-09 — Google releases Magenta RealTime 3 real-time accompaniment model.** Google released Magenta RealTime 3 (MRT3), a full-duplex real-time musical accompaniment model. It takes live stereo 48 kHz audio input. The release includes CC-BY-4.0 weights, Apache 2.0 licensed code with a C++/MLX engine, a Python CLI and the HelloA2A macOS app. The 2.3B Depthformer uses a 320 ms look-ahead. Its 8-bit MLX export is 2.56 GB.
- **2026-12-09 — other reporting on this date.**
  - The release is specifically audio-to-audio. An instrument, a hummed melody or DAW output can become the live control signal, not only a style or MIDI control. (2026-12-08) — <https://magenta.tensorflow.org/magenta-realtime-3>
  - The stated 320 ms look-ahead is an eight-frame causal offset. It turns pipeline delay into a fixed latency budget, so output can align with the input. (2026-12-08) — <https://magenta.tensorflow.org/magenta-realtime-3>
  - The model card calls MRT3 a 2.3B streaming encoder-decoder. The encoder reads input-audio, style, role and guidance tokens. The decoder emits accompaniment tokens. (2026-12-08) — <https://huggingface.co/google/magenta-realtime-3>
  - The primary announcement is dated 2026-12-08, so this release was publicly introduced the previous day. (2026-12-08) — <https://magenta.tensorflow.org/magenta-realtime-3>

## What changed

2026-12-08 — Magenta introduced MRT3 as an open-weights local audio-to-audio accompaniment model. The primary live control path moves from MRT2's MIDI-oriented workflow to live audio input. Text and audio style controls stay.

2026-12-08 — The `magenta-rt` 3.0.0 Python package was published with signed provenance tied to the Magenta RealTime repository.

## How to use this

1. Create a Python 3.12 virtual environment and install `magenta-rt[mlx]` on an Apple Silicon Mac. Elsewhere, use the JAX backend for offline or batch work.
  — <https://magenta.github.io/magenta-realtime/installation.html>
2. Download the shared MusicCoCa and SpectroStream resources with `mrt models init --a2a`. Then download `mrt3_base` with `mrt models download mrt3_base --a2a`.
  — <https://magenta.github.io/magenta-realtime/audio_to_audio.html>
3. Generate an accompaniment from a WAV file with `mrt mlx generate --input-audio song.wav --prompt "flute" --role bass -o out.wav`.
  — <https://magenta.github.io/magenta-realtime/audio_to_audio.html>
4. For a continuous application, pass the returned `A2AStreamState` into each next `generate()` call and supply 48 kHz audio chunks. Prompts, role and guidance can change between chunks.
  — <https://magenta.github.io/magenta-realtime/audio_to_audio.html>

## Best practices

- Use `mrt3_base` for real-time streaming only on a supported Apple Silicon Pro or Max machine. If the device cannot generate faster than playback, use offline inference.
  — <https://github.com/magenta/magenta-realtime>
- Start with the published defaults: temperature 1.0, top-k 30, style guidance 1.4, audio guidance 0.6, role guidance 3.6. Then adjust for the input and the musical role you want.
  — <https://huggingface.co/google/magenta-realtime-3>
- Wear headphones with the supplied live-input example, so the microphone does not feed back. Before a live session, check latency on the intended Mac with the project's benchmark.
  — <https://magenta.github.io/magenta-realtime/audio_to_audio.html>

## What practitioners say

- One community developer reports that an early CUDA audio.cpp implementation used less peak VRAM than the official Python/JAX path in its own 20-second tests. This is an unofficial implementation result, not a vendor benchmark. (2026-12-10)
  — <https://www.reddit.com/r/LocalLLaMA/comments/1ygxb0l/new_music_model_googlemagentarealtime3_hugging/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Google says MRT3 evaluation metrics and results will come in a forthcoming technical report. The reviewed release materials contain no official quality benchmark.
- The reviewed materials document real-time MRT3 on supported Apple Silicon machines. They document offline Python inference on Apple Silicon or NVIDIA GPUs. They do not document official real-time MRT3 support on Windows or NVIDIA hardware.

## Sources

| source | title | read |
|---|---|---|
| https://magenta.tensorflow.org/magenta-realtime-3 | Magenta RealTime 3: A Full-Duplex Live Accompaniment Model | 2026-12-10 |
| https://huggingface.co/google/magenta-realtime-3 | google/magenta-realtime-3 · Hugging Face | 2026-12-10 |
| https://github.com/magenta/magenta-realtime | GitHub - magenta/magenta-realtime: Magenta RealTime: An Open-Weights Live Music Model | 2026-12-10 |
| https://magenta.github.io/magenta-realtime/installation.html | Installation — Magenta RealTime | 2026-12-10 |
| https://magenta.github.io/magenta-realtime/audio_to_audio.html | Audio-to-audio (A2A) — Magenta RealTime | 2026-12-10 |
| https://pypi.org/project/magenta-rt/ | magenta-rt · PyPI | 2026-12-10 |
| https://www.reddit.com/r/LocalLLaMA/comments/1ygxb0l/new_music_model_googlemagentarealtime3_hugging/ | New music model: google/magenta-realtime-3 · Hugging Face : r/LocalLLaMA | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:magenta-realtime-3, thread magenta-realtime, 6 dated events 2026-12-08 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
