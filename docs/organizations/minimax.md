---
title: MiniMax
category: organizations
date: 2025-12-27
tags: [minimax, minimax-models-and-products, minimax_models, organization]
aliases: ["MiniMax"]
---

# MiniMax

**Development line:** `organization:minimax` · thread `minimax-models-and-products`  
**Last event:** 2025-12-27 · 3 dated since 2025-06-18 · **Researched:** 2026-09-05 · confidence: medium

## What it is

MiniMax provides AI models and services. Developers get an Anthropic-SDK-compatible API alongside video and speech services; creators get separate Hailuo and Audio products.

- M3: language, tool use, image/video input, and a 1M-token context window.
- H3: text, image, first/last-frame, and multimodal-reference video generation.
- Speech 2.8: synthesis, cloning, and voice design.

## Development line

- **2025-06-18 — MiniMax surfaced MiniMax-M1 model resources.** On 2025-06-18, MiniMax linked a Hugging Face collection for MiniMax-M1 and a GitHub repository for the model. The same dated link set pointed to Hailuo Create and MiniMax Agent, placing the model alongside video and agent surfaces.
- **2025-06-22 — MiniMax publicly surfaced its Audio product.** Speech remains a distinct API line with synthesis, cloning, and voice design; music access has changed materially.
- **2025-12-27 — MiniMax surfaced M2.1 through hosted and local access routes.** On 2025-12-27, MiniMax linked its MiniMax-M2.1 news page and Hugging Face model repository. The dated resource set also pointed to MiniMax Agent, an Anthropic-compatible text API reference, OpenRouter, and Ollama, listing multiple access routes for M2.1.

## What changed

2024-10-10 — A MiniMax event has no retained text or URL, so it makes no source-backed historical claim. MiniMax's closest primary baseline is Video-01, released 2024-08-31 with text-to-video and image-to-video at 720p/25 fps for up to six seconds. This is context, not confirmation of the 10 October change.

2025-06-18 — MiniMax M1 and Hailuo 02 entered the record. M1 was an open-weight hybrid-attention reasoning model with 456B total parameters, 45.9B active parameters, and 1M context. Hailuo 02 added native 1080p video options.

2025-06-20 — Hailuo Video Agent entered beta with prebuilt video templates as Stage One. Later autonomous stages were a roadmap, not verified capabilities.

2025-06-22 — A MiniMax Audio endpoint appeared, but the page lists no dated release details. Speech remains a separate API line with synthesis, cloning, and voice design; music access has changed materially.

2025-12-27 — M2.1 entered the record as an open-weight, agent-oriented M2 model for multilingual coding, tool use, instruction following, and long-horizon tasks. MiniMax's release note is dated 2025-12-23, while its model release notes state 2025-12-22.

Found today — M3 released on 2026-06-01 as the current 1M-context language model. H3 open-sourced on 2026-08-03 as the multimodal video line. Music API access changed on 2026-08-20 for new users.

## How to use this

As of 2025-12-27, evaluate MiniMax models by each listed route—MiniMax Agent, the text API, OpenRouter, or Ollama—rather than assuming one interface covers every product.

1. Choose the current surface first: M3 for language, coding, tool use, or multimodal API work; H3 for video; Speech 2.8 for voice. Do not start from historical M2.1 or Hailuo names.
  — <https://platform.minimax.io/docs/guides/models-intro>
2. Create a pay-as-you-go API key on the MiniMax Platform to access language, video, speech, and image models.
  — <https://platform.minimax.io/docs/api-reference/api-overview>
3. For language integrations, set `ANTHROPIC_BASE_URL=https://api.minimax.io/anthropic` in the Anthropic SDK, use the MiniMax API key, and call `MiniMax-M3`.
  — <https://platform.minimax.io/docs/api-reference/text-anthropic-api>
4. For tool calling, append the full assistant response—thinking, text, and tool-use blocks—to history before sending tool results and the next turn.
  — <https://platform.minimax.io/docs/api-reference/text-anthropic-api>
5. For H3 video, create an asynchronous task, save the `task_id`, query status, and fetch the output URL after success. Pick inputs and duration within the 4–15-second range.
  — <https://platform.minimax.io/docs/api-reference/api-overview>
6. For speech, use synchronous T2A for short interactive audio and asynchronous synthesis for long text. Do not start a new Music API integration; use MiniMax Audio or the open Music 3 model instead.
  — <https://platform.minimax.io/docs/api-reference/api-overview>

