---
title: Krea2 Filter Bypass
category: projects
date: 2026-07-02
tags: [krea2-filter-bypass, project]
aliases: ["Krea2 Filter Bypass"]
---

# Krea2 Filter Bypass

**Development line:** `project:krea2-filter-bypass` · thread `krea2-filter-bypass`  
**Last event:** 2026-07-02 · 1 dated since 2026-07-02 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Krea2 Filter Bypass is a LoRA `fedor_bypass.safetensors` for Krea 2: the stated change is to two components `txtfusion.projector`, with the other ten kept at zero and work together with other LoRAs; the limit is a file of 1,024 bytes, and claims about removing restrictions and absence of style drift are not confirmed by an independent reproducible test. Verdict: this is a narrow community experiment, not an official Krea mode or a replacement for checking platform rules.

## Development line

- **2026-07-02 — Krea2 Filter Bypass public model and discussion links recorded.** On 2026-07-02, the dated record linked Krea2 Filter Bypass to a Civitai model page and a Reddit discussion. Together, these public links mark a material public-facing development point for the project, although the underlying posts have not been independently researched.

## What changed

2026-07-02 — the Krea2 Filter Bypass [Fedor] was published, an FP32 file `fedor_bypass.safetensors` for Krea 2 with deltas only for columns 9 and 10.

## How to use this

From 2026-07-02, practitioners should treat Krea2 Filter Bypass as having a public model-and-discussion record, while independently verifying the linked pages before relying on any claimed behavior or compatibility.

1. Check whether using such a change is permitted in your local, licensed pipeline and under the model's rules; do not transfer it to services where it would bypass mandatory restrictions.
  — <https://civitai.red/models/2746817/krea2-filter-bypass-fedor?modelVersionId=3089754>
2. For research reproduction, record the file, hash, base model, seed, prompt and generation parameters; the source sets the target key `diffusion_model.txtfusion.projector.diff` and two deltas.
  — <https://github.com/CliffNodes/fedor_bypass/blob/main/build_fedor_bypass.py>
3. Compare the base and modified runs on the same seed and a full set of settings; do not carry quality conclusions from a single image over to a working pipeline.
  — <https://www.reddit.com/r/StableDiffusion/comments/1ukh334/i_extracted_the_values_of_krea_2_safery_filters/>

## Best practices

- Treat the claim of no style drift as a hypothesis and run an A/B check on the same seed and settings: commenters describe the variants as close but not identical.
  — <https://www.reddit.com/r/StableDiffusion/comments/1ul38ei/made_yet_another_bypass_filter_for_krea_2_this/>
- Check the contents and origin of small weight files, not just the name: the published generator creates a tensor `[1,12]` and fills only positions 9 and 10.
  — <https://github.com/CliffNodes/fedor_bypass/blob/main/build_fedor_bypass.py>
- Do not stack unknown bypass changes onto a checkpoint or LoRA in which a similar change is already built in: community analysis notes that strength and effect depend on the prompt and stack.
  — <https://www.reddit.com/r/StableDiffusion/comments/1ukh334/i_extracted_the_values_of_krea_2_safery_filters/>

## Superseded by this

- 2026-07-18 — the description of Fedor as a functionally new bypass relative to FilterBypass2 is outdated: a later description reduces the difference to the precision of values, not to a new mechanism.
- 2026-07-18 — the recommendation to treat the absence of effect on style as mathematically guaranteed must not be used as an operating rule without an independent A/B test.

## Still unknown

- There is no primary source from Krea confirming that columns 9 and 10 are indeed the safety filter mechanism, or that the change is permitted by licence and usage rules.
- There is no independent reproducible benchmark confirming the stated absence of style drift, improved prompt adherence, or superiority of the FP32 variant over FilterBypass2.
- The date 2026-07-18 is the date of the Civitai page update; a precise changelog separate from the current description is not available.
- The sources describe the same two-vector variant and neighbouring bypass files, not two different homonymous developments.

## Sources

| source | title | read |
|---|---|---|
| https://civitai.red/models/2746817/krea2-filter-bypass-fedor?modelVersionId=3089754 | Krea2 Filter Bypass [Fedor] - Krea2 Bypass [Fedor] | Krea 2 LoRA | Civitai | 2026-09-05 |
| https://www.reddit.com/r/StableDiffusion/comments/1ul38ei/made_yet_another_bypass_filter_for_krea_2_this/ | Made yet another bypass filter for Krea 2 -- this one seems to work well at just defeating the filters and preventing any type of warping | 2026-09-05 |
| https://github.com/CliffNodes/fedor_bypass | CliffNodes/fedor_bypass | 2026-09-05 |
| https://github.com/CliffNodes/fedor_bypass/blob/main/build_fedor_bypass.py | fedor_bypass/build_fedor_bypass.py at main | 2026-09-05 |
| https://www.reddit.com/r/StableDiffusion/comments/1ukh334/i_extracted_the_values_of_krea_2_safery_filters/ | I extracted the values of Krea 2 Safety Filters Bypass Files, so you don't have to | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:krea2-filter-bypass`, thread `krea2-filter-bypass`, 1 dated events 2026-07-02 → 2026-07-02.
- **Practical note:** From 2026-07-02, practitioners should treat Krea2 Filter Bypass as having a public model-and-discussion record, while independently verifying the linked pages before relying on any claimed behavior or compatibility.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
