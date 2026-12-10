---
title: "Claude"
category: "projects"
date: 2026-12-09
tags: ["claude", "claude-product-development", "project", "riemann-hypothesis-proof-claude"]
aliases: ["Claude", "Claude 2.1"]
---

# Claude

Claude is Anthropic's AI model line; this page tracks its 100K and 200K context releases and the Lean-checked Riemann hypothesis proof.

**Development line:** project:riemann-hypothesis-proof-claude · thread claude-product-development  
**Last event:** 2026-12-09 · 4 dated since 2023-05-12 · **Researched:** 2026-12-10 · confidence: high

## What it is

Riemann-hypothesis Lean formalization is a public Lean development for researchers and formal-methods practitioners. It states the Riemann Hypothesis and generalized results for Dirichlet L-functions. It also provides a maintained readable edition and supports cached rebuilding and independent checking.

The original release had about 17 million lines. The maintained repository reports about 300,000 lines of code.

The formal theorem has strong machine-verification evidence. Understanding the mathematics still means reading the maintained proof and its guides.

## Development line

- **2023-05-12 — Claude expanded to 100K-token context windows.** On 2023-05-12, Anthropic announced that Claude could work with context windows of up to 100,000 tokens. That is a large step in how much text Claude can handle: long documents and extended conversations.
- **2023-11-22 — Claude 2.1 introduced a 200K-token context window.** On 2023-11-22, Anthropic introduced Claude 2.1 with a 200,000-token context window. It was a new Claude version, with reliability improvements described alongside the larger context.
- **2026-11-25 — Claude update.** A shorter Lean proof of the same theorems was released. An independent mathematical guide reports that the original had 175,187 files and about 17 million lines. It treats the shorter release as a separate artifact for study.
- **2026-12-09 — Riemann hypothesis proof obtained with Claude is published and confirmed in Lean.** On 20 November 2026, mathematician Levent Alpöge published a proof of the Riemann hypothesis developed with the Claude model. The Lean and Mathlib community confirmed its correctness the next day. The proof is about 17 million lines of code, and no person can yet read it in full. The same report recounts two earlier 2026 AI milestones. On 10 August a Claude research version raised the lower bound on the share of zeros on the critical line from 41.6% to 67.2%. On 6 October OpenAI published 377 results, including a proof of a quasi-Riemann hypothesis.
  - The joint Lean FRO and Mathlib Initiative statement separates four checks: the theorem statement, successful compilation, equivalence to Mathlib's RiemannHypothesis via two comparators, and validation of an inert exported proof by Lean's kernel and independent checkers. It supports formal verification. It does not claim that every person has read the proof. (2026-11-21) — <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
  - The maintained community repository says its main branch moved to a condensed edition on November 25. The original public release is preserved separately. The stated aims are readability, practical build performance and maintenance. This corrects the idea that only the 17-million-line artifact is available for study. (2026-12-10) — <https://github.com/leanprover-community/riemann-hypothesis>

## What changed

Treat the result as a verified Lean artifact with a maintained, much shorter edition. It is no longer just an unreadable original code release.

## How to use this

1. Clone the maintained Lean community repository, not only the original release.
  — <https://github.com/leanprover-community/riemann-hypothesis>
2. Restore the published cache with `lake exe cache get`, then run `lake build` to reproduce the project build.
  — <https://github.com/leanprover-community/riemann-hypothesis>
3. Start review from GUIDE.md, INDEX.md and the theorem statements in `src/Main.lean` and `src/Statements.lean`. Use the repository's comparator setup to check the exact formal targets.
  — <https://github.com/leanprover-community/riemann-hypothesis>

## Best practices

- Keep compilation and theorem-target verification apart. Confirm that the proved declarations match Mathlib's statement, then check the exported proof with more than one verifier.
  — <https://leanprover-community.github.io/blog/posts/riemann-hypothesis/>
- Use the pinned repository and its cache command before editing sources or build configuration, so the build uses the published inputs.
  — <https://github.com/leanprover-community/riemann-hypothesis>
- Read the maintained guide and index before interpreting the mathematics. A successful build does not explain the argument.
  — <https://github.com/leanprover-community/riemann-hypothesis>

## What practitioners say

- One Lean user found the shortened edition far easier to approach than the original, but still hard to comprehend. What is needed is explanatory material, not only a successful machine check. (2026-11-26)
  — <https://github.com/lsernau/grh-lean/issues/1>

## Superseded by this

- The original 17-million-line release is the only practical artifact for inspection or rebuilding.
  — <https://github.com/leanprover-community/riemann-hypothesis>

## Still unknown

- The primary Lean verification statement does not identify the exact public model version used during discovery.
- Machine checking establishes the formal artifact and target equivalence. It does not by itself give a human-readable exposition of every argument.

## Sources

| source | title | read |
|---|---|---|
| https://leanprover-community.github.io/blog/posts/riemann-hypothesis/ | Lean verification of the Riemann Hypothesis | 2026-12-10 |
| https://github.com/leanprover-community/riemann-hypothesis | GitHub - leanprover-community/riemann-hypothesis | 2026-12-10 |
| https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/index.html | Alpöge/Claude proof of the Generalized Riemann Hypothesis | 2026-12-10 |
| https://github.com/lsernau/grh-lean/issues/1 | I literally don't know how to comprehend this with my primitive brain · Issue \#1 · lsernau/grh-lean | 2026-12-10 |
| https://ssdnodes.com/learn/lang/zh-hans/claude-and-the-riemann-hypothesis-what-lean-checks | 黎曼猜想被证明了吗？Claude 参与的证明与 Lean 验证的边界 | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:riemann-hypothesis-proof-claude, thread claude-product-development, 4 dated events 2023-05-12 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
