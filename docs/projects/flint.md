---
title: "Flint: recursive-flint-model-release — Recursive Flint Model Release"
category: "projects"
date: 2026-12-04
tags: ["flint", "project", "recursive-flint-model-release"]
aliases: ["Flint: recursive-flint-model-release"]
---

# Flint: recursive-flint-model-release — Recursive Flint Model Release

Flint 1.1 is Recursive's open-weight coding model for developers running software agents, with 39.8B parameters and 262,144-token context.

**Development line:** project:flint · thread recursive-flint-model-release  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: medium

## What it is

Flint 1.1 is Recursive's open-weight mixture-of-experts coding model for developers running software agents. It suits teams that can validate generated code and run a compatible local or hosted inference stack.

Abilities:

- codebase investigation
- bug fixing
- feature implementation
- test writing
- reasoning
- multi-turn tool calls

It has 39.8B total parameters, about 2.5B active per token, and a 262,144-token context configuration.

## Development line

- **2026-12-04 — Recursive releases Flint 1.1 coding MoE model.** Recursive released Flint 1.1, an updated mixture-of-experts coding model. It has 39.8B total parameters (2.5B active per token) and a 262,144-token context window. The announcement reports better benchmark results, lower tool-call error rates, and robustness under simulated NVFP4 quantization. The weights are open under Apache 2.0, and the BF16 version is about 80 GB.
  - An OpenRouter listing gives Flint 1.1's publication date as 2026-12-02. That puts public availability on that provider before the reviewed release label. The listing names the API model recursive/flint-v1.1:free, with a 262K context window and tool calling. (2026-12-02) — <https://openrouter.ai/zh-CN/recursive/flint-v1.1:free>
  - The model card describes Flint 1.1 as a coding mixture-of-experts model. It lists 39.8B total parameters, about 2.5B active per token, a documented 262,144-token context configuration, Apache 2.0 licensing, and OpenAI-compatible tool calls. (undated) — <https://huggingface.co/RecursiveSI/flint-v1.1?library=transformers>

## What changed

Flint 1.1 is a newly post-trained Flint checkpoint. It keeps the earlier pretrained base. The coding-agent release configuration, the serving kit and the inference guidance are what changed.

## How to use this

1. For BF16 deployment, download RecursiveSI/flint-v1.1 and serve it with the supplied SGLang kit on a compatible B300 or H200 GPU replica.
  — <https://huggingface.co/RecursiveSI/flint-v1.1>
2. Call the OpenAI-compatible endpoint with the checkpoint chat template. When a tool-using session continues, keep the returned reasoning\_content in the conversation history.
  — <https://huggingface.co/RecursiveSI/flint-v1.1>
3. For local inference on Apple Silicon, use the separately published Flint 1.1 INT4 MLX weights through mlx-lm or an OpenAI-compatible MLX server.
  — <https://huggingface.co/RecursiveSI/flint-v1.1-int4>

## Best practices

- Keep the documented sampling defaults unless your own workload evaluation supports a change: temperature 1.0, top-p 0.95, top-k 20, and at least 32,768 output tokens for hard problems, reasoning included.
  — <https://huggingface.co/RecursiveSI/flint-v1.1>
- Test generated code before applying it. Review consequential changes. Enforce permissions and execution boundaries for tools in the application.
  — <https://huggingface.co/RecursiveSI/flint-v1.1>
- Evaluate the exact checkpoint precision and inference runtime you plan to run. The documented context capacity does not guarantee equal accuracy at every sequence length.
  — <https://huggingface.co/RecursiveSI/flint-v1.1>

## What practitioners say

- One practitioner compared Flint 1.1 against Inkling 2 Mini. In that test Flint 1.1 made unreliable tool calls and left coding tasks unfinished, and it placed behind the alternatives. (2026-12-03)
  — <https://www.reddit.com/r/LocalLLaMA/comments/1ybsal0/i_benchmarked_flint_11_against_inkling_2_mini_q4/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The provider listing gives 2026-12-02 as the publication date, while the reviewed event is dated 2026-12-04. The reason for the two dates is not established.
- No independent benchmark report was found that validates the model-card performance and quantization claims on a representative coding workload.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/RecursiveSI/flint-v1.1 | RecursiveSI/flint-v1.1 | 2026-12-05 |
| https://huggingface.co/RecursiveSI/flint-v1.1-int4 | RecursiveSI/flint-v1.1-int4 | 2026-12-05 |
| https://openrouter.ai/zh-CN/recursive/flint-v1.1:free | Recursive: Flint 1.1 \(free\) | 2026-12-05 |
| https://www.reddit.com/r/LocalLLaMA/comments/1ybsal0/i_benchmarked_flint_11_against_inkling_2_mini_q4/ | I benchmarked Flint 1.1 against Inkling 2 Mini \(Q4 and Q8\) | 2026-12-05 |
| https://huggingface.co/RecursiveSI/flint-v1.1?library=transformers | Recursive Flint 1.1 | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:flint, thread recursive-flint-model-release, 1 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
