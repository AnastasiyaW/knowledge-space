---
title: "Mistral Multimodal Embed: mistral-multimodal-embed-release — Mistral Multimodal Embed Release"
category: "projects"
date: 2026-12-01
tags: ["mistral-multimodal-embed", "mistral-multimodal-embed-release", "project"]
aliases: ["Mistral Multimodal Embed: mistral-multimodal-embed-release"]
---

# Mistral Multimodal Embed: mistral-multimodal-embed-release — Mistral Multimodal Embed Release

Mistral Multimodal Embed is a dual encoder for teams building one vector index for text, images and video.

**Development line:** project:mistral-multimodal-embed · thread mistral-multimodal-embed-release  
**Last event:** 2026-12-01 · 2 dated since 2026-11-30 · **Researched:** 2026-12-02 · confidence: high

## What it is

Mistral Multimodal Embed, also called Clipstral, is a dual encoder for one vector index covering text, images and video. It supports cross-modal retrieval, visual search, zero-shot classification, deduplication and dataset curation.

It returns L2-normalized 1,024-dimensional vectors. It encodes each input separately instead of mixing image and text jointly. It is a retrieval component, not a conversational or generative model.

## Development line

- **2026-11-30 — Mistral Multimodal Embed: mistral-multimodal-embed-release update.** Mistral AI released Mistral Multimodal Embed \(Clipstral\), with open weights and inference code for a shared image, video and multilingual-text embedding model. (found in research)
- **2026-12-01 — Mistral releases open multimodal embedding model Mistral Multimodal Embed.** Mistral AI released Mistral Multimodal Embed \(internally called Clipstral\), an open embedding model that maps images, videos and text into one vector space. It was reportedly comparable to systems six times its size.
  - The reported release is Mistral Multimodal Embed, codenamed Clipstral: a 1.24B-parameter open-weight dual encoder with Apache 2.0 weights and inference code. Mistral reports 37 zero-shot benchmarks and distinguishes this result from larger Qwen3-VL-Embedding variants. The “six times its size” comparison should not be used as a general performance claim. (2026-11-30) — <https://mistral.ai/news/mistral-multimodal-embed/>

## What changed

Mistral Multimodal Embed added an open-weight, Apache-2.0-licensed multimodal embedding option for self-hosted retrieval, classification and media-indexing workflows.

The release combines image, video and multilingual-text representations in a shared 1,024-dimensional space. It includes public weights, inference code and reference demos.

## How to use this

1. Load \`mistralai/Mistral-Multimodal-Embed-1B\` with the published custom code, tokenizer and image processor. The reference implementation requires \`trust\_remote\_code=True\`.
  — <https://github.com/mistral/mistral-multimodal-embed>
2. Encode each text, image or video item separately. Store the normalized 1,024-dimensional vectors in a nearest-neighbour index and rank candidates by dot product. For these returned vectors, dot product is cosine similarity.
  — <https://github.com/mistral/mistral-multimodal-embed>
3. For video, decode frames in chronological order and submit a clip. The reference example samples 16 evenly spaced frames before calling \`get\_video\_features\`.
  — <https://github.com/mistral/mistral-multimodal-embed>
4. Query the same index with a text, image or video embedding for cross-modal retrieval. Use the supplied demo or notebook as a local integration reference.
  — <https://github.com/mistral/mistral-multimodal-embed>

## Best practices

- Keep the default aspect-ratio-preserving preprocessing when source images have different shapes. Use a list of tensors instead of forcing them into one stacked batch.
  — <https://github.com/mistral/mistral-multimodal-embed>
- Preserve video frame order. Use a list of clips when clips have different frame counts or resolutions.
  — <https://github.com/mistral/mistral-multimodal-embed>
- Treat vendor benchmark claims as zero-shot results under its published 37-benchmark protocol. Do not treat them as a blanket replacement claim for larger encoders.
  — <https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B>
- Evaluate the model on the intended retrieval record before production use. Its published scope targets natural images and short videos, not OCR-heavy documents or code.
  — <https://github.com/mistral/mistral-multimodal-embed>

## What practitioners say

- One community participant describes it as an embedding component rather than a chat model and says it needs an application layer. Another wants it paired with a multimodal reranker for technical-document ingestion. (2026-12-01)
  — <https://www.reddit.com/r/MistralAI/comments/1y9vpft/til_what_a_multimodal_embed_model_is/>

## Superseded by this

- For this use case, it is no longer generally necessary to use separate image, video and multilingual-text encoders in an open multimodal retrieval stack. Clipstral provides one open-weight encoder for all three input types.
  — <https://mistral.ai/news/mistral-multimodal-embed/>

## Still unknown

- The public materials do not establish API-hosting availability, pricing or a service-level commitment.
- The published scope says inputs are embedded independently. An application needing joint image-plus-text encoding must design and validate a fusion strategy.
- The exact repository release timestamp is not independently established beyond Mistral’s 30 November 2026 announcement and lifecycle record.

## Sources

| source | title | read |
|---|---|---|
| https://mistral.ai/news/mistral-multimodal-embed/ | Introducing Mistral Multimodal Embed | 2026-12-02 |
| https://legal.mistral.ai/ai-governance/models/mistral-mutlimodal-embed/ | Mistral Multimodal Embed — Model Lifecycle | 2026-12-02 |
| https://github.com/mistral/mistral-multimodal-embed | Mistral Multimodal Embed — Clipstral — OSS Release | 2026-12-02 |
| https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B | mistralai/Mistral-Multimodal-Embed-1B | 2026-12-02 |
| https://borowiecki.dev/pdf/2611.40240#page=7 | Clipstral: Image, Video, and Multilingual Text Embedder | 2026-12-02 |
| https://zhidaily.com/issues/2026-12-01/fa12e3aed886/ | Mistral 开源 1.2B 多模态嵌入模型 Clipstral | 2026-12-02 |
| https://www.reddit.com/r/MistralAI/comments/1y9vpft/til_what_a_multimodal_embed_model_is/ | TIL what a multimodal embed model is | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:mistral-multimodal-embed, thread mistral-multimodal-embed-release, 2 dated events 2026-11-30 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
