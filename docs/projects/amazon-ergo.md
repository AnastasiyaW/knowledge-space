---
title: "Amazon Ergo: amazon-ergo-model-release — Amazon Ergo Model Release"
category: "projects"
date: 2026-12-01
tags: ["amazon-ergo", "amazon-ergo-model-release", "project"]
aliases: ["Amazon Ergo: amazon-ergo-model-release"]
---

# Amazon Ergo: amazon-ergo-model-release — Amazon Ergo Model Release

Amazon Ergo is an open-weight, text-only MoE model for developers and AI engineers building coding agents and professional automation.

## What it is

Amazon Ergo supports downloadable weights, self-hosting, SageMaker customization, and hosted Bedrock access. It has 1.1T total parameters, 55B active parameters, a 1M-token context window, and a 128K-token output limit. It is intended for text-only agentic work. Image, screenshot, and diagram workflows need a separate multimodal component.

**Development line:** project:amazon-ergo · thread amazon-ergo-model-release  
**Last event:** 2026-12-01 · 4 dated since 2026-12-01 · **Researched:** 2026-12-02 · confidence: high

## Development line

- **2026-12-01 — Amazon releases first open-weight model Ergo.** Amazon released Ergo, its first internally developed open-weight AI model. It is positioned as a U.S.-made model that lets enterprises avoid sharing prompts and data with proprietary model providers.
- **2026-12-01 — Amazon releases Ergo open-weights agentic model.** At AWS re:Invent 2026 \(day two\), Amazon announced Ergo, a 1.1-trillion-parameter MoE open-weights model from its Frontier Model Research unit. It targets enterprise agents and coding. It has a 1M-token context and text-only input. Its weights are on Hugging Face under the Amazon Ergo Open-Weights License. Bedrock pricing is $1/$3 per million input/output tokens. The benchmarks are mostly Amazon’s own runs. Amazon lists weaker general and scientific reasoning among the limitations.
- **2026-12-01 — Amazon Ergo open-weights model benchmarked and listed on OpenRouter.** An analyst reports that Amazon’s Ergo open-weights model has 1.1T total parameters, 55B active parameters, and a 1M-token context window. It is listed on OpenRouter at $1/$3 per million input/output tokens, with roughly 120 tokens/s throughput and zero data retention. The report calls it the second-best open-weights model in the author’s agentic benchmarks, behind Kimi K3. It says the training data runs to June 2026.
- **2026-12-01 — Amazon Ergo open-weights model benchmarked and listed on OpenRouter.** An author reports benchmark results for Amazon’s Ergo open-weights model. The report gives 1.1T total parameters, 55B active parameters, a 1M-token context window, training data up to June 2026, OpenRouter pricing of $1 input and $3 output per million tokens, and about 120 tokens per second throughput with zero data retention.
- **2026-12-01 — other reporting on this date.**
  - Amazon’s release documentation identifies Ergo as an open-weight, text-only MoE model for coding and agent workflows. It gives a 1M-token context window and 128K-token maximum output. (2026-12-01) — <https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8>
  - Amazon’s service card specifies the released model name as Amazon Ergo-1.0. It confirms 1.1T total parameters with 55B active per token, plus Bedrock and self-hosted deployment paths. (2026-12-01) — <https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8>
  - The public OpenRouter model page lists amazon/ergo-1.0 across several providers. Price, throughput, and availability figures differ by provider rather than forming one universal throughput result. (2026-12-02) — <https://openrouter.ai/amazon/ergo-1.0>
  - The public OpenRouter model page shows that provider-level routing and pricing can differ. A single listed rate or speed should not be treated as a model-wide guarantee. (2026-12-02) — <https://openrouter.ai/amazon/ergo-1.0>

## What changed

Amazon Ergo is available as downloadable open weights and as a hosted model. Teams can choose self-managed deployment or managed inference. Its release documentation defines a text-only, long-context model for coding and agent workflows. Self-hosting teams remain responsible for deployment, safety testing, and license compliance.

## How to use this

1. Choose managed Bedrock access, SageMaker customization, or self-hosted deployment according to the required control over infrastructure and data flow.
  — <https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8>
2. For local use, load Amazon-FMR/Ergo with Transformers. Format requests through its chat template or a compatible text-generation interface.
  — <https://huggingface.co/Amazon-FMR/Ergo>
3. For an OpenRouter integration, call the amazon/ergo-1.0 model. Select or constrain providers according to the applicable route characteristics.
  — <https://openrouter.ai/amazon/ergo-1.0>
4. Review the Amazon Ergo Open-Weights License before distributing, modifying, fine-tuning, or serving the weights.
  — <https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md>

## Best practices

- Evaluate the model on representative application data before production use, especially for the specific agent workflow and tool environment.
  — <https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8>
- Use Bedrock Guardrails or equivalent safeguards. Self-hosted and customized deployments remain the operator’s responsibility to test and govern.
  — <https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8>
- Treat image, screenshot, and diagram input as a separate preprocessing or model-selection requirement because Ergo accepts text only.
  — <https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8>
- Compare provider routes on the current pricing and routing page. Listed rates and observed service characteristics vary by provider.
  — <https://openrouter.ai/amazon/ergo-1.0>

## What practitioners say

- A practitioner reports strong perceived speed on Bedrock but weaker instruction following than a cited alternative. This is an early individual impression, not a benchmark result. (2026-12-02)
  — <https://news.ycombinator.com/item?id=50718402>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Amazon’s published benchmark claims and throughput claims were not independently reproduced.
- Hosted-provider routing, price, retention, and availability can change after this observation.
- The enforceability and practical implications of the model license for a particular deployment require legal review.

## Sources

| source | title | read |
|---|---|---|
| https://www.aboutamazon.com/amazon-ergo | Introducing Amazon Ergo | 2026-12-02 |
| https://docs.aws.amazon.com/pdfs/ai/responsible-ai/amazon-ergo/amazon-ergo.pdf#page=8 | AWS AI Service Cards: Amazon Ergo | 2026-12-02 |
| https://huggingface.co/Amazon-FMR/Ergo | Amazon-FMR/Ergo | 2026-12-02 |
| https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md | Amazon Ergo Open-Weights License | 2026-12-02 |
| https://openrouter.ai/amazon/ergo-1.0 | Amazon Ergo - API Pricing & Providers | 2026-12-02 |
| https://news.ycombinator.com/item?id=50718402 | Amazon Ergo: A fast, cost-effective open-weights model \| Hacker News | 2026-12-02 |
| https://help.apiyi.com/amazon-ergo-vs-step-5-open-weights-vs-flagship.html | Amazon Ergo 和 Step 5：开源权重和阶跃旗舰按任务分开看 | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:amazon-ergo, thread amazon-ergo-model-release, 4 dated events 2026-12-01 → 2026-12-01.
- **Practical note:** The sourced usage and practice sections above include their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