## Best practices

- Treat Anthropic compatibility as a documented subset: the API ignores `top_k`, stop sequences, MCP servers, context management, and containers rather than emulating them.
  — <https://platform.minimax.io/docs/api-reference/text-anthropic-api>
- Use M3's adaptive thinking for complex reasoning and disable it for low latency; keep thinking blocks unchanged across tool-use turns.
  — <https://platform.minimax.io/docs/api-reference/text-anthropic-api>
- Use M3—not M2.x—for image or video input, and estimate tokens before sending large multimodal requests.
  — <https://platform.minimax.io/docs/api-reference/text-anthropic-api>
- Treat M2.1, Hailuo 02/2.3, and older Speech models as legacy, requiring an explicit compatibility or migration decision.
  — <https://platform.minimax.io/docs/guides/models-intro>
- Treat video generation as a job workflow instead of a synchronous call: keep task IDs, poll status, and handle cancellation or deletion cleanly.
  — <https://platform.minimax.io/docs/api-reference/api-overview>
- If a deployment requires local M2.1 weights, serve via SGLang or vLLM and review the Modified MIT license before shipping.
  — <https://huggingface.co/MiniMaxAI/MiniMax-M2.1>
- Check account eligibility before building music workflows: new users cannot access paid Music APIs, and free endpoints are discontinued.
  — <https://platform.minimax.io/docs/api-reference/api-overview>

## Superseded by this

- 2024-08-31 / 2024-10-10 — Video-01 limits (720p, 25 fps, up to six seconds) are legacy. H3 covers multimodal inputs, 4–15-second outputs, 24 fps, and up to 2K.
- 2025-06-18 — M1 as default hosted 1M-context model is historical. MiniMax documents M3 as the current 1M-context language model; M1 is archival or self-hosted open weights.
- 2025-06-20 — Hailuo Video Agent Stage One beta and the Stage Two/Three roadmap are historical. Check current features against H3 and API docs rather than assuming the roadmap shipped.
- 2025-12-27 — Choosing M2.1 as a flagship model is obsolete. It remains API-compatible and downloadable, but MiniMax classifies it under Legacy Models.
- 2025-06-22 — Starting a Music API workflow from older MiniMax Audio guidance is obsolete: from 2026-08-20, paid Music APIs are closed to new users and free endpoints are discontinued.

## Still unknown

- The 2024-10-10 event has no retained link or text. The 2024-08-31 Video-01 page is context, not proof of the October change.
- The links `https://hailuoai.video/create`, `https://agent.minimax.io/`, and `https://www.minimax.io/audio` returned JavaScript shells during retrieval, leaving current consumer UX and availability unverified.
- The 2025-06-20 X post was not readable. A same-day first-party Hailuo Video Agent announcement exists, but exact correspondence is unverified.
- The M2.1 release date varies in records: 2025-12-27 in the dated event, 2025-12-23 in the release article, and 2025-12-22 in API release notes.
- `minimax` and `minimax_models` mix corporate history with model lineages. They connect, but they do not form a single-product lifecycle.

## Sources

