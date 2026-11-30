---
title: "Plato's Key: platos-key-internal-representation-transfer — Platos Key Internal Representation Transfer"
category: "projects"
date: 2026-11-28
tags: ["platos-key", "platos-key-internal-representation-transfer", "project"]
aliases: ["Plato's Key: platos-key-internal-representation-transfer"]
---

# Plato's Key: platos-key-internal-representation-transfer — Platos Key Internal Representation Transfer

Plato's Key: platos-key-internal-representation-transfer — Platos Key Internal Representation Transfer maps model states for researchers studying recall.

**Development line:** project:platos-key · thread platos-key-internal-representation-transfer  
**Last event:** 2026-11-28 · 1 dated since 2026-11-28 · **Researched:** 2026-11-30 · confidence: medium

## What it is

Plato’s Key is a research method for mapping the hidden state of one frozen base language model into another model’s representation space. It uses no text or gradient updates, and is meant for researchers studying factual recall and representation alignment. The method extracts a donor key, fits a rotation and global scale, then swaps the mapped state into a recipient. The reported evaluation covers 12 base models, not chat assistants or reasoning tasks. The evidence supports a narrow research result, not production knowledge transfer.

## Development line

- **2026-11-28 — Stanford introduces Plato's Key for transferring internal representations between language models.** Stanford researchers presented Plato's Key, a method for transferring internal states between language models without a text intermediary or additional training. They tested 12 models from eight families, from \(1.5B to 27B parameters\). Median accuracy for factual-knowledge transfer was 41%, and the method recovered 18% of knowledge that models stored but could not reproduce themselves. So far, the method has been validated only on fact reproduction.
  - The result used 20 model pairs, 8,800 facts across 16 relations, and a train/validation/test split by subject. The mapping was fit on fewer than 5,000 facts recalled by both models. Validation selected donor and recipient swap layers. Median transfer accuracy was 41% \(range 34–46%\), versus 55% for a recipient self-swap. (2026-11-25) — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>

## What changed

Plato’s Key has one documented experimental development so far. A closed-form rotation and scale made cross-model hidden-state swaps testable on factual recall. Broader uses are still proposed research directions.

## How to use this

1. Treat it as an experimental workflow on accessible frozen base models. Define a donor and recipient, then prepare factual prompts that both answer correctly.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>
2. Collect paired hidden states at the last subject token and center them. Fit an orthogonal Procrustes rotation with a global scale on the shared recalled facts.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>
3. Use held-out validation facts to select donor and recipient layers by transfer accuracy. Then rotate and inject the donor state at the chosen recipient layer.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>
4. Evaluate held-out factual-recall facts by checking whether the recipient produces the donor-associated answer after the swap.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>

## Best practices

- Select swap layers with measured transfer accuracy on validation data. In the reported experiment, geometric nearest-neighbor similarity selected much weaker layers.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>
- Preserve the recipient representation scale when fitting the mapping. The experiment found that scale handling materially affected performance.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>
- Limit conclusions to factual recall in base models until researchers test post-trained models, multi-hop reasoning, larger models, and other modalities.
  — <https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key>

## What practitioners say

- One community participant described the work as having long-term potential but expected no immediate practical consequences. (2026-11-30)
  — <https://www.reddit.com/r/accelerate/comments/1y7jyvr/this_is_a_bigger_deal_than_people_realise_if_llm/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No code repository, dataset, or peer-reviewed paper was identified in the reviewed primary material.
- The result has not established transfer for instruction-tuned or chat models, multi-hop reasoning, models outside the tested set, or production knowledge porting.
- The primary post does not list the exact 12 model variants in its text.

## Sources

| source | title | read |
|---|---|---|
| https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key | Plato’s Key | 2026-11-30 |
| https://www.reddit.com/r/accelerate/comments/1y7jyvr/this_is_a_bigger_deal_than_people_realise_if_llm/ | Discussion of Plato’s Key in r/accelerate | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:platos-key, thread platos-key-internal-representation-transfer, 1 dated events 2026-11-28 → 2026-11-28.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
