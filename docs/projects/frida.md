---
title: "Frida: frida-v2-release — Frida V2 Release"
category: "projects"
date: 2026-11-28
tags: ["frida", "frida-v2-release", "project"]
aliases: ["Frida: frida-v2-release"]
---

# Frida: frida-v2-release — Frida V2 Release

FRIDA V2 is a model family for teams building semantic search and fixed-option document decisions.

**Development line:** project:frida · thread frida-v2-release  
**Last event:** 2026-11-28 · 6 dated since 2025-05-20 · **Researched:** 2026-11-29 · confidence: high

## What it is

FRIDA V2 is a model family for teams building semantic search and constrained document decisions. It supports dense and token-level retrieval for text, code, and images. It also scores candidates for classification, rating, and reranking.

Embeddings V2 has a 4,096-token default context. Decisions V2 accepts up to 32,000 tokens per request. It fits retrieval and fixed-option decisions, not open-ended answer generation.

## Development line

- **2025-05-20 — Frida: frida-v2-release update.** The original FRIDA introduced Russian-English text embeddings for semantic search. (found in research)
- **2026-10-08 — Frida: frida-v2-release update.** FRIDA-Decisions V1 introduced structured decisions over text before the V2 multimodal release. (found in research)
- **2026-11-28 — Release of FRIDA V2 Search and Decision-Making Models.** Sber releases FRIDA V2. The release adds FRIDA-Embeddings V2 and FRIDA-Decisions V2 multimodal models for search and decision making.
- **2026-11-28 — Sber Releases FRIDA V2 Multimodal Search and Decision Models.** Sber's Experimental Machine Learning Systems Management team announced the FRIDA V2 family of multimodal models. It has two main lines: FRIDA-Embeddings V2 \(2B parameters\) and FRIDA-Decisions V2 \(1.8B and 28B-A2.5B\). FRIDA-Embeddings V2 supports dense, late-interaction, and mixed search across code, long texts, and visual documents. FRIDA-Decisions V2 supports structured decision-making across text and images with up to 32K context.
- **2026-11-28 — Sber Releases FRIDA V2 Multimodal Search and Decision-Making Models.** Sber's Experimental Machine Learning Systems Department released FRIDA V2. The release features the 2B FRIDA-Embeddings V2 model for multi-modal and code retrieval across dense, late-interaction, and mixed modes. It also includes FRIDA-Decisions V2 models \(1.8B and 28B-A2.5B\) for structured decision-making from text and images.
- **2026-11-28 — Sber Releases FRIDA V2 Multimodal Search and Decision Models.** Sber introduced the FRIDA V2 model family. It includes FRIDA-Embeddings V2 \(a 2B parameter embedding model supporting dense, late-interaction, and hybrid search with MRL and HPool\) and FRIDA-Decisions V2 \(decision-making models in 1.8B and 28B-A2.5B parameter versions supporting up to 32K context across multiple questions\).
- **2026-11-28 — other reporting on this date.**
  - The release documentation identifies three V2 artifacts: FRIDA-Embeddings-V2-2B, FRIDA-Decisions-V2-1.8B, and FRIDA-Decisions-V2-28B-A2.5B. (2026-11-28) — <https://github.com/ai-forever/FRIDA>
  - FRIDA-Embeddings-V2-2B produces a dense vector and token-level vectors in one forward pass. It supports dense retrieval, late interaction, and two-stage retrieval. (2026-11-28) — <https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B>
  - FRIDA-Decisions V2 scores supplied answer candidates for long text and image inputs instead of generating free-form text. The documented request context is 32,000 tokens, including questions and options. (2026-11-28) — <https://habr.com/ru/companies/sberbank/articles/1112312/>
  - The 1.8B model is dense. The 28B-A2.5B variant uses mixture-of-experts routing with 2.5B active parameters per token. (2026-11-28) — <https://habr.com/ru/companies/sberbank/articles/1112312/>

## What changed

FRIDA V2 replaces separate, short-context Russian-text capabilities with multimodal retrieval and structured decision models for long documents. The retrieval line combines dense, late-interaction, and two-stage search in one embedding model. The decision line scores predefined candidates from text and images, with compact and mixture-of-experts variants.

## How to use this

1. Install Sentence Transformers with the image extra. Load FRIDA-Embeddings-V2-2B, then encode queries and documents through the documented query and document paths.
  — <https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B>
2. Send text, a page image, or a text-and-image document in one batch. Use dense-only vectors for a conventional vector index, or retain token vectors for reranking.
  — <https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B>
3. For a decision task, supply a shared document state, questions, and allowed candidates. Use the returned candidate scores instead of expecting generated prose.
  — <https://habr.com/ru/companies/sberbank/articles/1112312/>

## Best practices

- Use dense retrieval when index size and latency matter. Use late interaction when token-level matching is affordable. Use two-stage retrieval when a dense first pass can limit reranking to a candidate subset.
  — <https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B>
- Keep decision questions and candidate options within the shared request context. Validate consequential downstream actions because the model only ranks supplied options.
  — <https://habr.com/ru/companies/sberbank/articles/1112312/>

## Superseded by this

- The earlier FRIDA embedding model was limited to Russian text and 512-token inputs. V2 adds long-document, code, and visual-document retrieval.
  — <https://habr.com/ru/companies/sberbank/articles/1112312/>
- The October 2026 Decisions V1 model was limited to short Russian text and a 512-token context. V2 adds images and a 32,000-token request context.
  — <https://habr.com/ru/companies/sberbank/articles/1112312/>

## Still unknown

- The supplied direct Hugging Face URLs for both Decisions V2 variants were not accessible to the research reader. Their model-card-specific installation details and license terms were therefore not independently verified.
- No dated practitioner discussion with a concrete use report was found in the qualified sources.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/ai-forever/FRIDA | ai-forever/FRIDA | 2026-11-29 |
| https://huggingface.co/ai-forever/FRIDA-Embeddings-V2-2B | ai-forever/FRIDA-Embeddings-V2-2B | 2026-11-29 |
| https://habr.com/ru/companies/sberbank/articles/1112312/ | FRIDA V2 — модели мультимодального поиска и принятия решений | 2026-11-29 |

## Agent brief {#agent-brief}

- **Subject:** project:frida, thread frida-v2-release, 6 dated events 2025-05-20 → 2026-11-28.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
