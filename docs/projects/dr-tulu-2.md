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

<!-- live-update:b8bdd908bd0862703aca77bdc36c584d84ebe07931d62bce59ce076444bca2eb -->
## 2026-12-02 — Ai2 releases DR Tulu 2 open research-agent stack

Ai2 released DR-Tulu2-4B, an open 4B deep-research model built on Qwen3.5-4B. The release also includes DR-Anything, code, data, and simulated search environments.

## 2026-12-02 — DR-Tulu2-4B adds an open tool-using research model

DR-Tulu2-4B is an Apache-2.0 English deep-research model for search and web-terminal tools. Ai2 says it was trained with direct RL, without SFT or teacher distillation.

### Usage and practices

- Run the repository's Docker quick start to start the bundled local search service. Then verify it with the documented query endpoint. [Source](https://github.com/allenai/dr-tulu2)
- Serve DR-Tulu2-4B with a compatible model server. Connect the search and terminal tools, then pass a research question through the agent environment. [Source](https://github.com/allenai/dr-tulu2)
- For domain adaptation, build a DR-Anything environment from a document collection and seeds. Then continue training the released model there. [Source](https://huggingface.co/allenai/DR-Tulu2-4B)
- Treat the checkpoint as a tool-using research agent. Give it search and web-terminal access instead of relying only on its parametric knowledge. [Source](https://huggingface.co/allenai/DR-Tulu2-4B)
- Keep the supporting passages and check that citations support each claim. Require editorial review before publishing generated reports. [Source](https://huggingface.co/allenai/DR-Tulu2-4B)
- Evaluate it with the retriever and tool setup planned for deployment. The model card identifies tool access and the retrieval mechanism as performance factors. [Source](https://huggingface.co/allenai/DR-Tulu2-4B)

### Additional evidence

- 2026-12-02: The release also includes DR-Anything, the training infrastructure, simulated environments, methodology, and code. Ai2 describes it as the second of four Beyond the Model releases. The reported 9-of-10 benchmark result is the developer's evaluation, not an independent reproduction. [Source](https://allenai.org/blog/dr-tulu2)
- 2026-12-02: The model card specifies Apache-2.0 licensing, English as the supported language, and use with a search environment or web-search API plus web-terminal tools. It recommends 24 GB VRAM, 32 GB RAM, and 10 GB free disk for one BF16, 128K-context session, excluding local-search data and indexes. [Source](https://huggingface.co/allenai/DR-Tulu2-4B)

### Subsequent developments

- 2025-11-18: Ai2 released the original DR Tulu recipe and an 8B example model. That release used supervised fine-tuning on teacher-generated trajectories before reinforcement learning. It supported custom search and browsing tools through MCP. [Source](https://allenai.org/blog/dr-tulu)

### Superseded guidance (retained for history)

- 2026-12-01: For DR Tulu 2, the original DR Tulu guidance to begin with teacher-generated SFT trajectories is superseded by direct RL from Qwen3.5-4B without SFT or teacher distillation. [Source](https://allenai.org/blog/dr-tulu2)

### Limits and open questions

- The reported benchmark leadership and no-sim-to-real-gap result come from Ai2's release materials. No independent reproduction or practitioner report was found.
- No qualifying Simplified-Chinese primary or implementation source was found in the Chinese-language search lane.

<!-- Retained base: 27bc2e1fed3b5e6eaaf820ed3874cd2239d53542; article blob: 3b10349a8614cb24cc127962495228d795c9b753 -->
