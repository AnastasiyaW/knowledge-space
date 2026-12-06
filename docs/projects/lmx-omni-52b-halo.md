---
title: LMX-Omni-52B-Halo
category: projects
date: 2026-06-12
tags: [lmx-omni-52b-halo, project]
aliases: ["LMX-Omni-52B-Halo"]
---

# LMX-Omni-52B-Halo

**Development line:** `project:lmx-omni-52b-halo` · thread `lmx-omni-52b-halo`  
**Last event:** 2026-06-12 · 1 dated since 2026-06-12 · **Researched:** 2026-09-05 · confidence: high

## What it is

LMX-Omni-52B-Halo is a set of Qwen3.6-35B-A3B-MTP, Flux-2-Klein-9B, Whisper-Large-v3-Turbo and kokoro-v1 for local multimodal applications. Capabilities: chat and image analysis; image generation and editing; transcription; speech synthesis. Limitation: the components take about 44.8 GB to download, and the Halo class is aimed at Strix Halo-class devices. Verdict: choose it for a local any-to-any prototype or application if the download size and the latency of the internal tool-calling loop are justified.

## Development line

- **2026-06-12 — LMX-Omni-52B-Halo was linked to its Hugging Face model repository.** On 2026-06-12, the record recorded a link to the Hugging Face repository for LMX-Omni-52B-Halo. This establishes the repository as a project artifact by that date, but does not establish its release status, capabilities, licensing, or intended use.

## What changed

2026-06-12 — the model card described LMX-Omni-52B-Halo as a single OpenAI-compatible omni set; the primary repository was created on 2026-06-03, and on 2026-06-04 its manifest was moved to the unified format and the old collection.json was removed. 2026-06-23 — a collection-configurable system prompt was added to the published manifest. 2026-08-08 — an open issue was reported: the collection does not pass the planner's reasoning_content into the Open WebUI stream; for an interface that needs visible reasoning, this remains a limitation.

## How to use this

As of 2026-06-12, practitioners should use the linked Hugging Face repository as the starting point for verifying LMX-Omni-52B-Halo artifacts and documentation before relying on the project.

1. Install Lemonade, then download all components with `lemonade pull LMX-Omni-52B-Halo` and run the model with `lemonade run LMX-Omni-52B-Halo`.
  — <https://huggingface.co/lemonade-sdk/LMX-Omni-52B-Halo>
2. In an OpenAI-compatible client, select the model name for requests to `/chat/completions`; the server calls the components itself and returns images and audio in the response message.
  — <https://huggingface.co/lemonade-sdk/LMX-Omni-52B-Halo>
3. In an MCP client, pass `model: "LMX-Omni-52B-Halo"` to `lemonade_omni` if you want one multimodal turn with images and audio.
  — <https://github.com/lemonade-sdk/lemonade/blob/main/docs/api/mcp.md>

## Best practices

- Specify Halo explicitly only on suitable hardware; MCP uses the smaller and faster LMX-Omni-5.5B-Lite by default.
  — <https://github.com/lemonade-sdk/lemonade/blob/main/docs/api/mcp.md>
- For MCP artifacts, set `output_dir`: it gives unique file names and suits clients that do not display audio content blocks.
  — <https://github.com/lemonade-sdk/lemonade/blob/main/docs/api/mcp.md>
- Do not count on streaming display of reasoning in Open WebUI: the registered issue for Omni collections remains open.
  — <https://github.com/lemonade-sdk/lemonade/issues/2990>

## Superseded by this

- 2026-05-21 — the earlier guidance on the old "collections" is obsolete: Lemonade release v10.6.0 replaced them with the LMX-Omni-52B-Halo and LMX-Omni-5.5B-Lite models.
- 2026-06-04 — the old `collection.json` manifest format for this model was replaced by the unified `LMX-Omni-52B-Halo.json` file.

## Still unknown

- The primary source does not date 2026-06-12 as a release or change; it confirms the state of the page but gives no separate record of an event on that day.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/lemonade-sdk/LMX-Omni-52B-Halo | LMX-Omni-52B-Halo model card | 2026-09-05 |
| https://huggingface.co/lemonade-sdk/LMX-Omni-52B-Halo/commits/main | LMX-Omni-52B-Halo commit history | 2026-09-05 |
| https://github.com/lemonade-sdk/lemonade/blob/main/docs/dev/lemonade-omni.md | Lemonade Omni Models documentation | 2026-09-05 |
| https://github.com/lemonade-sdk/lemonade/blob/main/docs/api/mcp.md | Lemonade MCP API documentation | 2026-09-05 |
| https://github.com/lemonade-sdk/lemonade/releases/tag/v10.6.0 | Lemonade v10.6.0 release | 2026-09-05 |
| https://github.com/lemonade-sdk/lemonade/issues/2990 | Omni collections do not stream planner reasoning_content | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:lmx-omni-52b-halo`, thread `lmx-omni-52b-halo`, 1 dated events 2026-06-12 → 2026-06-12.
- **Practical note:** As of 2026-06-12, practitioners should use the linked Hugging Face repository as the starting point for verifying LMX-Omni-52B-Halo artifacts and documentation before relying on the project.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
