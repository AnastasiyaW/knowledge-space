---
title: "Baser I: baser-i-self-improving-vlm-development — Baser I Self Improving Vlm Development"
category: "projects"
date: 2026-12-01
tags: ["baser-i", "baser-i-self-improving-vlm-development", "project"]
aliases: ["Baser I: baser-i-self-improving-vlm-development"]
---

# Baser I: baser-i-self-improving-vlm-development — Baser I Self Improving Vlm Development

BaseRSI is a research implementation for visual-language-model practitioners.

**Development line:** project:baser-i · thread baser-i-self-improving-vlm-development  
**Last event:** 2026-12-01 · 3 dated since 2026-11-18 · **Researched:** 2026-12-02 · confidence: medium

## What it is

BaseRSI evolves scoped procedures or finer image views, tests candidate gains, and writes accepted gains into model weights through ReGap and ReKey. The released checkpoint is BaseRSI-27B, an image-text-to-text model under Apache-2.0. The authors report tests on ten visual-reasoning benchmarks, but no independent reproduction was found.

## Development line

- **2026-11-18 — Baser I: baser-i-self-improving-vlm-development update.** The BaseRSI preprint was first submitted to arXiv as version 1. (found in research)
- **2026-11-30 — BaseRSI: gradient-free self-improving visual language model method released.** The BaseRSI project published a method in which a visual language model improves its own scaffolding iteratively, then transfers the gains into its weights through gradient-free, localized edits \(ReKey mechanism\). It reports gains on ten visual reasoning benchmarks, using both in-distribution and held-out data. Checkpoint and code links were shared.
  - The associated paper says that ReGap uses the activation difference between the harness-assisted teacher and the unassisted student at every transformer block. ReKey writes that difference by regression into selected key-value neurons and measures each edit’s site and strength through the model’s responses. The paper reports ten visual-reasoning benchmarks, including held-out benchmarks. (2026-11-18) — <https://arxiv.org/abs/2611.24578>
  - The public repository confirms that the released implementation includes recursive harness internalization, ReGap, and ReKey. Deployment is intended to use the edited checkpoint on the original request, without retaining the harness in the request. (2026-12-02) — <https://github.com/beita6969/BaseRSI>
- **2026-12-01 — Baser I: baser-i-self-improving-vlm-development update.** The BaseRSI arXiv record received version 2. (found in research)

## What changed

BaseRSI moves recursive improvement from an external inference-time harness into localized model-weight edits. An outer loop proposes and accepts scoped harness entries, while ReGap and ReKey internalize accepted entries. The edited model can then answer the original request without that harness.

## How to use this

1. Load the released image-text-to-text checkpoint with Transformers. Attach image and text content in a chat-style message, apply the processor template, and generate a response.
  — <https://huggingface.co/beita6969/BaseRSI-27B>
2. For a self-hosted OpenAI-compatible endpoint, serve the checkpoint with vLLM or SGLang. Send image-plus-text chat completions.
  — <https://huggingface.co/beita6969/BaseRSI-27B>
3. To reproduce the research pipeline rather than only run the checkpoint, use the public repository’s outer-loop acceptance process and its ReGap/ReKey implementation.
  — <https://github.com/beita6969/BaseRSI>

## Best practices

- Keep a candidate harness entry only when its improvement remains significant with any one benchmark left out. This is the release’s stated acceptance rule.
  — <https://beita6969.github.io/BaseRSI/>
- Use the edited checkpoint on the original request when evaluating harness internalization. Retaining the harness tests a different inference setup.
  — <https://github.com/beita6969/BaseRSI>
- Treat the reported accuracy gains as author-reported research results until they are reproduced on the target images, prompts, and task distribution.
  — <https://arxiv.org/abs/2611.24578>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public project materials do not establish performance on production workloads, non-visual tasks, or alternative model families.
- No independent reproduction, practitioner issue report, or dated community evaluation was found.
- The public dataset page reports a dataset-viewer generation error. This does not establish whether direct dataset downloads or the repository pipeline work in a local environment.

## Sources

| source | title | read |
|---|---|---|
| https://beita6969.github.io/BaseRSI/ | BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model | 2026-12-02 |
| https://arxiv.org/abs/2611.24578 | BaseRSI: Recursive Self-Improvement of a Base Vision-Language Model via Training-Free Harness Internalization | 2026-12-02 |
| https://github.com/beita6969/BaseRSI | beita6969/BaseRSI | 2026-12-02 |
| https://huggingface.co/beita6969/BaseRSI-27B | beita6969/BaseRSI-27B | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:baser-i, thread baser-i-self-improving-vlm-development, 3 dated events 2026-11-18 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
