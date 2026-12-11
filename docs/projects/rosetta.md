---
title: "Rosetta"
category: "projects"
date: 2026-12-10
tags: ["project", "rosetta", "rosetta-reverse-engineering-model"]
aliases: ["Rosetta"]
---

# Rosetta

**Development line:** project:rosetta · thread rosetta-reverse-engineering-model  
**Last event:** 2026-12-10 · 1 dated since 2026-12-10 · **Researched:** 2026-12-11 · confidence: medium

## What it is

Rosetta is a rank-32 LoRA family on Inkling-2-Mini. It is for reverse engineers who need Ghidra pseudocode rewritten into C that behaves like the original binary.

The family has three parts:

- Rosetta: the main adapter.
- Rosetta-Fast: the same task with fewer tokens.
- Rosetta-Repair: an optional loop that feeds binary results back to the model.

The released adapter is 1.48 GB. The required Inkling-2-Mini backbone has 26.4B total and 3.4B active parameters. Use it to assist an analyst, with verification. It is not an unattended source-of-truth decompiler.

## Development line

- **2026-12-10 — Rosetta open-weight reverse-engineering model released.** On 2026-12-10 an open-weight reverse-engineering model called Rosetta was announced. It is built on Inkling-2-Mini (26B parameters) with Ghidra. It reported 91.4% on 454 previously unseen binaries, matching a roughly 750B-parameter GLM-5.4 at about 28 times smaller. With three feedback-repair cycles it reached 95.6%. Weights, datasets and a paper were released under Apache 2.0.
  - The release is a rank-32 LoRA family, not a standalone 26B checkpoint. The main Rosetta adapter, Rosetta-Fast and Rosetta-Repair all use Inkling-2-Mini. Rosetta-Repair is an optional three-turn counterexample-guided loop on the same weights, not a separate model. The reported 91.41% covers 454 out-of-distribution builds spanning 169 functions and is a fuzz-match measure. The repository reports numerical equality with GLM-5.4, which is not proof of general equivalence. (2026-12) — <https://github.com/HACKE-RC/rosetta>
  - The technical report describes four-stage reinforcement learning on 5,908 tasks. Its verifier combines sandboxing, differential fuzzing, ASan/UBSan, crash parity, readability gating and anti-invention checks. The headline OOD figure in the report is 91.41%, not the rounded 91.4%. (2026-12) — <https://zga-arxiv.unionpdf.com/pdf/2612.12500#page=1>

## What changed

Rosetta is now public as an open-weight adapter family. It comes with code, datasets, a verifier, reproduction material and a Ghidra-centered blind-decompilation workflow.

## How to use this

1. Install the project dependencies. Get the Inkling-2-Mini backbone and the Rosetta adapter, since Rosetta is an adapter and not an independent checkpoint.
  — <https://github.com/HACKE-RC/rosetta>
2. Produce Ghidra 12.2 output from a stripped binary. Run Rosetta in blind mode with the effort setting you want: the project has low, medium and high.
  — <https://github.com/HACKE-RC/rosetta>
3. Treat the generated C as a candidate. Validate it against the binary with compilation, sanitizer and differential-fuzz checks. Use the repair loop only when binary feedback is available and the extra turns are acceptable.
  — <https://github.com/HACKE-RC/rosetta>

## Best practices

- Withhold the true function signature when evaluating blind decompilation. Keep a single greedy pass separate from the multi-turn repair workflow.
  — <https://github.com/HACKE-RC/rosetta>
- Run untrusted generated code in an isolated sandbox. Compare return values, output buffers, termination and crash behavior with the original binary, because readable or compilable output alone proves nothing.
  — <https://github.com/HACKE-RC/rosetta>
- Budget for the backbone as well as the adapter. Inkling-2-Mini is the required runtime model, and its publisher recommends human review, sandboxed agentic workloads and task-specific evaluation.
  — <https://huggingface.co/thinkingmachines/Inkling-2-Mini>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The released materials are first-party claims and a preprint. No independent reproduction of the benchmark results was identified.
- The public model and dataset pages named in the release could not be retrieved directly in this research session. Their current file inventory and terms were not inspected.
- No substantive community-use report about Rosetta itself was identified. Discussion of its base model does not show Rosetta deployment experience.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/HACKE-RC/rosetta | HACKE-RC/rosetta | 2026-12-11 |
| https://zga-arxiv.unionpdf.com/pdf/2612.12500#page=1 | Rosetta: Reinforcement Learning for Binary Decompilation via Differential Execution | 2026-12-11 |
| https://huggingface.co/thinkingmachines/Inkling-2-Mini | thinkingmachines/Inkling-2-Mini | 2026-12-11 |
| https://www.arex-research.com/articles/5d035ef2-dcb2-44e9-a837-9b035d67e529 | 独立开发者 HACKE-RC 开源 Rosetta 反编译模型：3.4B 激活参数自称追平 ~750B 模型，权重、数据集与论文一并公开 | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:rosetta, thread rosetta-reverse-engineering-model, 1 dated events 2026-12-10 → 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
