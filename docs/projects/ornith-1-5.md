---
title: Ornith-1.5
category: projects
date: 2026-08-20
tags: [ornith, ornith-1-5, project]
aliases: ["Ornith-1.5"]
---

# Ornith-1.5

**Development line:** `project:ornith-1-5` · thread `ornith-1-5`  
**Last event:** 2026-08-20 · 1 dated since 2026-08-20 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Ornith-1.5 is a family of MIT-licensed multimodal models for developers who need a local OpenAI-compatible endpoint instead of a closed API. — 9B Dense for one GPU and quantized builds. — 35B-A3B MoE with about 3B active parameters per token. — 397B MoE for multi-GPU serving. The base context is up to 262,144 tokens; 397B requires about 800 GB in bf16. Verdict: 35B-A3B is the practical server variant, 397B is a variant for multi-accelerator infrastructure.

## Development line

- **2026-08-20 — Ornith-1.5 release page and model collection were linked.** The line of 9B Dense, 35B MoE and 397B MoE extended Ornith-1.0 from scaffold and rollout generation to joint generation of tasks, scaffolds and rollouts for RL.

## What changed

2026-08-20 — Ornith-1.5 was released: the line of 9B Dense, 35B MoE and 397B MoE extended Ornith-1.0 from scaffold and rollout generation to joint generation of tasks, scaffolds and rollouts for RL.

Addition to the event: the 35B model is named Ornith-1.5-35B-A3B and activates about 3B parameters per token; the flagship Ornith-1.5-397B is declared as a 397B MoE.

## How to use this

From 2026-08-20, practitioners should treat Ornith-1.5 as a distinct release line and consult its linked official page and model collection before choosing a checkpoint or workflow.

1. Choose a checkpoint: 9B for a compact run, 35B-A3B for server-side reasoning/coding, 397B if a multi-GPU node is available.
  — <https://huggingface.co/collections/ornith-ai/ornith-15>
2. For 35B-A3B, install the current vLLM or SGLang and start an OpenAI-compatible server with a parser for reasoning and tool calls.
  — <https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B?hardware=b200>
3. Connect the client to the local /v1 endpoint and read the final answer from content, and the reasoning trace from reasoning_content.
  — <https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B?hardware=b200>
4. For a simple local test of 9B, load the checkpoint through a Transformers pipeline or run it through vLLM.
  — <https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/main>

## Best practices

- For ordinary tasks start with temperature=0.6, top_p=0.95 and top_k=20; the author's temperature=1.0 is intended for reproducing benchmarks.
  — <https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B?hardware=b200>
- Use a runtime no older than Transformers 5.8.1, vLLM 0.19.1 or SGLang 0.5.9 for 35B-A3B.
  — <https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B?hardware=b200>
- Do not enable YaRN/RoPE scaling for short requests: static scaling can degrade quality; pick the factor for the window you actually need.
  — <https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B?hardware=b200>

## Superseded by this

- 2026-08-20 — Ornith-1.5 replaces Ornith-1.0 as the current line for tasks where the full self-improvement loop matters; Ornith-1.0 remains the previous state, not a removed model.
- 2026-08-20 — for the 35B model the current checkpoint name is Ornith-1.5-35B-A3B, not the general “Ornith-1.5-35B”.

## Still unknown

- The first Ornith page is dated only “Aug. 2026”, so the exact day 2026-08-20 is confirmed by the input event, but not separately on the author's page.
- The stated benchmarks are the Ornith team's results; there is no independent reproduction in the primary sources used.
- The mobile variant Ornith-1.5-9B is mentioned in the announcement, but its separate current card and launch requirements were not checked.

## Sources

| source | title | read |
|---|---|---|
| https://ornith.ai/ornith_1_5.html | Ornith-1.5: From Self-Scaffolding to Self-Improvement | 2026-09-05 |
| https://huggingface.co/collections/ornith-ai/ornith-15 | Ornith-1.5 - a ornith-ai Collection | 2026-09-05 |
| https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B?hardware=b200 | ornith-ai/Ornith-1.5-35B-A3B | 2026-09-05 |
| https://huggingface.co/ornith-ai/Ornith-1.5-9B/tree/main | ornith-ai/Ornith-1.5-9B | 2026-09-05 |
| https://huggingface.co/ornith-ai/Ornith-1.5-397B/blame/main/README.md | README.md · ornith-ai/Ornith-1.5-397B | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:ornith-1-5`, thread `ornith-1-5`, 1 dated events 2026-08-20 → 2026-08-20.
- **Practical note:** From 2026-08-20, practitioners should treat Ornith-1.5 as a distinct release line and consult its linked official page and model collection before choosing a checkpoint or workflow.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
