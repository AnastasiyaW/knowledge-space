---
title: "Completion gate для локальных моделей"
category: "projects"
date: 2026-09-06
tags: ["completion-gate-local-models", "project"]
aliases: ["Completion gate для локальных моделей"]
---

# Completion gate для локальных моделей

**Development line:** project:completion-gate-local-models · thread completion-gate-local-models  
**Last event:** 2026-09-06 · 2 dated since 2026-09-06 · **Researched:** 2026-12-11 · confidence: high

## What it is

Completion gate для локальных моделей is an evaluation step for AnalystCraft Coworker that checks a finished artifact exists before quality scoring.

It detects truncation, parse failures, structural violations and placeholder output. Accepted results stay separate from model quality. The published comparison covers three configured routes over ten role scenarios, with repairs included. Use it to diagnose evaluation failures, not to pick a winning model.

## Development line

- **2026-09-06 — Completion gate for local models: how to separate finished response from quality assessment.** A new 'Completion gate' mechanism separates complete artifacts that can be evaluated from quality checking and human acceptance. Three routes completed ten scenarios each in testing, but the table is not yet ready for model selection.
- **2026-09-06 — Completion gate for local models: how to separate finished response from quality assessment.** A new feature called Completion gate separates completed model responses from quality evaluation and human acceptance. Three routes completed ten scenarios each, but the table is not yet ready for model selection.
- **2026-09-06 — other reporting on this date.**
  - The reported 10/10 outcomes were for Qwen-only, Bonsai 8B-only and a mixed route. Median times were 28.9 s, 99.1 s and 71.0 s, with 3, 2 and 1 repairs respectively. The results measure model, prompt, schema, runtime and bounded external repair together. (2026-09-06) — <https://analystcraft.net/blog/local-model-completion-gate>
  - A completion-gate rerun of one historical scenario found 4 of 21 records eligible for quality assessment. The other 17 were incomplete or corrupted. The author says the gate changes the scoring denominator; it does not show better model quality or a route winner. (2026-09-06) — <https://analystcraft.ru/blog/completion-gate-lokalnyh-modeley>

## What changed

Completion gate adds an explicit eligibility boundary before deterministic quality checks and human acceptance. Timeouts, damaged output and placeholders no longer count as content-quality failures. The published route table reports outcomes of whole configurations, not isolated model capability.

## How to use this

1. Freeze the input sources and define an artifact contract that lists the required documents and evidence fields.
  — <https://analystcraft.net/blog/local-model-completion-gate>
2. Run the completion gate before scoring. Record endpoint completion, parsing, schema status, artifact presence and placeholder detection.
  — <https://analystcraft.net/blog/local-model-completion-gate>
3. Apply deterministic scenario checks only to artifacts marked quality-eligible. Record human acceptance as a separate decision.
  — <https://analystcraft.ru/blog/completion-gate-lokalnyh-modeley>

## Best practices

- Report separate denominators for started runs, completed outputs, first-pass schema validity, repairs, quality-eligible artifacts, quality results and human acceptance.
  — <https://analystcraft.net/blog/local-model-completion-gate>
- Keep the exact model artifact, quantization, runtime, prompt, schema, input hash, full responses, repairs and rejection reasons for every run.
  — <https://analystcraft.ru/blog/completion-gate-lokalnyh-modeley>
- Compare routes only on matched scenarios with complete responses and repeated runs. Include adversarial cases before a product decision.
  — <https://analystcraft.net/blog/local-model-completion-gate>

## Superseded by this

- One aggregate pass rate as evidence of model quality or route superiority is obsolete for this workflow. Completion, repair, content checks and human acceptance each have their own denominator.
  — <https://analystcraft.net/blog/local-model-completion-gate>

## Still unknown

- The public article does not name the exact Qwen variant, Bonsai 8B build, quantization, runtime version or hardware.
- The three route results are single saved runs with incomplete retained model outputs. They do not establish repeatability or a model ranking.
- The two reviewed entries share the same date, subject and public source. Public evidence does not show they are distinct development events.

## Sources

| source | title | read |
|---|---|---|
| https://analystcraft.net/blog/local-model-completion-gate | A completion gate for local models: check the result before scoring quality | 2026-12-11 |
| https://analystcraft.ru/blog/completion-gate-lokalnyh-modeley | Completion gate для локальных моделей: как проверить результат до оценки качества | 2026-12-11 |
| https://habr.com/ru/articles/1078916/ | Completion gate для локальных моделей: как отделить завершённый ответ от оценки качества | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:completion-gate-local-models, thread completion-gate-local-models, 2 dated events 2026-09-06 → 2026-09-06.
- **Practical note:** see the sourced usage and practice sections above, including their limits.
- **Confidence:** high. The dated supersedes above are the authority for what is obsolete.
