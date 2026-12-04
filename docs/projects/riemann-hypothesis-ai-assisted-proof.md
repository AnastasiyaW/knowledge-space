---
title: "Riemann hypothesis AI-assisted proof: riemann-hypothesis-ai-assisted-proof-claim — Riemann Hypothesis Ai Assisted Proof Claim"
category: "projects"
date: 2026-12-03
tags: ["project", "riemann-hypothesis-ai-assisted-proof", "riemann-hypothesis-ai-assisted-proof-claim"]
aliases: ["Riemann hypothesis AI-assisted proof: riemann-hypothesis-ai-assisted-proof-claim"]
---

# Riemann hypothesis AI-assisted proof: riemann-hypothesis-ai-assisted-proof-claim — Riemann Hypothesis Ai Assisted Proof Claim

**Development line:** project:riemann-hypothesis-ai-assisted-proof · thread riemann-hypothesis-ai-assisted-proof-claim  
**Last event:** 2026-12-03 · 4 dated since 2026-11-20 · **Researched:** 2026-12-04 · confidence: medium

## What it is

Riemann hypothesis AI-assisted proof is a Lean formalization for mathematicians who need a machine-checkable theorem instead of a model answer.

- Formal library: build the proof library in Lean.
- Theorem comparison: compare its statement with Mathlib.
- Independent checking: inspect the proof through separate checkers.

The original release comprised 17 million lines of Lean code. The Lean and Mathlib communities certify the formal proof. Its mathematical exposition and Clay Prize outcome remain separate questions.

## Development line

- **2026-11-20 — Riemann hypothesis AI-assisted proof: riemann-hypothesis-ai-assisted-proof-claim update.** A Lean library was released. Its author described it as proving the Riemann hypothesis and extending to the generalized Riemann hypothesis for Dirichlet L-functions. (found in research)
- **2026-11-21 — Riemann hypothesis AI-assisted proof: riemann-hypothesis-ai-assisted-proof-claim update.** Lean FRO and the Mathlib Initiative certified the released formal proof. They checked its statement, compilation, theorem comparison, and proof export. (found in research)
- **2026-11-23 — Riemann hypothesis AI-assisted proof: riemann-hypothesis-ai-assisted-proof-claim update.** The author reportedly clarified that the 250,000-page figure was a joke. The author also accepted criticism that the released Lean source needed cleanup. (found in research)
- **2026-12-03 — AI-assisted proof of the Riemann hypothesis published, Clay Prize unresolved.** Anthropic mathematician Levent Alpoge published a claimed proof of the Riemann hypothesis prepared with Claude's assistance. Independent programs checked the Lean code against the accepted statement. The $1 million Clay Prize has not been awarded. Its rules require recognized publication, mathematical endorsement, and at least two years of waiting. Authorship for substantial AI contribution remains an open question.
  - The formal artifact was reported as 17 million lines of Lean code. The Lean FRO and Mathlib Initiative said its theorem was compared with Mathlib’s RiemannHypothesis using two tools. They also said the exported proof was checked by Lean’s kernel plus independent checkers. (2026-11-21) — <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
  - Clay’s published rules require a qualifying publication, two years after publication, and general acceptance by the global mathematics community before it considers a proposed solution. Formal verification alone is not a prize decision. (2018-09-26) — <https://www.claymath.org/millennium-problems/rules/>

## What changed

2026-11-20 — A Lean formalization of the Riemann hypothesis and a claimed extension to the generalized Riemann hypothesis for Dirichlet L-functions were released. 2026-11-21 — Lean FRO and the Mathlib Initiative reported statement comparison, successful builds, and checking by Lean’s kernel and independent checkers. 2026-11-23 — The author reportedly clarified that the widely repeated 250,000-page readable-proof figure was a joke, while acknowledging that the released Lean source needed cleanup.

## How to use this

1. Open the maintained community repository. Read its guide and theorem statements. Select either the current readable edition or the preserved original branch.
  — <https://github.com/leanprover-community/riemann-hypothesis>
2. Before editing sources or build configuration, restore the documented caches with `lake exe cache get`. Then run `lake build`.
  — <https://github.com/leanprover-community/riemann-hypothesis>
3. Check that Main.lean proves the isolated Mathlib statements. Review the comparator and checker results, because successful compilation alone is not sufficient.
  — <https://github.com/leanprover-community/riemann-hypothesis>

## Best practices

- Separate four questions: is the target statement correct, does the library build, does the proved theorem match that statement, and does an independent checker accept the export?
  — <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
- Use the maintained condensed edition for study and contribution. Retain the original branch when historical reproducibility matters.
  — <https://github.com/leanprover-community/riemann-hypothesis>
- Do not infer Clay Prize eligibility from formal verification. Apply Clay’s publication, waiting-period, and community-acceptance criteria separately.
  — <https://www.claymath.org/millennium-problems/rules/>

## What practitioners say

- Mathematics-community discussion treats reproducibility with comparable access to the AI system as an open practical question. It also debates attribution for the result. (2026-11-20)
  — <https://www.reddit.com/r/mathematics/comments/1y14vpo/levent_alp%C3%B6ge_claims_to_have_found_a_proof_of_the/>

## Superseded by this

- The initial status of the release as an unverified formal-code claim is obsolete for formal-verification purposes.
  — <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
- The description of a literal 250,000-page readable proof is obsolete.
  — <https://www.ithome.com/1/031/476.htm>

## Still unknown

- The public sources identify Claude but do not name a released model version.
- Formal verification establishes the encoded theorem and proof artifact. The sources do not yet provide a conventional human-readable proof exposition or an independent Clay Prize decision.
- The clarification about the 250,000-page figure is reported by a Chinese technology publication rather than a primary archived statement.

## Sources

| source | title | read |
|---|---|---|
| https://alpo.ge/remark.pdf | A remark by Levent Alpöge | 2026-12-04 |
| https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | Lean verification of the Riemann Hypothesis | 2026-12-04 |
| https://github.com/leanprover-community/riemann-hypothesis | leanprover-community/riemann-hypothesis | 2026-12-04 |
| https://www.claymath.org/millennium-problems/rules/ | Rules for the Millennium Prize Problems | 2026-12-04 |
| https://www.ithome.com/1/031/476.htm | Anthropic mathematician clarifies the Claude Riemann-hypothesis proof controversy | 2026-12-04 |
| https://www.reddit.com/r/mathematics/comments/1y14vpo/levent_alp%C3%B6ge_claims_to_have_found_a_proof_of_the/ | Levent Alpöge claims to have found a proof of the Riemann Hypothesis | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:riemann-hypothesis-ai-assisted-proof, thread riemann-hypothesis-ai-assisted-proof-claim, 4 dated events 2026-11-20 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.