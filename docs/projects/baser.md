---
title: "Baser: baser-self-improvement-line — Baser Self Improvement Line"
category: "projects"
date: 2026-11-30
tags: ["baser", "baser-self-improvement-line", "project"]
aliases: ["Baser: baser-self-improvement-line"]
---

# Baser: baser-self-improvement-line — Baser Self Improvement Line

Baser: BaseRSI is research code for teams testing vision-language-model improvement without gradient training.

**Development line:** project:baser · thread baser-self-improvement-line  
**Last event:** 2026-11-30 · 2 dated since 2026-11-18 · **Researched:** 2026-12-01 · confidence: high

## What it is

BaseRSI evolves prompt or visual-view scaffolding, selects gains on held-out validation, and writes accepted behavior into weights with ReGap and ReKey. Its main evaluation uses Qwen3.8-27B across ten visual-reasoning benchmarks. Use it as reproducible research code, not as evidence of a production-ready model-editing service.

## Development line

- **2026-11-18 — Baser: baser-self-improvement-line update.** BaseRSI v1 was submitted to arXiv as “BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization.”
- **2026-11-30 — BaseRSI releases a gradient-free self-improving visual language model method.** BaseRSI announced a self-improving visual language model that refines its own prompt and tool scaffolding, then transfers the added behavior into weights through gradient-free edits in low-rank subspaces using ReKey. It reports gains on ten visual reasoning benchmarks, including held-out data. Checkpoint and code links were published.
  - The underlying paper specifies Qwen3.8-27B as the main base model. It reports mean accuracy changes of \+11.7 points in distribution and \+6.1 points on five held-out benchmarks. Each benchmark uses 128 test questions, with results averaged over three runs. (undated) — <https://beita6969.github.io/BaseRSI/>
  - The paper describes ReKey more precisely. It chooses an edit site, uses teacher-forced forward passes to label each block with its ReGap signal, fits a ridge-regression write into selected key-value neurons, and line-searches edit strength on held-out responses. Edits can compose in one checkpoint and be removed individually. (2026-11-18) — <https://arxiv.org/abs/2611.24578>

## What changed

BaseRSI defines recursive harness internalization. The model proposes and validates scaffold entries, then transfers accepted behavior to a checkpoint through forward-pass-based low-rank edits.

## How to use this

1. Start from a base vision-language model. Use its failures to propose scaffold entries such as procedures or finer image views.
   — <https://beita6969.github.io/BaseRSI/>
2. Keep an entry only when its gain generalizes under the project’s leave-one-benchmark-out acceptance test on disjoint validation questions.
   — <https://arxiv.org/abs/2611.24578>
3. For each accepted entry, run the scaffolded model as teacher and the original-request model as student. Derive ReGap signals and fit a ReKey edit, then deploy the edited checkpoint without the entry in the request.
   — <https://arxiv.org/abs/2611.24578>

## Best practices

- Validate each candidate scaffold entry on questions disjoint from those used to create it. Test general entries with one benchmark held out.
  — <https://arxiv.org/abs/2611.24578>
- Keep edits individually attributable. Evaluate the exported checkpoint on held-out data rather than assuming that a scaffold gain transfers to weights.
  — <https://arxiv.org/abs/2611.24578>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independently reproduced results, deployment guide, license assessment, or production support commitment was found.
- No qualifying Simplified Chinese first-party or primary-research source was found.
- No qualifying practitioner discussion with a dated firsthand use report was found.

## Sources

| source | title | read |
|---|---|---|
| https://beita6969.github.io/BaseRSI/ | BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model | 2026-12-01 |
| https://arxiv.org/abs/2611.24578 | BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization | 2026-12-01 |
| https://github.com/beita6969/BaseRSI | beita6969/BaseRSI | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:baser, thread baser-self-improvement-line, 2 dated events 2026-11-18 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
