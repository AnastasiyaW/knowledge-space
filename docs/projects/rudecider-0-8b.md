---
title: "RuDecider-0.8B: rudecider-0-8b-development-series — Rudecider 0 8B Development Series"
category: "projects"
date: 2026-11-30
tags: ["project", "rudecider-0-8b", "rudecider-0-8b-development-series"]
aliases: ["RuDecider-0.8B: rudecider-0-8b-development-series"]
---

# RuDecider-0.8B: rudecider-0-8b-development-series — Rudecider 0 8B Development Series

RuDecider-0.8B is a local Russian-language decision model for teams choosing an alternative to autoregressive LLM routing.

**Development line:** project:rudecider-0-8b · thread rudecider-0-8b-development-series  
**Last event:** 2026-11-30 · 3 dated since 2026-11-26 · **Researched:** 2026-12-01 · confidence: medium

## What it is

RuDecider-0.8B is an experimental Russian-language System 1 decision model for teams that need a local alternative to autoregressive LLM routing. It accepts a situation, instructions and answer options, then returns a choice, binary probabilities and ordinal-score probabilities in one forward pass.

The documented implementation uses a 20-layer Qwen3.5-0.8B hybrid backbone with LoRA and a FP32 ChoiceHead. Its reported external CoreSkill results remain about 0.32–0.37, so this is evidence of an ongoing experiment rather than a production-ready released tool.

## Development line

- **2026-11-26 — RuDecider-0.8B: rudecider-0-8b-development-series update.** RuDecider-0.8B documented its baseline local decision-service design. It uses a 20-layer hybrid Qwen3.5-0.8B model for choice, binary NOUL and ordinal SCORE tasks in one forward pass through POST /v1/systemone. The report says v3.5 reached 0.90 on an internal test but only 0.3706–0.3759 CoreSkill on the isolated 940-task RuDecisionBench v2. (found in research)
- **2026-11-30 — RuDecider-0.8B part 2: concept slots and Platt scaling results.** A Habr ML article dated 2026-11-30 describes part 2 of a series about building the Russian-language System 1 decision model RuDecider-0.8B on an AMD Strix Halo. It reports experiments with 4 trainable concept slots in a compact 0.8B model. The slots collapsed toward one vector; an orthogonality penalty fixed the geometry, but external evaluation scored 0.32 versus 0.37. The Platt scaling A/B test failed.
- **2026-11-30 — RuDecider-0.8B part 2: concept slots and Platt-shift experiments.** A Habr series part describes RuDecider-0.8B, a Russian-language System 1 decision model built on an AMD Strix Halo machine. It reports that a compact 0.8B model with four learnable concept slots collapsed toward one vector. An orthogonality penalty fixed the geometry but did not improve the external exam \(0.32 vs 0.37\). The part also analyzes a failed Platt-shift external A/B test. Part 1 covered architecture, ROCm driver issues, acceleration sprints, and a 0.37 ceiling.
- **2026-11-30 — other reporting on this date.**
  - The reported four-slot v3.6 experiment used fresh LoRA and head weights for 31,606 steps. Slot collapse appeared between steps 13,000 and 14,000. The orthogonality penalty prevented the collapse, but v3.6-ncm-ortho reached CoreSkill 0.3210 versus 0.3724 for v3.6-base. The NCM branch was then closed. (2026-11-30) — <https://habr.com/ru/articles/1113892/>
  - The external Platt-shift A/B used 940 RuDecisionBench v2 tasks. CoreSkill changed from 0.3209 to 0.3241, while NOUL Brier worsened from 0.2804 to 0.2890 and ECE from 0.1978 to 0.2055. The shift was rolled back to temperature-only calibration. (2026-11-30) — <https://habr.com/ru/articles/1113892/>

## What changed

RuDecider-0.8B tested four learned concept slots and a global Platt-style probability shift on an isolated external benchmark. The slot geometry could be corrected, but neither change improved the external result. The NCM branch was closed.

## How to use this

1. Send the local service a POST /v1/systemone request with a shared state and typed questions: CHOICE with options, binary NOUL, or ordinal SCORE with options.
  — <https://habr.com/ru/articles/1112620/>
2. Read the answer object for the selected answer or score, its probability distribution and confidence. Treat the endpoint example as an implementation contract, not evidence of a publicly installable service.
  — <https://habr.com/ru/articles/1112620/>

## Best practices

- Validate changes on an isolated external benchmark. Internal-development gains do not show improvement by themselves.
  — <https://habr.com/ru/articles/1112620/>
- For this implementation, retain temperature-only calibration instead of applying a global Platt-style bias fitted to a narrow procedural slice. Under domain shift, the latter degraded the full external probability metrics.
  — <https://habr.com/ru/articles/1113892/>

## Superseded by this

- The four-concept-slot NCM path is no longer an active improvement direction for this configuration. The reported branch was closed after its external result remained below the standard head.
  — <https://habr.com/ru/articles/1113892/>
- A global Platt-style bias of b = -0.8158 fitted on 75 procedural and adversarial examples is no longer the reported calibration guidance. The implementation reverted to a single temperature.
  — <https://habr.com/ru/articles/1113892/>

## Still unknown

- No public model repository, model card, downloadable weights, license, or independently reproducible installation artifact was located.
- The endpoint is documented as an example of the author's implementation. Its current public availability and deployment status are unverified.
- The two reviewed references share one URL and describe one technical publication, so they appear to be duplicate intake records rather than separate development steps.
- No dated practitioner discussion specific to RuDecider-0.8B was located in the qualified searches.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/articles/1113892/ | Концепт-слоты \(NCM\) и сдвиг Платта: две красивые ML-идеи, которые не прошли внешний экзамен | 2026-12-01 |
| https://habr.com/ru/articles/1112620/ | RuDecider-0.8B: как я учу модель принятия решений \(System 1\) на AMD Strix Halo — и почему внутренние метрики врут | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:rudecider-0-8b, thread rudecider-0-8b-development-series, 3 dated events 2026-11-26 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.