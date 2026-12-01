---
title: "Clipstral (Mistral Multimodal Embed): clipstral-multimodal-embed-release — Clipstral Multimodal Embed Release"
category: "projects"
date: 2026-12-01
tags: ["clipstral", "clipstral-multimodal-embed-release", "project"]
aliases: ["Clipstral (Mistral Multimodal Embed): clipstral-multimodal-embed-release"]
---

# Clipstral (Mistral Multimodal Embed) — Clipstral Multimodal Embed Release

Mistral Multimodal Embed, also called Clipstral, is a 1.24B-parameter open-weight encoder for teams building search over images, short videos and multilingual text.

**Development line:** project:clipstral · thread clipstral-multimodal-embed-release  
**Last event:** 2026-12-01 · 3 dated since 2026-11-30 · **Researched:** 2026-12-01 · confidence: high

## What it is

Mistral Multimodal Embed, also called Clipstral, is a 1.24B-parameter open-weight dual encoder. Teams can use it for search, zero-shot classification and media curation across images, short videos and multilingual text.

It creates shared 1,024-dimensional vectors for several tasks:

- Text-to-image and text-to-video retrieval.
- Reverse visual search.
- Classification.
- Deduplication.

The documented scope is natural images and short videos. It does not cover OCR-heavy documents, code or jointly encoded image-plus-text inputs. It fits teams that want one local or VPC-deployable embedding index for visual and multilingual-text retrieval.

## Development line

- **2026-11-30 — Mistral announced Mistral Multimodal Embed (Clipstral).** It is an Apache-2.0 open-weight encoder for images, video clips and multilingual text in a shared embedding space.
- **2026-12-01 — Coverage of Mistral's Clipstral multimodal embedding release.** Mistral AI released Mistral Multimodal Embed, nicknamed Clipstral, a 1.24B-parameter open-weight encoder under Apache 2.0. It maps text, images and short videos into a shared 1024-dimensional vector space. The technical report, 'Clipstral: Image, Video, and Multilingual Text Embedder', accompanies the release and benchmarks it across 37 tests and four resolutions against 13 open competitors.
- **2026-12-01 — Further coverage of the same Clipstral release.** Mistral AI released Mistral Multimodal Embed, nicknamed Clipstral, a 1.24B-parameter open-weight encoder under Apache 2.0. It maps text, images and short videos into a shared 1024-dimensional vector space. The technical report, 'Clipstral: Image, Video, and Multilingual Text Embedder', describes evaluation on 37 benchmarks at four resolutions against 13 open competitors.
- **2026-12-01 — Release coverage.** The first-party announcement dates the release to 2026-11-30, so the 2026-12-01 item covers an already announced release. It identifies the exact public release as Mistral Multimodal Embed (Clipstral), with weights and inference code under Apache 2.0. (2026-11-30) — <https://mistral.ai/news/mistral-multimodal-embed/>

## What changed

On 2026-11-30, Mistral introduced Mistral Multimodal Embed, codename Clipstral, with Apache-2.0 weights and inference code. The release defines its 1.24B-parameter, 1,024-dimensional dual-encoder design and its short-video scope.

## How to use this

1. Install the documented Sentence Transformers dependencies. Then load `mistralai/mistral-multimodal-embed-1B` with `trust_remote_code=True`.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>
2. Encode text, image and video inputs separately. Compare the normalized 1,024-dimensional vectors with cosine similarity, or index them for nearest-neighbour retrieval.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>
3. For video, sample frames in temporal order. The reference example uses 16 evenly spaced frames.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>

## Best practices

- Keep the default aspect-ratio-preserving `keep_ratio` transform at 448 px unless a measured application need justifies another transform or resolution.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>
- Segment or aggregate videos longer than about one minute. The short-video model scope does not establish long-video coverage.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>
- Use separate embeddings and explicit late fusion for image-plus-text cases. The release does not jointly encode mixed inputs.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent practitioner report with a concrete production use, comparison or workaround was found.
- The supplied 2026-12-01 source page could not be accessed, so its details were not used beyond the reviewed event labels.

## Sources

| source | title | read |
|---|---|---|
| https://mistral.ai/news/mistral-multimodal-embed/ | Introducing Mistral Multimodal Embed | 2026-12-02 |
| https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B | mistralai/Mistral-Multimodal-Embed-1B model card | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:clipstral, thread clipstral-multimodal-embed-release, 3 dated events 2026-11-30 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Nothing is marked obsolete.
