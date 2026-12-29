---
title: "MiniMax M4"
category: "projects"
date: 2026-12-04
tags: ["minimax-generative-media", "minimax-m4", "minimax_speech_02", "minimax_video_generation", "project"]
aliases: ["MiniMax M4"]
---

# MiniMax M4

**Development line:** project:minimax-m4 · thread minimax-generative-media  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: high

## What it is

MiniMax M4 is a hosted native multimodal model for developers on the MiniMax API, M Plan or MiniMax Code.

What it does:

- Long-horizon coding
- Tool-assisted agent work
- Computer use
- Code-driven creative workflows

Limit: 2.74T total parameters, 66B active parameters per token, a 1M-token context window. Weights are planned, not downloadable.

Use the hosted products today. Do not plan a self-hosted deployment until weights and a licence are published.

## Development line

- **2026-12-04 — MiniMax releases M4 model adapted for Huawei Ascend 950DT.** MiniMax announced M4, available via API and MiniMax Code, with weights promised in the coming weeks. It says the model was adapted to Huawei Ascend 950DT. It also says a reworked attention mechanism cuts intermediate cache memory to a quarter and offloads cache to SSD. MiniMax claims benchmark results versus Kimi K3.1 and Claude Opus 5.5 on OSWorld. The figures are as MiniMax and its linked sources state them.
  - The release page names the model MiniMax M4 and gives 2.74T total parameters, 66B active parameters per token and a 1M-token context window. Weights will follow internal and third-party safety evaluations. So this is hosted access, not a finished release with downloadable weights. (2026-12-03) — <https://www.minimax.io/blog/m4>
  - The MiniMax Code product page lists M4 through the MiniMax API, M Plan and MiniMax Code. Announced international API rates are $0.80 per million uncached input tokens, $3.10 per million output tokens and $0.05 per million cached-input tokens. (2026-12-03) — <https://code.minimax.io/tools/minimax-m4>

## What changed

M4 adds a 1M-context multimodal model with MSA2 sparse attention and MFlashKV cache handling. Both aim to reduce HBM pressure during long-context inference. The model is meant for hosted coding-agent work.

## How to use this

1. Choose M4 in MiniMax Code and describe the project and its constraints. Inspect the result in the in-app browser, request revisions, then retest the changed result.
  — <https://code.minimax.io/tools/minimax-m4>
2. For API work, confirm that M4 is available to the account. Use the documented pricing and access route. Track billed token use separately from subscription quotas.
  — <https://www.minimax.io/blog/m4>

## Best practices

- Reuse context where it fits: the published cached-input rate is lower than the uncached-input rate. Check actual task cost against current account billing.
  — <https://code.minimax.io/tools/minimax-m4>
- Review generated output in the target environment. Test requested changes before sharing a public result.
  — <https://code.minimax.io/tools/minimax-m4>

## What practitioners say

- One practitioner saw substantially higher token use than with M3 and M3.1 Flash in initial testing. They recommend benchmarking your own workloads before relying on M4 for routine work. (2026-12-03)
  — <https://www.reddit.com/r/MiniMax_AI/comments/1ybvfn6/m4_was_released_this_morning/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No confirmed download date or licence for the M4 weights has been published.
- The technical-report PDF is confirmed as a public repository file, but its full text was not available to read.

## Sources

| source | title | read |
|---|---|---|
| https://www.minimax.io/blog/m4 | MiniMax M4: The Intelligence Frontier Under Compute Constraints | 2026-12-05 |
| https://github.com/MiniMax-AI/MiniMax-M4/blob/main/docs/MiniMax_M4_Technical_Report.pdf | MiniMax M4 Technical Report | 2026-12-05 |
| https://code.minimax.io/tools/minimax-m4 | MiniMax M4: 2.74T Multimodal AI Coding Model | 2026-12-05 |
| https://www.reddit.com/r/MiniMax_AI/comments/1ybvfn6/m4_was_released_this_morning/ | M4 was released this morning. | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:minimax-m4, thread minimax-generative-media, 1 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
