---
title: "Nanbeige4.3-3B"
category: "projects"
date: 2026-12-09
tags: ["nanbeige-model-line", "nanbeige4-3-3b", "project"]
aliases: ["Nanbeige4.3-3B"]
---

# Nanbeige4.3-3B

Nanbeige4.3-3B is an open-weight 3B model for running local chat, reasoning and tool-using agents.

**Development line:** project:nanbeige4-3-3b · thread nanbeige-model-line  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Nanbeige4.3-3B is an open-weight text-generation model for practitioners who deploy local chat, reasoning and tool-using agents. It supports English and Chinese, configurable thinking and tool calling. It runs in Transformers, SGLang, vLLM, llama.cpp, Ollama and LM Studio.

It has 3B non-embedding parameters and a 512K maximum context. Official local files run from 2.60 GiB (Q4\_K\_M) to 7.77 GiB (BF16). It is a practical self-hosted option when a compact model and control over the runtime matter more than a managed API.

## Development line

- **2026-12-09 — Nanbeige4.3-3B language model released.** Nanbeige LLM Lab released Nanbeige4.3-3B, a compact model with about 3 billion non-embedding parameters and a 512K-token context window. It uses a recurrent Transformer with layer re-traversal and was trained with the larger Nanbeige4.3-33B. In the developers' own testing, it beats models up to 4B parameters and some 9B and 15B-class models. Weights are under Apache 2.0, with quantized GGUF versions for local use.
- **2026-12-09 — Kanzhun-linked Nanbeige4.3-3B model released.** The linked post reports a new model named Nanbeige4.3-3B, attributed to a Chinese company described as Kanzhun. It calls the model a roughly 4B-parameter looped transformer that runs on phone CPUs, with benchmark results near Opus 4.1. The post itself does not verify the benchmark or naming claims.
- **2026-12-09 — other reporting on this date.**
  - The release material names the model Nanbeige/Nanbeige4.3-3B and adds 4.17B total parameters, with 22 shared layers traversed twice. The stated 3B count excludes embeddings. (2026-12-09) — <https://quidproquo.cc/posts/daily/2026-12-09-model-nanbeige-nanbeige4-3-3b/>
  - The public model-card summary supports an open-weight Apache-2.0 release with no official paid API. It does not support treating a mobile-CPU or frontier-model comparison as an established product capability. (2026-12-09) — <https://quidproquo.cc/posts/daily/2026-12-09-model-nanbeige-nanbeige4-3-3b/>

## What changed

The release added a 3B non-embedding-parameter Looped Transformer distilled from Nanbeige4.3-33B. It comes with official full-precision and quantized formats for local deployment.

## How to use this

1. Load the BF16 model with Transformers and its required custom code. Apply the supplied chat template before generation.
  — <https://huggingface.co/Nanbeige/Nanbeige4.3-3B>
2. Serve the full model through vLLM or SGLang when you need an OpenAI-compatible local endpoint.
  — <https://huggingface.co/Nanbeige/Nanbeige4.3-3B>
3. For a local quantized setup, run the official Q6\_K GGUF with llama.cpp or Ollama. Choose Q4\_K\_M when memory is tight or a longer context matters more.
  — <https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF>

## Best practices

- Set preserve\_thinking=false for ordinary chat and question answering. Set it to true for multi-turn tool use, office tasks or coding agents.
  — <https://huggingface.co/Nanbeige/Nanbeige4.3-3B>
- Pass tools through the chat template and prefer the XML tool-call format. JSON still works for compatibility.
  — <https://huggingface.co/Nanbeige/Nanbeige4.3-3B>
- Use Q6\_K as the balanced local tier for 8–16 GB devices. Use Q4\_K\_M for 8 GB devices or longer-context work, with KV-cache quantization where memory is constrained.
  — <https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public sources reviewed do not independently validate claims of phone-CPU performance or parity with an Opus-class model.
- The official Hugging Face pages back the vendor benchmark claims and the deployment instructions. The material reviewed has no independent benchmark replication.
- No dated public evidence was found that establishes the exact corporate relationship implied by the Kanzhun attribution.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/Nanbeige/Nanbeige4.3-3B | Nanbeige/Nanbeige4.3-3B · Hugging Face | 2026-12-10 |
| https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF | Nanbeige/Nanbeige4.3-3B-GGUF · Hugging Face | 2026-12-10 |
| https://quidproquo.cc/posts/daily/2026-12-09-model-nanbeige-nanbeige4-3-3b/ | 模型卡｜Nanbeige4.3-3B — quidproquo | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:nanbeige4-3-3b, thread nanbeige-model-line, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
