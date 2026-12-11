---
title: "Skoltech AI Center"
category: "organizations"
date: 2026-12-10
tags: ["organization", "skoltech-ai-center", "skoltech-ai-center-neurips-2026-qk-score-research"]
aliases: ["Skoltech AI Center"]
---

# Skoltech AI Center

Skoltech AI Center QK-score research reads multiple-choice answers from query-key alignment in attention heads, for MCQA evaluation.

**Development line:** organization:skoltech-ai-center · thread skoltech-ai-center-neurips-2026-qk-score-research  
**Last event:** 2026-12-10 · 2 dated since 2026-12-10 · **Researched:** 2026-12-11 · confidence: medium

## What it is

Skoltech AI Center QK-score research is a method and codebase for reading multiple-choice answers from query-key alignment in transformer attention heads. It ships QK-score, the unsupervised HeadScore, benchmark data and reproduction scripts. It needs internal attention access and structured answer options. Use it for MCQA interpretability and evaluation, not for free-form generation.

## Development line

- **2026-12-10 — Skoltech AI Center presents QK-score interpretability research at NeurIPS 2026 in Sydney.** On 8 December 2026, Prof. Sergey Barannikov, head of the Laboratory of Mathematical Methods of Generative AI at the Skoltech AI Center, presented the paper 'Listening to the Wise Few: Query–Key Alignment Unlocks Latent Correct Answers in Large Language Models' at the NeurIPS 2026 main poster session in Sydney. The work finds attention heads that carry correct answers in intermediate layers. It adds a QK-score method and a HeadScore method, which locates informative heads without labeled data.
- **2026-12-10 — Skoltech AI Center presents QK-score interpretability research at NeurIPS 2026 in Sydney.** On 8 December 2026, Professor Sergey Barannikov, head of the Laboratory of Mathematical Methods of Generative AI at the Skoltech AI Center, presented the paper 'Listening to the Wise Few: Query–Key Alignment Unlocks Latent Correct Answers in Large Language Models' at the NeurIPS 2026 main poster session in Sydney. The QK-score method identifies attention heads that carry correct answers in intermediate layers. It reports accuracy gains over final model outputs on HellaSwag and HaluDialogue across 24 language models. The HeadScore method locates informative heads without labeled data. Skoltech researchers also take part in NeurIPS 2026 programs in Paris and Atlanta.
- **2026-12-10 — other reporting on this date.**
  - The repository describes the work as accepted for NeurIPS 2026. It releases benchmark data, reproduction scripts and an example notebook alongside the paper. (2026) — <https://github.com/ArGintum/qk_for_mcqa>
  - The public manuscript limits direct use to models with attention-matrix access and to structured multiple-choice tasks. It says extension to free-form generation remains open. (2025) — <https://openreview.net/pdf/6aa3712d9d9a2c1ac03c6e971ebecbb327d713ca.pdf#page=1>

## What changed

Both entries describe the same research release around the conference, not two separate technical changes.

## How to use this

1. Clone the repository, create its cache directory and install the pinned dependencies from requirements.txt.
  — <https://github.com/ArGintum/qk_for_mcqa>
2. Run the included experiment notebook on the benchmark data to reproduce the baseline. Only then adapt the scoring procedure to another supported model.
  — <https://github.com/ArGintum/qk_for_mcqa>
3. For each answer option, compare the query of the final prompt token with the option's representative key before rotary positional embedding. Select the highest-scoring option.
  — <https://openreview.net/pdf/6aa3712d9d9a2c1ac03c6e971ebecbb327d713ca.pdf#page=1>

## Best practices

- Keep the task in explicit multiple-choice form and keep access to the model's attention internals. The stated method needs both.
  — <https://openreview.net/pdf/6aa3712d9d9a2c1ac03c6e971ebecbb327d713ca.pdf#page=1>
- Reproduce the supplied benchmark setup before reading an apparent gain as a general model improvement.
  — <https://github.com/ArGintum/qk_for_mcqa>
- Treat HeadScore as a head-selection heuristic, not a correctness guarantee. A Chinese technical review reports false positives and incomplete support for the broadest repository claim.
  — <https://papernotes.org/NeurIPS2026/interpretability/listening_to_the_wise_few_query-key_alignment_unlocks_latent_correct_answers_in_/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The two entries share the same date, title and project URLs. Public evidence does not establish two distinct developments.
- The consulted sources do not independently confirm the Sydney presentation, who presented, or every detail in the event labels.
- The accessible public page does not show the exact publication date of the OpenReview PDF.
- No independent practitioner discussion or use report was found.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/ArGintum/qk_for_mcqa | GitHub - ArGintum/qk\_for\_mcqa: Listening to the Wise Few: Query-Key Alignment Unlocks Latent Correct Answers in Large Language Models | 2026-12-11 |
| https://openreview.net/pdf/6aa3712d9d9a2c1ac03c6e971ebecbb327d713ca.pdf#page=1 | Listening to the Wise Few: Query-Key Alignment Unlocks Latent Correct Answers in Large Language Models | 2026-12-11 |
| https://papernotes.org/NeurIPS2026/interpretability/listening_to_the_wise_few_query-key_alignment_unlocks_latent_correct_answers_in_/ | \[论文解读\] Listening to the Wise Few: Query-Key Alignment Unlocks Latent Correct Answers in Large Language Models | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** organization:skoltech-ai-center, thread skoltech-ai-center-neurips-2026-qk-score-research, 2 dated events 2026-12-10 → 2026-12-10.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
