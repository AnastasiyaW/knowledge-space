---
title: "Yandex"
category: "organizations"
date: 2026-12-09
tags: ["organization", "shedevrum", "yandex", "yandex-ai-products", "yandex-research", "yandex_browser_translation", "yandex_neuromusic", "yandex_source_code_leak"]
aliases: ["Yandex"]
---

# Yandex

Yandex Research papers at NeurIPS 2026 workshops and the Shedevrum app, for practitioners following LLM personalization and evaluation.

**Development line:** organization:yandex-research · thread yandex-ai-products  
**Last event:** 2026-12-09 · 6 dated since 2023-04-05 · **Researched:** 2026-12-10 · confidence: medium

## What it is

The Yandex Research workshop papers are separate pieces of work. They cover LLM personalization, diffusion language models, agent security, optimization and evaluation. They come from several workshops and use independent methods, so they are not one deployable model or service.

The directly verified papers include a controlled personalization evaluation and a 200-recording Quran-recitation benchmark. Judge each paper on its own methods, evidence and implementation availability.

## Development line

- **2023-04-05 — Yandex's Shedevrum was recorded with web and mobile distribution links.** On 2023-04-05 the Yandex-associated Shedevrum record linked shedevrum.ai, an Apple App Store listing and a Google Play listing. The Android listing identifier ties the product to Yandex, so we treat this as a public distribution milestone. The links do not show whether this date was the initial launch or a later mention.
- **2026-09-10 — Yandex update.** The Quran-recitation evaluation paper first appeared as an arXiv preprint. It set out the annotation and evaluation problem before the workshop record.
- **2026-11-06 — Yandex update.** The controlled LLM-personalization evaluation paper first appeared as an arXiv preprint.
- **2026-12-06 — Yandex update.** The Quran-recitation paper was revised on arXiv before its workshop presentation record.
- **2026-12-09 — Yandex Research papers featured at NeurIPS 2026 workshops.** On 2026-12-09 further Yandex-affiliated papers at NeurIPS 2026 workshops were announced. The topics were LLM personalization, agent deception monitors, protein encoder calibration, few-step diffusion language models, Muon optimizer stability, Quran recitation annotation, and BitSieve/MaskAhead KV-cache selection.
- **2026-12-09 — Yandex Research papers presented at NeurIPS 2026 workshops.** On 2026-12-09 Yandex Research and affiliated researchers announced several workshop papers at NeurIPS 2026. The topics were LLM personalization, agent deception monitors, protein encoder calibration, few-step diffusion language models, Muon optimizer stability, Quran memorization transcript annotation, and BitSieve/MaskAhead KV cache selection in block diffusion LLMs.
- **2026-12-09 — other reporting on this date.**
  - The personalization paper is titled "Not Your Diary, Just Your Topic: Grading the Wrong-User Control." A user's own history gives a 2.3-point gain over no history. Category labels explain 86% of the gap versus a random user's history. Label- and similarity-matched synthetic histories cut that gap to 0.9 points. (2026-11-06) — <https://arxiv.org/abs/2611.09609>
  - The Quran-recitation work releases 200 recordings with 1,038 scored units and 469 annotated events under a ten-label scheme. Its label-aware evaluation scores both event type and word position. It separates mistakes from corrected slips and benign transcript differences. (2026-12-06) — <https://arxiv.org/abs/2609.12085>

## What changed

The public material describes distinct workshop papers, not one product line or shared release. The main practical change is in method. Personalization evaluation now controls for topic confounding, and recitation evaluation is executable through annotated recordings and a label-aware evaluator.

## How to use this

1. Start with the individual paper and its evaluation setup. Do not infer a shared Yandex Research model, API or benchmark from the workshop grouping.
  — <https://arxiv.org/abs/2611.09609>
2. For diffusion-language-model work, find the method in the accepted-paper list, then get its paper or implementation before comparing it with autoregressive baselines.
  — <https://7amin.github.io/diffulm-neurips2026/papers.html>
3. For Quran-recitation evaluation, use the released held-out design to check whether a system classifies event type as well as transcript position.
  — <https://arxiv.org/abs/2609.12085>

## Best practices

- For personalization claims, compare against a no-history model and against histories from similar users. Match content labels and text similarity before crediting an accuracy gap to user-specific memory.
  — <https://arxiv.org/abs/2611.09609>
- For recitation-transcript systems, score corrected slips and benign differences separately from mistakes. A plain text diff does not stand in for a teacher's judgment.
  — <https://arxiv.org/abs/2609.12085>
- For diffusion and flow work, compare the stated non-causal parallel-generation properties with the paper's task, sampler and benchmark. Workshop acceptance is not evidence of deployment.
  — <https://bento-neurips.github.io/>

## Superseded by this

- A random other user's history as the main personalization control is no longer enough evidence of user-specific benefit.
  — <https://arxiv.org/abs/2611.09609>

## Still unknown

- The public workshop pages give venues and scope. They do not map every item in the reviewed event summaries to a specific Yandex Research affiliation or paper record.
- The reviewed records put several independent subjects under one organization name. They are not one technical product or release.
- No public implementation, model checkpoint, API or shared license was verified for the paper collection as a whole.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2611.09609 | \[2611.09609\] Not Your Diary, Just Your Topic: Grading the Wrong-User Control | 2026-12-10 |
| https://arxiv.org/abs/2609.12085 | \[2609.12085\] What Counts as a Mistake? LLM Agentic Harness for Quranic Recitation | 2026-12-10 |
| https://7amin.github.io/diffulm-neurips2026/papers.html | Accepted Papers · DiffuLM @ NeurIPS 2026 | 2026-12-10 |
| https://palm-neurips-2026.github.io/ | PALM Workshop @ NeurIPS 2026 | 2026-12-10 |
| https://flmsec.github.io/ | Foundations of Language Model Security \| NeurIPS 2026 Workshop | 2026-12-10 |
| https://moleculediscovery.github.io/workshop2026/ | ML4Molecules: Agentic Systems for Molecular Sciences \| A NeurIPS 2026 Workshop | 2026-12-10 |
| https://bento-neurips.github.io/ | BeNTo: Beyond Next Token Prediction · NeurIPS 2026 Workshop | 2026-12-10 |
| https://opt-ml.org/ | OPT 2026: Optimization for Machine Learning | 2026-12-10 |
| https://www.musiml.org/events/2026-NeurIPS/accepted_papers.html | Accepted Papers \| Muslims in ML Workshop \| NeurIPS'26 | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** organization:yandex-research, thread yandex-ai-products, 6 dated events 2023-04-05 → 2026-12-09.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above say what is obsolete.
