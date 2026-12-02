---
title: "DR Tulu 2: dr-tulu-2-release — Dr Tulu 2 Release"
category: "projects"
date: 2026-12-01
tags: ["dr-tulu-2", "dr-tulu-2-release", "project"]
aliases: ["DR Tulu 2: dr-tulu-2-release"]
---

# DR Tulu 2: dr-tulu-2-release — Dr Tulu 2 Release

DR Tulu 2 is a 4B-parameter deep-research agent for teams using search and web-terminal tools.

**Development line:** project:dr-tulu-2 · thread dr-tulu-2-release  
**Last event:** 2026-12-01 · 2 dated since 2025-11-18 · **Researched:** 2026-12-02 · confidence: high

## What it is

DR Tulu 2 is Apache-2.0 software for research teams that can connect a model to search and web-terminal tools. It searches sources, reads documents, and produces short answers or long reports.

It is English-only and specialized for research. It is not intended for open-ended coding or use without tools. Use it for research-agent experiments and domain adaptation, not as a standalone general agent.

## Development line

- **2025-11-18 — DR Tulu 2: dr-tulu-2-release update.** The preceding DR Tulu release introduced an open end-to-end recipe for long-form deep research and an 8B agent. That earlier line is what DR Tulu 2 extends. (found in research)
- **2026-12-01 — DR Tulu 2 open deep research agent introduced.** An announcement on 2026-12-01 introduced DR Tulu 2, an open deep research agent trained in diverse simulated environments.
  - The release calls the model DR-Tulu2-4B. It is a 4B-parameter agent trained without distillation. The release includes model weights, methodology, DR-Anything training infrastructure, and simulated environments. (2026-12-01) — <https://allenai.org/blog/dr-tulu2>

## What changed

The current release makes a Qwen3.5-4B-based research agent, its weights, training methodology, DR-Anything infrastructure, and simulated environments available.

The agent was trained with reinforcement learning, without supervised fine-tuning or teacher distillation. Its released environments cover general-web, science, and finance research.

## How to use this

1. Run the repository's Docker quick start to start the bundled local search service.
  — <https://github.com/allenai/dr-tulu2>
2. Connect the agent to search and web-terminal endpoints. Then submit an information-seeking question for iterative research and a final answer or report.
  — <https://huggingface.co/allenai/DR-Tulu2-4B>
3. For domain adaptation, build a new search environment with DR-Anything and continue training on it.
  — <https://huggingface.co/allenai/DR-Tulu2-4B>

## Best practices

- Keep supporting passages for claims. Verify that citations support those claims, and require editorial review before publishing reports.
  — <https://huggingface.co/allenai/DR-Tulu2-4B>
- Use it with search and web-terminal tools for information-seeking research. Do not treat it as an open-ended coding agent or rely on parametric knowledge alone.
  — <https://huggingface.co/allenai/DR-Tulu2-4B>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public repository's checkpoint table orders the stages General Web, Finance, then Science. The model card describes General Web, Science, then Finance. The release materials do not resolve this discrepancy.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/blog/allenai/dr-tulu2 | Introducing DR Tulu 2: An open deep research agent trained in diverse simulated environments | 2026-12-02 |
| https://allenai.org/blog/dr-tulu2 | Introducing DR Tulu 2: An open deep research agent trained in diverse simulated environments | 2026-12-02 |
| https://huggingface.co/allenai/DR-Tulu2-4B | allenai/DR-Tulu2-4B | 2026-12-02 |
| https://github.com/allenai/dr-tulu2 | allenai/dr-tulu2 | 2026-12-02 |
| https://allenai.org/blog/dr-tulu | DR Tulu: An open, end-to-end training recipe for long-form deep research | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:dr-tulu-2, thread dr-tulu-2-release, 2 dated events 2025-11-18 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. The dated supersedes section above is the authority for what is obsolete.