| source | title | read |
|---|---|---|
| https://www.minimax.io/news/video-01 | MiniMax officially releases the Video-01 video generation model | 2026-09-04 |
| https://huggingface.co/collections/MiniMaxAI/minimax-m1-68502ad9634ec0eeac8cf094 | MiniMax-M1 - a MiniMaxAI Collection | 2026-09-04 |
| https://github.com/MiniMax-AI/MiniMax-M1 | MiniMax-AI/MiniMax-M1 | 2026-09-04 |
| https://www.minimax.io/news/minimax-hailuo-02 | MiniMax Hailuo 02, World-Class Quality, Record-Breaking Cost Efficiency | 2026-09-04 |
| https://www.minimax.io/news/video-agent | Introducing Hailuo Video Agent in Beta, Vibe Videoing with Zero-touch | 2026-09-04 |
| https://www.minimax.io/news/minimax-m21 | MiniMax M2.1: Significantly Enhanced Multi-Language Programming, Built for Real-World Complex Tasks | 2026-09-04 |
| https://platform.minimax.io/docs/release-notes/models | Models - MiniMax API Docs release notes | 2026-09-04 |
| https://huggingface.co/MiniMaxAI/MiniMax-M2.1 | MiniMaxAI/MiniMax-M2.1 | 2026-09-04 |
| https://platform.minimax.io/docs/guides/models-intro | Models - MiniMax API Docs | 2026-09-04 |
| https://platform.minimax.io/docs/api-reference/api-overview | API Overview - MiniMax API Docs | 2026-09-04 |
| https://platform.minimax.io/docs/api-reference/text-anthropic-api | Anthropic SDK - MiniMax API Docs | 2026-09-04 |
| https://www.minimax.io/models/text/m3 | MiniMax M3 - Coding & Agentic Frontier, 1M Context, Multimodal | 2026-09-04 |
| https://www.minimax.io/news/minimax-h3-open-source | Open General Intelligence: MiniMax H3 Is Now Open Source | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `organization:minimax`, thread `minimax-models-and-products`, 3 dated events 2025-06-18 → 2025-12-27.
- **Practical note:** As of 2025-12-27, practitioners should evaluate MiniMax model use by the explicitly listed route—MiniMax Agent, the text API, OpenRouter, or Ollama—rather than assuming one interface covers all MiniMax products.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:7dd4b2c5c26e3cbdc68230f95d610ab271173458892743946ad8afda0681486f -->
## 2026-12-04 — MiniMax details M4 support for Ascend and Zhenwu hardware

MiniMax says M4 runs on Huawei Ascend 950DT and T-Head Zhenwu M890 systems. It credits sparse attention and SSD-backed KV-cache handling. The efficiency claims are the vendor's own.

## 2026-12-04 — MiniMax lists M4 specifications and hosted-service pricing

MiniMax lists M4 as a natively multimodal model with 2.74 trillion total parameters, 66 billion active parameters per token, and one million tokens of context. It is available through MiniMax's hosted services.

## 2026-12-04 — MiniMax research materials report reduced-round ARADI attacks

MiniMax's public research repository reports practical key recovery through eight ARADI rounds. It reports theoretical results for nine through twelve rounds. It does not claim a break of full-round ARADI.

### Usage and practices

