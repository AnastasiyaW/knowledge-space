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

<!-- live-update:16209e374ba0647597d94885d9b4dd45c775239184f3ba5a6a5234c9539e544a -->
## 2026-12-11 — Google releases Magenta RealTime 3 for local live accompaniment

Magenta RealTime 3 is a 2.3B open-weights audio-to-audio model. It follows incoming performance audio, with controls for role and style. Google describes a 320 ms prediction window for synchronization.

## 2026-12-11 — Community Windows workflow appears for Magenta RealTime 3

A community Hugging Face package presents a Windows workflow. Upstream documentation supports NVIDIA hardware for offline Python inference. Official real-time streaming support remains limited to selected Apple Silicon Pro or Max systems.

## 2026-12-11 — Magenta RealTime 3 opens local audio-to-audio accompaniment

Magenta RealTime 3 generates synchronized accompaniment locally, from live or recorded audio. It combines SpectroStream, MusicCoCa, and a 2.3B encoder-decoder model.

### Usage and practices

- On Apple Silicon, install the upstream package with its MLX extra. Then initialize the shared MusicCoCa and SpectroStream resources. [Source](https://github.com/magenta/magenta-realtime)
- Download the MRT3 audio-to-audio checkpoint and provide an input audio file. Then choose a style prompt and a target role, such as bass. [Source](https://github.com/magenta/magenta-realtime)
- For live accompaniment, use the Hello A2A example application or the Python live audio-to-audio example. Check first that the machine meets the real-time hardware requirement. [Source](https://github.com/magenta/magenta-realtime)
- Start from the model card's suggested sampling values: temperature 1.0, top-k 30, style guidance 1.4, input-audio guidance 0.6, and role guidance 3.6. Change one control at a time while listening. [Source](https://huggingface.co/google/magenta-realtime-3)
- The role is an accompaniment assignment, not a request for a complete song. Use bass, drums, other, or their documented combinations alongside your own input. [Source](https://huggingface.co/google/magenta-realtime-3)
- Check real-time eligibility before planning a live setup. The maintained compatibility table limits MRT3 streaming to selected Apple Silicon Pro or Max systems. NVIDIA is documented for offline Python inference. [Source](https://github.com/magenta/magenta-realtime)

### What practitioners say

- One Reddit contributor reports that an audio.cpp CUDA implementation used less peak VRAM than official JAX CUDA in the tests they showed. This is community benchmarking, not an upstream compatibility guarantee. (2026-12-12) [Source](https://www.reddit.com/r/StableDiffusion/comments/1ygxcjj/new_music_model_googlemagentarealtime3_hugging/)

### Additional evidence

- 2026-12-11: The official release names the model MRT3, a 2.3B full-duplex audio-to-audio model. It predicts 320 ms ahead to cover processing and I/O delay. [Source](https://magenta.tensorflow.org/magenta-realtime-3)
- 2026-12-11: The upstream repository separates real-time streaming from offline inference. Real-time streaming for MRT3 needs supported Apple Silicon Pro or Max hardware. The Python library can run offline inference on an NVIDIA GPU. The Windows package is therefore a community workflow, not official real-time platform support. [Source](https://github.com/magenta/magenta-realtime)
- 2026-12-11: The model card confirms two licenses: Apache 2.0 for code and CC BY 4.0 for weights. It also names the three components: SpectroStream, MusicCoCa, and a 2.3B encoder-decoder model. [Source](https://huggingface.co/google/magenta-realtime-3)

### Subsequent developments

- 2026-12-08: Google Magenta introduced MRT3 as an open-weights local model for live accompaniment from incoming audio. Style and role can be steered live. [Source](https://magenta.tensorflow.org/magenta-realtime-3)

### Superseded guidance (retained for history)

- 2026-12-08: The advice that MRT3 runs only on Apple hardware is obsolete for offline use. The upstream repository documents offline Python inference on NVIDIA GPUs. Apple Silicon requirements stay for real-time streaming. [Source](https://github.com/magenta/magenta-realtime)
- 2026-12-08: The view that the Magenta RealTime line is controlled only by MIDI, text, or audio prompts is obsolete for MRT3. Live audio is now the control stream for accompaniment. [Source](https://magenta.tensorflow.org/magenta-realtime-3)

### Limits and open questions

- We could not run the community Windows package ourselves. Its claimed live-performance behavior and minimum VRAM requirement are not treated as official compatibility.
- Google has not yet published MRT3 evaluation metrics or the promised technical report. Claims about music quality against other models are unverified.
- The public documentation supports offline NVIDIA inference. It does not establish official Windows real-time streaming support.


<!-- Retained base: 775dda41cbbfb76554c5f70aa53691fbee0adb00; article blob: c81be8fd1dc190cae5d7040d2fe33ca6f294a7f6 -->
