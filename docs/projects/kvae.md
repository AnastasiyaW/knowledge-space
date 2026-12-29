---
title: "KVAE 3.0 tokenizer releases"
category: "projects"
date: 2026-11-30
tags: ["kvae", "kvae-tokenizer-releases", "project"]
aliases: ["Kvae: kvae-tokenizer-releases"]
---

# KVAE 3.0 tokenizer releases

KVAE is Kandinsky Lab’s MIT-licensed tokenizer family for model builders working with image, video and stereo-audio diffusion pipelines.

**Development line:** project:kvae · thread kvae-tokenizer-releases  
**Last event:** 2026-11-30 · 5 dated since 2026-11-26 · **Researched:** 2026-12-01 · confidence: high

## What it is

KVAE 3.0 is a family of variational autoencoders from Kandinsky Lab. It encodes images, video and stereo audio into continuous latents for diffusion pipelines.

The release includes KVAE-2D-3.0, KVAE-3D-3.0 and KVAE-Audio-Stereo. It also includes Python inference code and pretrained weights.

- Video: 4× temporal and 32×32 spatial downsampling.
- Image tokenizer: 85.6M parameters.

KVAE 3.0 is a pipeline component for model builders, not a prompt-to-media application.

## Development line

- **2026-11-26 — Technical report posted.** The KVAE-3.0 technical report was posted on arXiv. It documents latent-alignment tokenizers for image, video and stereo audio. (found in research)
- **2026-11-27 — Release documentation published.** Release documentation and public code-and-weight links were published for the image, video and stereo-audio tokenizer set. (found in research)
- **2026-11-30 — KVAE 3.0 tokenizer toolkit update.** The available event summaries describe KVAE 3.0 as an update to Kandinsky’s video, image and audio tokenizer set. The research sources confirm the three checkpoints, the model dimensions and the 48 kHz stereo capability described below.
- **2026-11-30 — other reporting on this date.**
  - The release identifies three checkpoints: KVAE-2D-3.0, KVAE-3D-3.0 and KVAE-Audio-Stereo. The video model uses 4×32×32 compression, and the stereo-audio model emits 50 latent frames per second. (2026-11-27) — <https://huggingface.co/blog/kandinskylab/kvae-3>
  - The technical report specifies that KVAE-2D-3.0 has an 85.6M-parameter inference model, compared with 218.4M for KVAE-2D-2.1. It keeps 32 latent channels and 8× spatial compression. (2026-11-26) — <https://arxiv.org/abs/2611.36545>
  - The repository marks the three 3.0 checkpoints as current. It lists their Python classes as KVAEAudio, KVAEImage and KVAEVideo. Earlier audio, image and video checkpoints remain available as previous models. (2026-11-27) — <https://github.com/kandinskylab/kvae>
  - The arXiv report describes KVAE-Audio-Stereo as a 48 kHz stereo VAE. (2026-11-26) — <https://arxiv.org/abs/2611.36545>

## What changed

KVAE 3.0 replaces the project’s current default tokenizer set with separate image, video and stereo-audio models. They use latent-alignment training.

The image model reduces inference parameters from 218.4M in KVAE-2D-2.1 to 85.6M. It retains 8× image downsampling and 32 latent channels.

The video model changes from KVAE-3D-2.0’s 4×16×16 layout to 4×32×32 compression with 128 latent channels. The audio model jointly encodes stereo at 48 kHz.

## How to use this

1. Create the documented Python 3.11 environment. Install the pinned PyTorch build, repository requirements and the package.  
   — <https://github.com/kandinskylab/kvae>
2. Choose the current modality-specific checkpoint: KVAE-Audio-Stereo, KVAE-2D-3.0 or KVAE-3D-3.0.  
   — <https://github.com/kandinskylab/kvae>
3. Load the matching class. Encode media to a latent distribution, select a latent representation and decode it to check reconstruction.  
   — <https://github.com/kandinskylab/kvae>
4. For video, supply video files or PNG-frame directories. Set the temporal chunk length with seg\_len, and keep the encode/decode latent-normalization setting consistent.  
   — <https://github.com/kandinskylab/kvae>

## Best practices

- Use the documented modality-specific input format and numeric precision. For images, use PNGs in the model range. For video, use video files or frame directories.  
  — <https://github.com/kandinskylab/kvae>
- For video, create a separate KVAEVideo instance for each concurrent stream because its temporal caches are mutable. Sequential calls are supported.  
  — <https://github.com/kandinskylab/kvae>
- Test both reconstruction and downstream-generation behavior on the target workload. The report measures them separately and does not treat one as a substitute for the other.  
  — <https://arxiv.org/abs/2611.36545>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The project team authored the reported quality and preference results. No independent reproduction was found.
- The release documentation calls the repository’s three 3.0 checkpoints current. It does not say that earlier checkpoints are unsupported or unusable.
- No qualifying dated practitioner account of hands-on KVAE 3.0 use was found.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/kandinskylab/kvae | kandinskylab/kvae: KVAE tokenizers | 2026-12-01 |
| https://huggingface.co/blog/kandinskylab/kvae-3 | KVAE-3.0: Extending Tokenizers Capabilities with Latent Alignment | 2026-12-01 |
| https://huggingface.co/kandinskylab/KVAE-3D-3.0 | kandinskylab/KVAE-3D-3.0 | 2026-12-01 |
| https://arxiv.org/abs/2611.36545 | KVAE-3.0: Extending Tokenizers Capabilities with Latent Alignment | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:kvae, thread kvae-tokenizer-releases, 5 dated events 2026-11-26 → 2026-11-30.
- **Practical note:** The sourced usage and practice sections above describe the documented workflow and its limits.
- **Confidence:** high. The superseded section records what is currently marked obsolete.
