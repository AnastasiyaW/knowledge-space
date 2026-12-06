---
title: EVIE-Preview-4.5B
category: projects
date: 2026-08-18
tags: [evie-preview-4-5b, project, tencent/evie-preview-4.5b]
aliases: ["EVIE-Preview-4.5B"]
---

# EVIE-Preview-4.5B

**Development line:** `project:evie-preview-4-5b` · thread `evie-preview-4-5b`  
**Last event:** 2026-08-18 · 1 dated since 2026-08-18 · **Researched:** 2026-09-05 · confidence: medium

## What it is

EVIE-Preview-4.5B is an open 4.54B model for multilingual search over scans, tables, charts and documents. Capabilities: text queries against page images; MaxSim late-interaction retrieval; queries in English, French, German, Italian, Spanish, Portuguese and Chinese. Limit: the BF16 checkpoint takes 8.5 GB, and an index of 1 million pages requires 179.2 GiB at 768 visual tokens. Verdict: suitable for self-hosted visual document retrieval if the team is ready to store a multi-vector index and run CUDA inference.

## Development line

- **2026-08-18 — Dated public references for EVIE-Preview-4.5B.** A 4.54B visual-document-retrieval checkpoint based on Qwen3.5-4B, with 128-dimensional token vectors and an Apache-2.0 licence.

## What changed

2026-08-18 — EVIE-Preview-4.5B was published: a 4.54B visual-document-retrieval checkpoint based on Qwen3.5-4B, with 128-dimensional token vectors and an Apache-2.0 licence.

## How to use this

As of 2026-08-18, practitioners can begin their evaluation from the linked GitHub and Hugging Face pages for EVIE-Preview-4.5B, while verifying capabilities, licensing, and usage requirements directly from those sources before adoption.

1. Install `colpali-engine>=0.3.15` and `accelerate`; for a reproducible run, use the dependencies from the repository.
  — <https://huggingface.co/tencent/EVIE-Preview-4.5B>
2. Load `ColQwen3_5` with the identifier `tencent/EVIE-Preview-4.5B` in BF16 on CUDA, together with the `ColQwen3_5Processor` processor.
  — <https://huggingface.co/tencent/EVIE-Preview-4.5B>
3. Before processing queries, enable bidirectional attention for full-attention layers, and before each query forward reset `model.rope_deltas = None`; then compute MaxSim scores via `processor.score`.
  — <https://github.com/Tencent/EVIE-Preview-4.5B>
4. For batch checking of pages, use `infer.py` with repeatable `--query` and `--image` arguments.
  — <https://github.com/Tencent/EVIE-Preview-4.5B>

## Best practices

- Start with 768 visual tokens per page: this is the model's training budget and a more economical index variant.
  — <https://huggingface.co/tencent/EVIE-Preview-4.5B>
- Do not use the standard causal masks: the published code explicitly switches full-attention layers to bidirectional mode, otherwise the results do not match the stated scores.
  — <https://huggingface.co/tencent/EVIE-Preview-4.5B>
- Check quality on your own documents and queries: the stated results refer to ViDoRe, not to an arbitrary corporate corpus.
  — <https://huggingface.co/tencent/EVIE-Preview-4.5B>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Claims of leadership on ViDoRe are taken from the model card; independent reproduction was not checked in this record.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Tencent/EVIE-Preview-4.5B | Tencent/EVIE-Preview-4.5B — исходный код и инструкция запуска | 2026-09-05 |
| https://huggingface.co/tencent/EVIE-Preview-4.5B | tencent/EVIE-Preview-4.5B — model card, параметры, результаты и quick start | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:evie-preview-4-5b`, thread `evie-preview-4-5b`, 1 dated events 2026-08-18 → 2026-08-18.
- **Practical note:** As of 2026-08-18, practitioners can begin their evaluation from the linked GitHub and Hugging Face pages for EVIE-Preview-4.5B, while verifying capabilities, licensing, and usage requirements directly from those sources before adoption.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
