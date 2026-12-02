---
title: "T Decision 1: t-decision-1-open-model-release — T Decision 1 Open Model Release"
category: "projects"
date: 2026-12-02
tags: ["project", "t-decision-1", "t-decision-1-open-model-release"]
aliases: ["T Decision 1: t-decision-1-open-model-release"]
---

# T Decision 1: t-decision-1-open-model-release — T Decision 1 Open Model Release

**Development line:** project:t-decision-1 · thread t-decision-1-open-model-release  
**Last event:** 2026-12-02 · 8 dated since 2026-12-01 · **Researched:** 2026-12-02 · confidence: medium

## What it is

T-Decision-1 is a five-checkpoint decision-model family for teams building classification, routing, policy checks, and evidence scoring.

It receives context, a question, and permitted answers. It returns a selected key and probabilities for the choices. The released sizes are 0.8B, 2B, 4B, 9B, and 27B, with published support for 2 to 256 options. Use it where the decision space is explicit, not as a replacement for open-ended text generation.

## Development line

- **2026-12-01 — T Decision 1: t-decision-1-open-model-release update.** T-Tech published the primary release article and made the five-model family available under Apache 2.0. It identifies 0.8B, 2B, 4B, and 9B as Qwen3.5-based and 27B as Qwen3.8-based. (found in research)
- **2026-12-02 — T-Decision-1 open decision models released.** T-Bank's team announced T-Decision-1, five open decision models from 0.8B to 27B parameters. They score candidate answers in one pass for routing, rule checks, and scoring. The models are on Hugging Face under Apache 2.0. The 27B is based on Qwen3.8, and the smaller four on Qwen3.5. The company reports T Decision Index results and throughput of 5.94 to 112.38 queries per second on one H100 in BF16.
- **2026-12-02 — T-Bank releases T-Decision-1 open decision model family.** T-Bank announced T-Decision-1, five open-weight decision models from 0.8B to 27B parameters. They score candidate answers for routing, rule checking, and scoring tasks in Russian and English. The models are available on Hugging Face under Apache 2.0. The 27B model is reported as top on the Russian part of the T Decision Index benchmark.
- **2026-12-02 — T-Decision-1 open models published.** On 2026-12-02, the T-Decision-1 project published five open models ranging from 0.8B to 27B parameters. Given context, a question in Russian or English, and permitted answers, the models return the selected option's key and its probabilities. The post states that the 27B and 9B models ranked first and second on the Russian-language T Decision Index, ahead of the open alternatives the team tested.
- **2026-12-02 — Open decision-making model family T-Decision-1 released.** An open-weight family of five multimodal decision-making models \(0.8B to 27B\), built on Qwen3.5 and Qwen3.8, was released under Apache 2.0 with weights on Hugging Face. The authors say it was trained on more than 10 million decision-task examples, targets Russian-language performance, and reports 71.6 on the T Decision Index for the 9B model on its own benchmark. The authors claim 2-5x cheaper inference at comparable quality.
- **2026-12-02 — T-Decision-1 open decision-model family released.** On 2026-12-02, the recorded link announced the open T-Decision-1 family of decision-making models: five multimodal models from 0.8B to 27B built on Qwen3.5 and Qwen3.8, trained on more than 10 million decision-task examples, and released under Apache 2.0 with weights on Hugging Face. The post reports the authors' claims of 2-5x cheaper inference, 6-112 requests/s on one H100, and a 9B model scoring 71.6 on the authors' own T Decision Index for Russian. These benchmark results are self-reported.
- **2026-12-02 — T-Decision-1 family of five decision models released under Apache 2.0.** On 2026-12-02, T-Tech released T-Decision-1 on Hugging Face, a family of five specialized decision models \(0.8B, 2B, 4B, 9B, 27B\) under Apache 2.0 for Russian and English classification, scoring, and routing. The models output calibrated probabilities over 2 to 256 labels in a single token. They are available in BF16 and GGUF quantizations with SGLang, vLLM, and llama.cpp support. The post reports benchmark results on the T Decision Index and throughput figures on an H100.
- **2026-12-02 — T-Bank releases T-Decision-1 decision model family.** T-Bank \(T-Tech\) released T-Decision-1, five decision models from 0.8B to 27B parameters built on Qwen3.5 and Qwen3.8 under Apache 2.0. The models return a probability distribution over given answer options in one forward pass. The author reports 10.24M training examples over 4.16B tokens, bidirectional attention in full-attention layers \(\+2.6 pp accuracy\), Brier loss added to cross-entropy, and plain SFT outperforming GRPO with reasoning at about one-sixth the cost. Reported results include a 27B lead of 4.3 points over Perplexity Decider v1.3 on Russian in an internal 106-dataset benchmark. Inference on a single H100 in BF16 ranges from 6 RPS \(27B\) to 112 RPS \(0.8B\). FP8 and GGUF variants were also released.
- **2026-12-02 — other reporting on this date.**
  - The published throughput figures were measured with 10,000 Russian and English requests of up to 16,384 tokens on one H100 in BF16 with SGLang. They are not a hardware-independent performance guarantee. (2026-12-01) — <https://huggingface.co/blog/t-tech/t-decision-1>
  - The vendor describes its T Decision Index as 52 Russian and 54 English datasets across eight task groups, rather than a single Russian-only score. (2026-12-01) — <https://huggingface.co/blog/t-tech/t-decision-1>
  - The release also reports visual decision results: 27B scored 74.48 across 11 Jev Visual Decision Index datasets. The models were fine-tuned on text and retained Qwen's visual encoder. (2026-12-01) — <https://huggingface.co/blog/t-tech/t-decision-1>
  - The final public training mixture is specified as 10.24 million decisions and 4.16 billion input tokens: about 58% Choice, 36% Noul, and 6% Score. (2026-12-01) — <https://huggingface.co/blog/t-tech/t-decision-1>
  - The accompanying Chinese independent summary reports that the published 4B checkpoint reached 31.10 valid requests per second in the vendor's one-H100 BF16 SGLang test. It notes that actual speed depends on request length and serving configuration. (2026-12-02) — <https://appliedmodels.cn/days/2026-12-02/?tab=evaluation>
  - For GGUF deployment, the published llama.cpp recipe requires disabling prompt reuse and context shift because each question needs bidirectional full attention. The 27B Q5\_K\_M result changed the vendor's Russian and English index scores by -0.019 and \+0.208 points respectively versus BF16. (2026-12-01) — <https://huggingface.co/blog/t-tech/t-decision-1>
  - The Python client and HTTP service implement the Jev interface. An existing Jev application can therefore retain its request format while the adapter obtains label scores from SGLang, vLLM, or llama.cpp. (2026-12-01) — <https://huggingface.co/blog/t-tech/t-decision-1>

