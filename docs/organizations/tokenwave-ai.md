---
title: "TokenWave AI: ai-agent-evaluation — Ai Agent Evaluation"
category: "organizations"
date: 2026-11-28
tags: ["ai-agent-evaluation", "organization", "tokenwave-ai"]
aliases: ["TokenWave AI: ai-agent-evaluation"]
---

# TokenWave AI: ai-agent-evaluation — Ai Agent Evaluation

TokenWave AI: ai-agent-evaluation — Ai Agent Evaluation is a coding-agent benchmark for teams assessing agents in simulated software organizations.

**Development line:** organization:tokenwave-ai · thread ai-agent-evaluation  
**Last event:** 2026-11-28 · 3 dated since 2026-11-15 · **Researched:** 2026-11-29 · confidence: high

## What it is

TokenWave AI: SWE-CoWork is a coding-agent benchmark for teams assessing agents in simulated software organizations. It provides real repositories, workplace records, simulated colleagues, hidden tests, and reproducible task packages.

The benchmark covers 101 assignments across 11 languages and 12 domains. Each task has an eight-hour budget. Use it to test complete-task delivery and requirement tracking, not as a standalone model leaderboard.

## Development line

- **2026-11-15 — TokenWave AI: ai-agent-evaluation update.** TokenWave AI submitted SWE-CoWork to arXiv as a software-engineering preprint. The paper describes the benchmark and reports results for 11 models.
- **2026-11-28 — TokenWave AI study shows AI agents fail over 90% of real-world tasks in virtual IT companies.** TokenWave AI researchers evaluated agents performing programmer workflows inside a virtual IT company. Models including Claude Opus 5.5 and GPT-6 Astra completed fewer than 8% of tasks.
- **2026-11-28 — TokenWave AI Finds AI Agents Fail Over 90% of Real-World Engineering Tasks.** TokenWave AI researchers evaluated agents acting as software engineers in a virtual IT company. Models including Claude Opus 5.5 and GPT-6 Astra completed under 8% of real-world tasks.
- **2026-11-28 — other reporting on this date.**
  - The underlying study is SWE-CoWork, a preprint covering 101 assignments in 101 repositories, 11 programming languages, and 12 domains. Agents work with 26 simulated colleagues and private tests. Its complete-task metric requires every F2P and P2P test to pass, rather than counting partial test success. (2026-11-15) — <https://arxiv.org/abs/2611.20218>
  - The preprint reports 7.92% complete-task resolution for GPT-6 Astra and 6.93% for Claude-Opus-5.5. Their F2P rates were 62.91% and 63.84%. This separates partial new-behavior tests from end-to-end assignment completion. (2026-11-15) — <https://arxiv.org/abs/2611.20218>
  - The preprint reports that the two leading models pass about 63% of F2P tests but complete fewer than 8% of assignments. It identifies Claude-Opus-5.5 at 63.84% F2P and 6.93% task pass rate, and GPT-6 Astra at 62.91% F2P and 7.92% task pass rate, among 11 evaluated models. (2026-11-15) — <https://arxiv.org/abs/2611.20218>

## What changed

2026-11-15 — TokenWave AI submitted the SWE-CoWork preprint. It introduced a benchmark in which agents recover distributed requirements, implement changes, and receive grades from hidden executable tests.

## How to use this

1. Clone the benchmark release, install its pinned dependencies, configure the colleague-model endpoint, and run the supplied environment check before pulling task images.
  — <https://github.com/TokenWave-AI/swe-cowork-bench>
2. Start one assignment, give the agent only the benchmark MCP server, then finish and inspect its fresh-container grade and run status.
  — <https://github.com/TokenWave-AI/swe-cowork-bench>
3. Use the dataset index to inspect task briefs and metadata. Use the full release for assignments because the dataset table lacks runtime and workplace assets.
  — <https://huggingface.co/datasets/Tokenwave-AI/swe-cowork?duplicate=true>

## Best practices

- Compare complete-task resolution with F2P and P2P rates. A high partial-test score does not establish that an agent delivered the whole assignment.
  — <https://github.com/TokenWave-AI/swe-cowork-bench>
- Run the supplied baseline and reference-solution controls before an evaluation. F2P nodes should fail on the baseline, and all nodes should pass on the gold solution.
  — <https://github.com/TokenWave-AI/swe-cowork-bench>
- Keep requirement discovery, implementation, verification evidence, and the final handoff linked. The study identifies losses across that chain as a reliability limit.
  — <https://arxiv.org/abs/2611.20218>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The paper is a preprint and has not been independently replicated.
- The compared systems did not use an identical harness: GPT-6 Astra used Codex, while the other evaluated models used Claude Code.
- The public release documents task execution and controls, but this research did not independently rerun the full benchmark.

## Sources

| source | title | read |
|---|---|---|
| https://arxiv.org/abs/2611.20218 | SWE-CoWork: Benchmarking Coding Agents as Digital Employees in Organizations | 2026-11-29 |
| https://github.com/TokenWave-AI/swe-cowork-bench | TokenWave-AI/swe-cowork-bench | 2026-11-29 |
| https://huggingface.co/datasets/Tokenwave-AI/swe-cowork?duplicate=true | SWE-CoWork Bench dataset | 2026-11-29 |
| https://tokenwave.ai/zh/ | TokenWave AI 中文主页 | 2026-11-29 |

## Agent brief {#agent-brief}

- **Subject:** organization:tokenwave-ai, thread ai-agent-evaluation, 3 dated events 2026-11-15 → 2026-11-28.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
