---
title: "Typesafe: typesafe-jev-valuation — Typesafe Jev Valuation"
category: "organizations"
date: 2026-11-30
tags: ["organization", "typesafe", "typesafe-jev-valuation"]
aliases: ["Typesafe: typesafe-jev-valuation"]
---

# Typesafe: typesafe-jev-valuation — Typesafe Jev Valuation

Typesafe: typesafe-jev-valuation is an organization building Jev, a hosted decision model for software teams.

**Development line:** organization:typesafe · thread typesafe-jev-valuation  
**Last event:** 2026-11-30 · 4 dated since 2026-09-15 · **Researched:** 2026-12-01 · confidence: medium

## What it is

TypeSafe AI develops Jev for teams that route, score, and classify software inputs. It returns typed Choice, Score, and Boolean answers with probabilities, evaluates inputs in parallel, and provides confidence signals. Jev does not generate free text. TypeSafe labels its image, box, and long-context features experimental. Use it for bounded decisions, with escalation when the result is uncertain, not for open-ended generation.

## Development line

- **2026-09-15 — Typesafe: typesafe-jev-valuation update.** TypeSafe AI released Jev in early access as its first public System One model. It returns typed probabilistic decisions instead of generated text. (found in research)
- **2026-09-16 — Typesafe: typesafe-jev-valuation update.** Vercel made Jev available through AI Gateway as `typesafe-ai/jev`, including evaluation-model support. (found in research)
- **2026-10-14 — Typesafe: typesafe-jev-valuation update.** TypeSafe released Jev 1.14.0 in preview with experimental image support, the `box` type, and opt-in longer-context access. It advised against using the experimental features in production. (found in research)
- **2026-11-30 — Typesafe launches Jev classification model and raises nearly $1B.** Typesafe introduced Jev around mid-September 2026. It is a model that selects from predefined options and outputs probabilities. OpenAI reportedly showed a comparable offering about two weeks later. By late November, Google and Microsoft reportedly had similar solutions. Typesafe has also reportedly raised nearly one billion dollars in investment.
  - The reported financing was $870 million at a reported $7.5 billion valuation. Andreessen Horowitz led it, with Sequoia and DCVC participating. This narrows the reported “nearly $1B” figure. (2026-10-09) — <https://techcrunch.com/2026/10/09/the-maker-of-non-text-ai-model-jev-valued-at-7-5b-just-weeks-after-launch/>

## What changed

Jev moved from early access to gateway availability, then to a 1.14 preview with experimental image input, a box output type, and longer-context access. Public reporting puts the financing figure in the reviewed report at $870 million and the reported valuation at $7.5 billion, rather than an unspecified amount near $1 billion.

## How to use this

1. Choose a bounded decision task, such as routing, urgency scoring, or a guardrail check. Define the permitted answer types and options.
  — <https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway>
2. Pass shared application state and a named map of questions to the evaluation call using `typesafe-ai/jev`.
  — <https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway>
3. Automate clear outcomes. Send uncertain outcomes to review using the returned probabilities and confidence metadata.
  — <https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway>

## Best practices

- Calibrate probability and confidence thresholds against labeled examples from the actual workflow before automating outcomes.
  — <https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway>
- Keep production context bounded. TypeSafe says longer contexts reduce reliability and recommends limiting them.
  — <https://typesafe.ai/blog/jev-1-14>
- Test model releases with your own use cases. Vendor measurements are not sufficient evidence on their own.
  — <https://typesafe.ai/blog/jev-1-14>

## What practitioners say

- One Workers AI user reported routing uncertain middle-band results to a human or larger model. They recommended using the top probability instead of normalized confidence when the number of options varies. (2026-09-21)
  — <https://www.reddit.com/r/CloudFlare/comments/1wmjsj2/typesafes_jev_the_decisiononly_model_is_on/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The reported $870 million financing and $7.5 billion valuation were corroborated by secondary reporting, not by a TypeSafe financing announcement reviewed here.
- No public evidence reviewed here substantiates the claim that OpenAI, Google, and Microsoft released comparable products within the stated interval.
- The current production default model version and direct-access availability were not independently verified from TypeSafe’s console.

## Sources

| source | title | read |
|---|---|---|
| https://typesafe.ai/ | Home - TypeSafe AI | 2026-12-01 |
| https://typesafe.ai/blog/introducing-system-one-models-and-jev | Introducing System One Models & Jev | 2026-12-01 |
| https://vercel.com/changelog/typesafe-ai-jev-now-available-on-ai-gateway | TypeSafe AI's Jev now available on AI Gateway | 2026-12-01 |
| https://techcrunch.com/2026/10/09/the-maker-of-non-text-ai-model-jev-valued-at-7-5b-just-weeks-after-launch/ | The maker of non-text AI model Jev valued at $7.5B just weeks after launch | 2026-12-01 |
| https://typesafe.ai/blog/jev-1-14 | Jev: For the builders AND dreamers | 2026-12-01 |
| https://www.reddit.com/r/CloudFlare/comments/1wmjsj2/typesafes_jev_the_decisiononly_model_is_on/ | TypeSafe's Jev \(the "decision-only" model\) is on Workers AI as typesafe/jev | 2026-12-01 |
| https://www.ithome.com/1/011/170.htm | 决策模型 Jev 爆火，开发商 TypeSafe AI 估值已达 75 亿美元 | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** organization:typesafe, thread typesafe-jev-valuation, 4 dated events 2026-09-15 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
