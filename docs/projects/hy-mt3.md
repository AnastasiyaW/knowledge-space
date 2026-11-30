---
title: "HY-MT3 translation model: hy-mt-translation-models — Hy Mt Translation Models"
category: "projects"
date: 2026-11-30
tags: ["hy-mt-translation-models", "hy-mt3", "project"]
aliases: ["HY-MT3 translation model: hy-mt-translation-models"]
---

# HY-MT3 translation model: hy-mt-translation-models — Hy Mt Translation Models

HY-MT3 is a multilingual translation model family for teams that need local inference or an API migration path.

**Development line:** project:hy-mt3 · thread hy-mt-translation-models  
**Last event:** 2026-11-30 · 3 dated since 2026-11-25 · **Researched:** 2026-11-30 · confidence: high

## What it is

HY-MT3 is a multilingual translation model family for teams that need local inference or an API migration path. It comes in 1.8B, 7B and 30B-A3B mixture-of-experts variants, covers 102 languages, and supports Transformers, vLLM, SGLang and GGUF deployment paths. The documented context limit is 8,192 tokens. The published quality results come from the vendor, so they should be checked on the target language pairs and content.

## Development line

- **2026-11-25 — HY-MT3 translation model: hy-mt-translation-models update.** Tencent Cloud changed the underlying TokenHub Hy-MT2 translation-model series to Hy-MT3. Existing model parameters remain supported, and a hy-mt3 parameter is also available.
- **2026-11-30 — Tencent releases Hy-MT3 translation model family.** Tencent announced the Hy-MT3 family, covering 102 languages in 1.8B, 7B and 30B-A3B \(mixture-of-experts\) sizes under Apache 2.0, with FP8 and GGUF variants. The announcement claims 43% fewer translation errors than Hy-MT2.
- **2026-11-30 — Tencent releases Hy-MT3 translation model family.** Tencent announced Hy-MT3, a translation model family covering 102 languages in 1.8B, 7B and 30B-A3B \(mixture-of-experts\) sizes under Apache 2.0, with FP8 and GGUF variants. Tencent claims 43% fewer translation errors than Hy-MT2.
- **2026-11-30 — Hy-MT3 technical details.** The technical report identifies the models as Hy-MT3-1.8B, Hy-MT3-7B and Hy-MT3-30B-A3B. It says the 30B-A3B MoE activates 3B parameters and reports the 43% figure as a vendor evaluation on 5,000 WildMTBench-202611 samples. Mistranslation-bearing outputs fell from 56.0% to 31.8% versus Hy-MT2-30B-A3B. (2026-11-20) — <https://arxiv.org/abs/2611.27673>

## What changed

HY-MT3 replaces Hy-MT2 as the third generation of the Hy multilingual translation line. The documented language set grows from 38 to 102, while the three model-size tiers remain. The 30B-A3B variant is an MoE model with 3B activated parameters. The project also supplies FP8 and GGUF packaging alongside standard checkpoints.

## How to use this

1. Choose a checkpoint that fits the serving target: 1.8B or 7B for smaller deployments, or 30B-A3B when the MoE checkpoint fits; use the supplied FP8 or GGUF variant only with a compatible runtime.  
  — <https://github.com/Tencent-Hunyuan/Hy-MT3>
2. Write a translation-only prompt with the full source and target language names, then pass it through the tokenizer chat template. The project says there is no default system prompt.  
  — <https://github.com/Tencent-Hunyuan/Hy-MT3>
3. Run locally with Transformers, serve the 30B-A3B checkpoint through vLLM or SGLang, or load a GGUF checkpoint with llama.cpp.  
  — <https://github.com/Tencent-Hunyuan/Hy-MT3>
4. For TokenHub integrations that previously used the Hy-MT2 series, keep the existing model parameter during the documented backend migration or select the supported hy-mt3 parameter.  
  — <https://cloud.tencent.com/document/product/1823/130675>

## Best practices

- Keep translation instructions explicit. Request only the translation, name languages in full, and use the supplied terminology, style, delimiter, structured-data, or background-context templates when those constraints matter.  
  — <https://github.com/Tencent-Hunyuan/Hy-MT3>
- Respect the published 8,192-token context limit and the recommended generation settings. The settings differ between the 1.8B/7B models and 30B-A3B.  
  — <https://github.com/Tencent-Hunyuan/Hy-MT3>
- Treat the reported benchmark gains as vendor results. Evaluate the language pairs, formats and error costs of the intended deployment before replacing an existing translator.  
  — <https://arxiv.org/abs/2611.27673>

## Superseded by this

- For Tencent Cloud TokenHub translation calls, treating Hy-MT2 as the underlying model family is obsolete. The documented backend was upgraded to Hy-MT3 while preserving the existing model parameter.  
  — <https://cloud.tencent.com/document/product/1823/130675>

## Still unknown

- The two reviewed records have the same date, title, scope and source set. Public materials do not distinguish them as separate development steps.
- No independent reproduction of the reported benchmark results or qualified practitioner experience report was found in the sources used.
- The first-party repository's release changelog dates the open-source release to 2026-11-24, while the reviewed records are dated 2026-11-30.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Tencent-Hunyuan/Hy-MT3 | Tencent-Hunyuan/Hy-MT3 | 2026-12-01 |
| https://github.com/Tencent-Hunyuan/Hy-MT3/blob/main/README_CN.md | Hy-MT3 README\_CN.md | 2026-12-01 |
| https://arxiv.org/abs/2611.27673 | Hy-MT3: More Accurate, Robust and Practical Multilingual Translation Models in the Wild | 2026-12-01 |
| https://cloud.tencent.com/document/product/1823/130675 | TokenHub product updates | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:hy-mt3, thread hy-mt-translation-models, 3 dated events 2026-11-25 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