- Pick the access route by task: API for integration, M Plan for subscription access, MiniMax Code for coding workflows. [Source](https://www.minimax.io/blog/m4)
- Estimate token spend before production use. The pricing page lists separate input, output and cached-input rates for MiniMax-M4. [Source](https://platform.minimax.io/docs/pricing/overview)
- Use the hosted M4 service. Do not plan a local deployment until the weights are published, since the official repository says they come later. [Source](https://github.com/MiniMax-AI/MiniMax-M4)
- Budget long-context and agent workloads with the documented input, output and cache-read prices, not one blended token rate. [Source](https://platform.minimax.io/docs/pricing/overview)
- Do not carry reduced-round cryptanalysis results over to deployed encryption standards. MiniMax says its MIM research concerns academic designs, past competition candidates and public challenge parameters. [Source](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model)
- Treat M4 throughput and benchmark comparisons as vendor claims until someone reproduces them on comparable hardware and serving conditions. [Source](https://www.minimax.io/blog/m4)

### What practitioners say

- Practitioner commenters noted that the ARADI result concerns a narrow-use cipher and that the full 16-round construction remains unbroken. They cautioned against calling it a general encryption break. (2026-12-04) [Source](https://www.xitter.cf/superalesha/status/2128587653893300526)

### Additional evidence

- 2026-12-04: MiniMax calls M4 natively multimodal. It says its hardware work covers both Huawei Ascend 950DT and T-Head Zhenwu M890 SuperNode systems. It attributes the lower HBM demand to MSA2 sparse attention and MFlashKV SSD cache offload. These are vendor technical claims. [Source](https://www.minimax.io/blog/m4)
- 2026-12-04: MiniMax lists M4 at 2.74 trillion total parameters, 66 billion active parameters per token and a one-million-token context window. Its official pricing page lists $0.80 per million input tokens, $3.10 per million output tokens and $0.05 per million cached-input tokens. [Source](https://platform.minimax.io/docs/pricing/overview)
- 2026-12-04: MiniMax's public research repository describes ARADI results as practical key recovery through eight rounds in at most 16 seconds. It characterizes attacks on nine through twelve rounds as theoretical. It does not claim a break of full-round ARADI. [Source](https://github.com/MiniMax-AI/Research)

### Subsequent developments

- 2026-11-20: MiniMax released its cryptanalysis research materials. The company says its internal-only MIM model produced practical key recovery through eight rounds of ARADI and theoretical results for nine through twelve rounds. It states that the work does not affect deployed cryptographic standards. [Source](https://www.minimax.io/blog/practical-cryptanalysis-with-minimaxs-latest-internal-model)

### Superseded guidance (retained for history)

- 2026-12-04: Any guidance that says M4 weights are already available for local deployment is obsolete. The official repository says the weights are still to be released. [Source](https://github.com/MiniMax-AI/MiniMax-M4)

### Limits and open questions

- M4's published benchmark, throughput and hardware-efficiency results are mostly vendor claims. No independent reproduction has been verified.
- M4 is described as open-weight, but the official repository says weights will be released later. It gives no release date or license in the material reviewed.
- The M4 release and the internal MIM cryptanalysis project are separate MiniMax development tracks. Public evidence does not show that M4 and MIM share the same capabilities or access conditions.


<!-- Retained base: 581dc8d02c6de142142dbd9bb5f7eac8c008e5db; article blob: ad093823e2d43f0b92fb803f0541c4c4bd752074 -->

<!-- live-update:841d8e59a70d29c2ba177a118f3cacb2c546b0e8494745516fac013b95bd440a -->
## 2026-12-10 — MiniMax open-sources MFlashKV for accelerator-driven KV cache I/O

MFlashKV is an MIT-licensed library that lets CUDA and Ascend accelerators read and write 4 KiB NVMe blocks for language-model KV-cache workloads. It is a low-level serving component, not a complete model runtime.

### Usage and practices

- Pick a supported path first. CUDA needs Linux x86-64, a Hopper-or-newer GPU and the documented CUDA and RDMA dependencies. Ascend needs the documented 950 AIV stack. [Source](https://github.com/MiniMax-AI/MFlashKV)
- Build the matching initiator and SSD target with the repository Makefile. Then configure the target controller and endpoint files. [Source](https://github.com/MiniMax-AI/MFlashKV)
- Integrate the shared descriptor API and the CUDA or Ascend API into an application. The application owns payload memory and submits batched reads or writes on native streams. [Source](https://github.com/MiniMax-AI/MFlashKV)
- Use a dedicated offline SSD for write tests, because the target module takes exclusive control of the NVMe controller and raw-block writes can damage filesystem metadata. [Source](https://github.com/MiniMax-AI/MFlashKV)
- Before takeover, unmount filesystems, disable swap and stop I/O for every namespace on the selected controller. After a read-only run, stop the target, unload the module and rebind the native NVMe driver. [Source](https://github.com/MiniMax-AI/MFlashKV)
- Keep endpoint files in a fresh private directory, because they contain access keys. Verify the controller identity and the 4 KiB page size before loading the target. [Source](https://github.com/MiniMax-AI/MFlashKV)

### What practitioners say

- One local-LLM practitioner reports that the published CUDA path does not suit a Windows laptop. They treat the release mainly as a design reference for early selective cache fetching. (2026-12-11) [Source](https://www.reddit.com/r/LLMLocal/comments/1yhib7d/minimax_opensourced_the_ssd_cache_engine_behind_m4/)

### Additional evidence

- 2026-12-10: MiniMax names MFlashKV as an M4 infrastructure component. It says the open implementation supports Ascend 950 AIV local-NVMe transfers through UDMA, as well as the NVIDIA path. [Source](https://www.minimax.cn/blog/mflashkv-open)
- 2026-12-10: The accompanying paper describes MFlashKV as a model-storage co-design for the 3T-parameter-class MiniMax-M4. A trained two-layer lookahead selects KV blocks, and each miss maps to one 4 KiB SSD read. [Source](https://arxiv.org/abs/2612.09588)
- 2026-12-10: The MiniMax-AI repository lists an MIT license. It documents accelerator-kernel reads and writes of 4 KiB NVMe blocks through NVIDIA CUDA and Ascend 950 AIV paths. [Source](https://github.com/MiniMax-AI/MFlashKV)

### Limits and open questions

- The public repository documents a transport library and examples. It does not establish a complete third-party serving integration.
- The published performance results come from MiniMax's M4 evaluation. We found no independent reproduction, so they should not be read as a general deployment result.


<!-- Retained base: 5e2dddb08627e0ececbdd351de9403a02657f385; article blob: a0f868131ceb09d9296ca09f50a9684202afc16b -->
