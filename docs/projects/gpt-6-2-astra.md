---
title: "GPT-6.2 Astra: gpt-6-2-astra-release — Gpt 6 2 Astra Release"
category: "projects"
date: 2026-11-23
tags: ["gpt-6-2-astra", "gpt-6-2-astra-release", "project"]
aliases: ["GPT-6.2 Astra: gpt-6-2-astra-release"]
---

# GPT-6.2 Astra: gpt-6-2-astra-release — Gpt 6 2 Astra Release

**Development line:** project:gpt-6-2-astra · thread gpt-6-2-astra-release  
**Last event:** 2026-11-23 · 1 dated since 2026-11-23 · **Researched:** 2026-11-24 · confidence: medium

## What it is

GPT-6.2 Astra is an OpenAI reasoning model that proves theorems automatically. It is for mathematicians and formal verification engineers who work in interactive proof assistants.

- Proof search: explores proof strategies on its own.
- Lean code: writes Lean that the Lean kernel verifies.
- Missing foundations: changes its approach when the library lacks what it needs.

Hard multi-step theorems need long multi-turn compute budgets and many tokens. Results are bounded by what the underlying environments have formalized. On frontier benchmark problems that had no verified proof in public mathematical libraries, it formalized them without human help.

## Development line

- **2026-11-23 — GPT-6.2 Astra produces machine-verified proof of Smoktunowicz's gap theorem.** On 2026-11-23, The Decoder reported that OpenAI's GPT-6.2 Astra independently produced a machine-verifiable Lean proof of Smoktunowicz's gap theorem. Vals AI called it a first of its kind. The model picked its own approach because key foundations were missing from Mathlib. It also leads the Autoform-Hard leaderboard with 49 of 56 tasks solved.
  - The proof took 146 agent turns over 94 minutes and about $21.58 in compute. The result is 1,800 lines of Lean 4 with zero sorry placeholders. The first search path stalled at minute 47, and the model stopped writing code to rethink its plan. It then got around the missing Mathlib prerequisites with a capacity metric argument. (2026-11-23) — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>

## What changed

OpenAI moved its reasoning models from informal proof sketches to end-to-end Lean verification in proof assistants. Agents went from single-turn formalization to multi-turn exploration that can bypass library dependencies nobody has formalized. Astra solved ring theory theorems that had no formalized intermediate machinery to lean on.

## How to use this

1. Run formalization tasks in an agent harness that gives interactive Lean 4 compiler feedback.
  — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>
2. Set the agent environment to allow multi-hour runs and multi-turn budgets for theorem formalization.
  — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>
3. Check the resulting Lean scripts with the Lean kernel compiler, so the proof is machine-validated and has no sorry placeholders.
  — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>

## Best practices

- Let the agent try other proof strategies when a missing lemma in the formal library blocks the usual path.
  — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>
- Keep turn allowances and compute budgets generous, so the run does not time out while the agent rethinks its strategy.
  — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>

## Superseded by this

- Smoktunowicz's gap theorem was regarded as intractable for automated formalization unless Mathlib first had Bergman's gap theorem and Riemann-Roch arguments.
  — <https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/>

## Still unknown

- OpenAI has not announced public API availability, pricing tiers or general developer access for GPT-6.2 Astra.
- It is not established that Astra's alternative-strategy synthesis carries over to open conjectures outside ring theory.
- Chinese-language search results returned only redirect endpoints, with no stable first-party article paths to verify.

## Sources

| source | title | read |
|---|---|---|
| https://the-decoder.com/gpt-6-2-astra-solved-a-math-theorem-no-other-ai-could-crack-then-invented-its-own-proof-strategy/ | GPT-6.2 Astra solved a math theorem no other AI could crack – then invented its own proof strategy | 2026-11-24 |

## Agent brief {#agent-brief}

- **Subject:** project:gpt-6-2-astra, thread gpt-6-2-astra-release, 1 dated events 2026-11-23 → 2026-11-23.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:b809cfb20aa5f17d0da45d53ed4978320e386ff7c9e92ea22bf27428a0d9e612 -->
## 2026-12-02 — GPT-6.2 Astra: UK AISI pre-release evaluation

UK AISI reported that GPT-6.2 Astra solved its Zero Energy cyber range in 5 hours 18 minutes at best. Safeguards were disabled during testing.

### Usage and practices

- Set `model` to `gpt-6.2-astra` in a Responses or Chat Completions integration. [Source](https://developers.openai.com/api/docs/guides/latest-model?site_locale=en)
- Start a new integration with `reasoning.effort` set to `medium`. Use `low` instead of unsupported `none`. [Source](https://developers.openai.com/api/docs/guides/latest-model?site_locale=en)
- Use the Responses API when the workflow needs tool calling. [Source](https://developers.openai.com/api/docs/guides/latest-model?site_locale=en)
- For multi-turn work, keep the prompt prefix unchanged. Append new instructions so reasoning context and cache eligibility are preserved. [Source](https://developers.openai.com/api/docs/guides/latest-model?site_locale=en)
- Put reusable instructions in the first `developer` message in `input`. Use top-level `instructions` for request-specific guidance. [Source](https://developers.openai.com/api/docs/guides/latest-model?site_locale=en)
- State repository conventions when requesting code changes. The model documentation recommends making those constraints explicit. [Source](https://developers.openai.com/api/docs/guides/latest-model?site_locale=en)
- Treat higher-risk cybersecurity assistance as restricted. Use authorized defensive-access programs where applicable, because the standard launch has tighter controls. [Source](https://openai.com/index/introducing-gpt-6-2-astra-sol/?source=announcement)

### Additional evidence

- 2026-12-02: GPT-6.2 Astra: OpenAI's system card says UK AISI received early access for a pre-deployment vulnerability-identification evaluation using synthetic challenges. It explicitly says the evaluation did not test exploitation, agentic operation, or end-to-end attack capability. [Source](https://deploymentsafety.openai.com/gpt-6-2-astra-sol/safeguards)
- 2026-12-02: The Guardian reports that GPT-6.2 Astra cracked the AISI test in 5 hours and 18 minutes. [Source](https://www.theguardian.com/technology/2026/dec/01/openai-frontier-model-cracks-uk-most-sophisticated-cyber-test-five-hours)
- 2026-12-02: AISI says GPT-6.2 Astra autonomously compromised a simulated hardened network with safeguards disabled. Its fastest solve took 5 hours 18 minutes. [Source](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date)

### Subsequent developments

- 2026-11-17: GPT-6.2 Astra: OpenAI released the model for API access. It also became available in ChatGPT Work and Codex for eligible users and enabled workspaces. [Source](https://help-lb.openai.com/zh-hans-cn/articles/9624314-model-release-notes)

### Limits and open questions

- The independently public UK AISI material located during this research does not provide enough detail to reproduce the reported five-hour result.
- OpenAI's system card says the relevant AISI vulnerability-identification evaluation used synthetic challenges. It did not test exploitation, agentic operation, or an end-to-end attack. Claims beyond that scope should not be generalized from this event.
- No dated practitioner report with a verifiable, reproducible workflow was retained.

<!-- Retained base: 27bc2e1fed3b5e6eaaf820ed3874cd2239d53542; article blob: 205e3ccb8efa1445d2f4fec4c70c98d4df7b453c -->
