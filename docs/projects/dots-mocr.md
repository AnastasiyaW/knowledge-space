---
title: dots.mocr
category: projects
date: 2026-03-22
tags: [dots-mocr, project]
aliases: ["dots.mocr"]
---

# dots.mocr

**Development line:** `project:dots-mocr` · thread `dots-mocr`  
**Last event:** 2026-03-22 · 1 dated since 2026-03-22 · **Researched:** 2026-09-05 · confidence: high

## What it is

dots.mocr is a 3B VLM for teams that need to extract from PDFs and images not only text but also layout, tables, formulas and graphics; a competitor to PaddleOCR-VL and DeepSeek-OCR. Capabilities: OCR and bbox, Markdown/HTML/LaTeX output, web/scene parsing, image-to-SVG via the separate dots.mocr-svg. Limitation: complex tables, formulas and SVG may still give unstable results. Conclusion: for self-hosted document parsing, it is sensible to start with vLLM and validate complex pages on your own data.

## Development line

- **2026-03-22 — dots.mocr project resources were linked.** On 2026-03-22, a dated message linked the dots.mocr GitHub repository, two Hugging Face resources, and a project website. This establishes a public reference point in the project's development line, including a separately linked SVG-related resource. The underlying post content and the nature of any release or update were not provided, so this record does not assert capabilities, versions, or performance.

## What changed

2026-03-22 — the main 3B dots.mocr and the separate 3B dots.mocr-svg became available; the project's primary announcement is dated 2026-03-19, not 22 March. For this step: GitHub names the main release of 2026-03-19, states the 3B-parameter model and the dots.mocr-svg variant for image-to-SVG; Hugging Face lists BF16 and 3B size for both models. New events: 2026-03-13 — the MOCR paper was first submitted to arXiv; 2026-03-19 — the paper was updated to v2, and the code and both models were published; 2026-03-20 — the repository had two subsequent commits with the messages "fix ignore" and "update".

## How to use this

As of 2026-03-22, practitioners should evaluate dots.mocr through the linked GitHub repository, project site, and the distinct Hugging Face resources—including the SVG-related resource—before choosing it for an OCR workflow; the dated links alone do not support capability or benchmark claims.

1. Deploy the main document parser via vLLM: `vllm serve rednote-hilab/dots.mocr --trust-remote-code`; for SVG, choose `rednote-hilab/dots.mocr-svg`.
  — <https://github.com/rednote-hilab/dots.mocr>
2. Pass an image or PDF to `dots_mocr/parser.py`; the result includes JSON with layout elements, Markdown, and an image with bboxes.
  — <https://github.com/rednote-hilab/dots.mocr>
3. If you need an OpenAI-compatible endpoint, serve the model via vLLM and send image-plus-text messages to `/v1/chat/completions`.
  — <https://huggingface.co/rednote-hilab/dots.mocr>

## Best practices

- For production inference, use vLLM: the authors recommend it, and Transformers is marked as the slower path.
  — <https://github.com/rednote-hilab/dots.mocr>
- Choose `dots.mocr-svg` for image-to-SVG; the main model is limited by 3B capacity and is not equally strong on all SVG tasks.
  — <https://github.com/rednote-hilab/dots.mocr>
- Do not use dots in the name of a local weights folder: the documentation gives `DotsMOCR` as a temporary workaround.
  — <https://github.com/rednote-hilab/dots.mocr>
- Check complex tables, formulas and graphics on your target set: these are the limitations the model explicitly names.
  — <https://github.com/rednote-hilab/dots.mocr>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- GitHub has no versioned releases, so the current build cannot be tied to a formal tag or release asset.
- The repository and model cards redirect from rednote-hilab to studio-dots; the sources do not explain whether this is only a rename/transfer of the organization or a change of ownership.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/rednote-hilab/dots.mocr | studio-dots-ai/dots.mocr — Multimodal OCR: Parse Anything from Documents | 2026-09-05 |
| https://huggingface.co/rednote-hilab/dots.mocr | dots-studio/dots.mocr — Hugging Face model card | 2026-09-05 |
| https://huggingface.co/rednote-hilab/dots.mocr-svg | dots-studio/dots.mocr-svg — Hugging Face model card | 2026-09-05 |
| https://arxiv.org/abs/2603.13032 | Multimodal OCR: Parse Anything from Documents | 2026-09-05 |
| https://github.com/studio-dots-ai/dots.mocr/commits/main | studio-dots-ai/dots.mocr commit history | 2026-09-05 |
| https://github.com/studio-dots-ai/dots.mocr/releases | studio-dots-ai/dots.mocr releases | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:dots-mocr`, thread `dots-mocr`, 1 dated events 2026-03-22 → 2026-03-22.
- **Practical note:** As of 2026-03-22, practitioners should evaluate dots.mocr through the linked GitHub repository, project site, and the distinct Hugging Face resources—including the SVG-related resource—before choosing it for an OCR workflow; the dated links alone do not support capability or benchmark claims.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
