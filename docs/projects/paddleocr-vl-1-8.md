---
title: "PaddleOCR-VL-1.8: paddleocr-vl-release-line — Paddleocr Vl Release Line"
category: "projects"
date: 2026-12-03
tags: ["paddleocr-vl-1-8", "paddleocr-vl-release-line", "project"]
aliases: ["PaddleOCR-VL-1.8: paddleocr-vl-release-line"]
---

# PaddleOCR-VL-1.8: paddleocr-vl-release-line — Paddleocr Vl Release Line

PaddleOCR-VL-1.8 is Baidu's document parser. It turns scans, photos and PDFs into Markdown or JSON for teams extracting structured text.

**Development line:** project:paddleocr-vl-1-8 · thread paddleocr-vl-release-line  
**Last event:** 2026-12-03 · 2 dated since 2026-12-02 · **Researched:** 2026-12-04 · confidence: high

## What it is

PaddleOCR-VL-1.8 is a two-stage document-parsing pipeline for teams extracting structured text from scans, photographed pages and PDFs.

It does four things:

- detects layout and reading order
- rectifies page geometry, if you turn that on
- recognizes regions with a 0.9B vision-language model
- emits Markdown or JSON

The documented local stack needs Python 3.9\+ and PaddleX 3.8.x. For production, the docs recommend a dedicated VLM inference service.

Use it for structured document extraction. Test representative difficult pages before trusting the benchmark results.

## Development line

- **2026-12-02 — PaddleOCR-VL-1.8: paddleocr-vl-release-line update.** A technical report was submitted. It describes the two-stage design, the PP-DocLayoutV4 geometry and reading-order changes, and evaluations including OmniDocBench v1.6 and the 17-language MDPBench.
- **2026-12-03 — PaddleOCR-VL-1.8 update released with new layout model.** Baidu released PaddleOCR-VL-1.8, an update to its document parser that converts scans, photos, and PDFs into Markdown. It replaces the layout model with PP-DocLayoutV4, which predicts quadrilaterals and corrects page perspective. Training data was redone for rare characters, minority scripts, tables, and formulas. Reported scores are 97.44 on OmniDocBench v1.6 and 91.02 on MDPBench across 17 languages.
  - It is the default document-parsing pipeline in PaddleOCR 3.8.0. The layout stage predicts element classes, quadrilateral boundaries, reading order, and page deformation in one forward pass. The 0.9B recognizer then produces Markdown or JSON. (2026-12-03) — <https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html>
  - The project names PP-DocLayoutV3 as the layout model it replaced. The recognition model keeps the VL-1.5 and VL-1.6 architecture with updated weights, so the architectural change is confined to the layout stage. (2026-12-03) — <https://cloud.baidu.com/support/news?action=detail&id=3293>
  - The model card reports 94.67 on Real5-OmniDocBench, 91.18 on Wild-OmniDocBench, and 4.34 pages per second on one A100 GPU. It also repeats the 97.44 OmniDocBench v1.6 and 91.02 MDPBench scores. (2026-12-03) — <https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8>

## What changed

PaddleOCR-VL-1.8 — 2026-12-03: document parsing moved to PP-DocLayoutV4, with quadrilateral regions, reading-order prediction and optional geometry rectification. Recognition weights and long-tail training data were updated. The 0.9B recognizer architecture stayed the same.

## How to use this

1. Prepare a Python 3.9\+ environment with PaddleOCR 3.8 and PaddleX 3.8.x.
  — <https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html>
2. Parse an image or PDF with the document-parser CLI. Select pipeline version v1.8 explicitly and save the generated output directory.
  — <https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html>
3. To integrate it into an application, create PaddleOCRVL with pipeline\_version set to v1.8 and call predict. Then save the JSON or Markdown results.
  — <https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8>
4. For multi-page documents, run restructure\_pages on the page results. It merges continued tables, reconnects paragraphs, and relevels headings.
  — <https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html>
5. For production throughput, connect the pipeline to a dedicated compatible VLM inference service. The quick-start path is not a production deployment.
  — <https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PaddleOCR-VL.html>

## Best practices

- Enable use\_layout\_deform for photographed or distorted pages only after checking its effect on representative data. It is off by default.
  — <https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PaddleOCR-VL.html>
- Keep charts and seals as images unless the application needs them recognized. If it does, enable the matching recognition options explicitly.
  — <https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html>
- Use restructure\_pages for documents of two or more pages when cross-page tables and heading hierarchy matter.
  — <https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html>
- With a remote inference backend, match the client pipeline version to the VLM service model version.
  — <https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PaddleOCR-VL.html>

## Superseded by this

- PaddleOCR-VL-1.6 is no longer the default document-parsing pipeline. PaddleOCR 3.8 defaults to PaddleOCR-VL-1.8 with PP-DocLayoutV4, and v1.6 stays available as an explicit compatibility choice.
  — <https://github.com/PaddlePaddle/PaddleOCR>

## Still unknown

- The search on release day found no independently dated practitioner report on PaddleOCR-VL-1.8 itself, so there are no community views yet.
- The benchmark and throughput figures are reported by the project. We have not reproduced them independently.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8 | PaddlePaddle/PaddleOCR-VL-1.8 | 2026-12-04 |
| https://github.com/PaddlePaddle/PaddleOCR | PaddleOCR | 2026-12-04 |
| https://www.paddleocr.ai/main/en/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html | PaddleOCR-VL-1.8 Introduction | 2026-12-04 |
| https://www.paddleocr.ai/main/zh-CN/version3.x/algorithm/PaddleOCR-VL/PaddleOCR-VL-1.8.html | PaddleOCR-VL-1.8简介 | 2026-12-04 |
| https://www.paddleocr.ai/main/en/version3.x/pipeline_usage/PaddleOCR-VL.html | PaddleOCR-VL Usage Tutorial | 2026-12-04 |
| https://ai.baidu.com/ai-doc/OCR/zk3h7xw5e | 文档解析（PaddleOCR-VL） | 2026-12-04 |
| https://cloud.baidu.com/support/news?action=detail&id=3293 | PaddleOCR-VL-1.8 发布：更准、更快、更懂多语言 | 2026-12-04 |
| https://arxiv.org/abs/2612.04209 | PaddleOCR-VL-1.8: Higher Accuracy, Faster Inference and Broader Language Coverage for Document Parsing | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:paddleocr-vl-1-8, thread paddleocr-vl-release-line, 2 dated events 2026-12-02 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
