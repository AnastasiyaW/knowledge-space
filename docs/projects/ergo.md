---
title: "Ergo: ergo-open-weight-model-release — Ergo Open Weight Model Release"
category: "projects"
date: 2026-12-01
tags: ["ergo", "ergo-open-weight-model-release", "project"]
aliases: ["Ergo: ergo-open-weight-model-release"]
---

# Ergo: ergo-open-weight-model-release — Ergo Open Weight Model Release

Ergo is Amazon’s open-weight mixture-of-experts model for developers building coding agents and long-running software workflows.

**Development line:** project:ergo · thread ergo-open-weight-model-release  
**Last event:** 2026-12-01 · 1 dated since 2026-12-01 · **Researched:** 2026-12-01 · confidence: high

## What it is

Ergo supports self-hosting through vLLM or SGLang and managed inference through Amazon Bedrock. The 1.1T-parameter model has 55B active parameters per token and a 1M-token context window. Model-as-a-Service providers above $20 million in aggregate revenue need a separate Amazon agreement. Use Ergo when its serving footprint and license fit the deployment. Amazon’s benchmark comparisons are vendor-reported until independent reproduction.

## Development line

- **2026-12-01 — Amazon pitches open-weight model Ergo as US answer to Chinese open models.** Amazon presented Ergo as a US counterpart to leading Chinese open models such as Kimi K3.1 Pro. It cited DeepSWE at 74.2% and FrontierSWE v2 at 31.5%, leading US open-weight models but trailing top Chinese models slightly. The license is not fully open: AI providers with over $20 million in revenue need a separate agreement with Amazon.
  - Amazon released Ergo-1.0 as a 1.1T-parameter mixture-of-experts model with 55B active parameters per token, a 1M-token context window, and downloadable MXFP4, MXFP8, and BF16 variants. The 74.2% DeepSWE and 31.5% FrontierSWE v2 results come from Amazon. The license exempts internal use and non-model-service product features from the $20 million Model-as-a-Service agreement condition. (2026-12-01) — <https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html>

## What changed

Ergo is Amazon’s active open-weight model for agentic coding. It is available as downloadable weights and through Bedrock cross-Region inference.

## How to use this

1. Choose managed Bedrock inference or self-hosting. For Bedrock, invoke an inference profile such as `global.amazon.ergo-1.0`, not the base model ID. In-Region inference is unsupported. — [AWS coding-tools guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html)
2. For a coding-agent client, grant `bedrock:InvokeModel` and `bedrock:InvokeModelWithResponseStream`. Configure a Bedrock bearer token and set a non-`none` reasoning effort with an output limit of at least 8,192 tokens. — [AWS coding-tools guide](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html)
3. For self-hosting, download a documented precision variant and serve `Amazon-FMR/Ergo` with vLLM or SGLang through an OpenAI-compatible chat-completions endpoint. — [Hugging Face model page](https://huggingface.co/Amazon-FMR/Ergo)

## Best practices

- Check the Amazon Ergo Open-Weights License before redistribution or hosted inference. The $20 million condition applies to a Model-as-a-Service business, while internal use and ordinary product features are excluded. — [Amazon Ergo Open-Weights License](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html)
- Size storage and serving capacity before self-hosting. Amazon lists downloads of 626 GB for MXFP4, 1.17 TB for MXFP8, and 2.22 TB for BF16. — [Hugging Face model page](https://huggingface.co/Amazon-FMR/Ergo)
- For long multi-turn agent sessions on SGLang, use prefix caching to reuse system prompts, tool definitions, and repository context instead of recomputing them. — [SGLang and Miles announcement](https://www.lmsys.org/blog/2026-12-01-amazon-ergo)

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Amazon publishes benchmark comparisons and held-out evaluations, but independent reproduction was not located.
- Turbo-mode pricing is not yet announced.
- The current release is text-to-text; no multimodal workflow is documented in the model card.

## Sources

| source | title | read |
|---|---|---|
| https://the-decoder.com/amazon-pitches-open-weight-model-ergo-against-chinas-top-ai-but-restricts-resellers-above-20-million/ | Amazon pitches open-weight model Ergo against China’s top AI but restricts resellers above $20 million | 2026-12-02 |
| https://www.aboutamazon.com/amazon-ergo | Introducing Amazon Ergo: A fast, cost-effective open-weights model | 2026-12-02 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html | Amazon Ergo-1.0 | 2026-12-02 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html | Amazon Ergo Open-Weights License | 2026-12-02 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html | Use Amazon Ergo-1.0 with coding tools | 2026-12-02 |
| https://huggingface.co/Amazon-FMR/Ergo | Amazon-FMR/Ergo | 2026-12-02 |
| https://www.lmsys.org/blog/2026-12-01-amazon-ergo | SGLang and Miles Add Day-0 Support for Amazon Ergo | 2026-12-02 |
| https://www.unite.ai/zh-cn/amazon-releases-open-weight-ergo-model-for-agentic-coding/ | 亚马逊发布面向智能体编程的开放权重模型 Ergo | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:ergo, thread ergo-open-weight-model-release, 1 dated events 2026-12-01 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