## What changed

T-Decision-1 introduced a public open-weight decision-model line with five sizes and Apache 2.0 licensing. It includes an adapter compatible with SGLang, vLLM, and llama.cpp, plus a published Russian-and-English evaluation methodology. The release also made quantized GGUF checkpoints available for local serving. Probability calibration and workload-specific thresholds remain the deployer's responsibility.

## How to use this

1. Choose a checkpoint for the workload. The release positions 0.8B and 2B for high volume, 4B and 9B as general starting points, and 27B where a wrong decision is more costly.
  — <https://huggingface.co/blog/t-tech/t-decision-1>
2. Serve BF16 weights with the documented SGLang setup, or use a supported vLLM or llama.cpp backend through the adapter.
  — <https://huggingface.co/blog/t-tech/t-decision-1>
3. Send context in state plus one or more Choice, Noul, or Score questions with application-owned criteria. Read the selected key and full probability distribution from the response.
  — <https://huggingface.co/blog/t-tech/t-decision-1>
4. For local quantized deployment, use the matching GGUF weights, projector, and tokenizer. Run one server at a time because the documented SGLang and llama.cpp examples use the same port.
  — <https://huggingface.co/blog/t-tech/t-decision-1>

## Best practices

- Treat labels, criteria, and prompt schemas as versioned application logic. Ambiguous criteria and missing context can still create confident errors.
  — <https://huggingface.blog/blog/t-tech-t-decision-1/>
- Set auto-routing thresholds using representative labeled service data. Measure automated coverage and error rate at each cutoff, then validate the selected cutoff on fresh cases.
  — <https://huggingface.co/blog/t-tech/t-decision-1>
- Route low-confidence cases to human review. Revalidate thresholds after changing the checkpoint, quantization, prompt schema, backend, or traffic mix.
  — <https://huggingface.blog/blog/t-tech-t-decision-1/>
- Evaluate quantized checkpoints separately. Headline accuracy can hide changes in probability calibration or per-label behavior.
  — <https://huggingface.blog/blog/t-tech-t-decision-1/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The primary publication is dated 2026-12-01, while the reviewed intake records are dated 2026-12-02. The available public material does not establish whether this reflects time-zone or distribution timing.
- Performance and benchmark values are vendor-reported, including the vendor-built T Decision Index. No independent reproduction was found in the reviewed results.
- No public practitioner report of hands-on deployment was found that could be verified as a community view.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/blog/t-tech/t-decision-1 | T-Decision-1: Open models for decisions in Russian and English | 2026-12-03 |
| https://huggingface.blog/blog/t-tech-t-decision-1/ | T-Decision-1 Turns Open Language Models Into Constrained Decision Engines | 2026-12-03 |
| https://appliedmodels.cn/days/2026-12-02/?tab=evaluation | AppliedModels Tech Daily 2026-12-02 | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:t-decision-1, thread t-decision-1-open-model-release, 8 dated events 2026-12-01 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
