---
title: Laminar
category: projects

tags: [laminar, laminar-development, project]
aliases: ["Laminar"]
---

# Laminar

**Development line:** `project:laminar` · thread `laminar-development`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-05 · confidence: high

## What it is

Laminar is an OpenTelemetry-native platform for agent builders, and an alternative to Langfuse or Helicone rather than an LLM gateway.

- Tracing: trace LLM and tool calls.
- Browser sessions: inspect interactive runs.
- Evaluations: run evaluation datasets.
- Signals: detect recurring failures.
- SQL: query execution data directly.
- Breakpoints: replay a failed run.

Self-hosting requires a multi-service stack. Signals requires a Google Generative AI API key.

## Development line

- We have not written up the dated timeline yet; what we know stands in the sections below.

## What changed

- 2026-03-16 — Laminar announced a $3 million seed round and positioned the product around debugging and monitoring long-running agents: trace transcript views, browser-session replay, step-level debugger, Signals, SQL analysis, and evaluation datasets.
- 2026-03-18 — The reported funding was $3 million, led by Atlantic.vc with participation from Y Combinator, AAL.vc, Ben Sigelman, and Ant Wilson; the product scope was agent observability rather than a model release.
- 2026-07-09 — Release v0.2.1 added a refreshed Clusters UI, configurable frontend base path, API-key expiration metadata, CLI connection in onboarding, and Signals alerting changes.

## How to use this

As of 2026-03-18, make no implementation or adoption change yet; first verify the linked Laminar announcement, repository state, and model reference.

1. Create a project and project API key, install the TypeScript SDK, and call Laminar.initialize at application startup before making model calls.
  — <https://github.com/lmnr-ai/lmnr>
2. Wrap agent entrypoints and meaningful application functions with observe so the trace contains the workflow rather than only a root span.
  — <https://github.com/lmnr-ai/lmnr>
3. For Python, install lmnr with only the instrumentations required by the application, initialize it once early in startup, and supply LMNR_PROJECT_API_KEY through the environment.
  — <https://github.com/lmnr-ai/lmnr-python>
4. Choose managed hosting for the shortest path, or self-host with Docker Compose; use the full Compose configuration for production workloads.
  — <https://github.com/lmnr-ai/lmnr>
5. Review traces and Signals, then use the built-in SQL editor to turn production observations into datasets and run evaluations against them.
  — <https://laminar.sh/blog/2026-03-16-laminar-launch>

## Best practices

- Initialize the SDK once early in startup, rather than repeatedly per request or tool call.
  — <https://github.com/lmnr-ai/lmnr-python>
- Preserve an existing OpenTelemetry span design and point its OTLP exporter to Laminar instead of duplicating instrumentation.
  — <https://github.com/lmnr-ai/lmnr/blob/main/frontend/assets/blog/2026-03-05-migrate-from-helicone-to-laminar.mdx>
- Use the lightweight Docker Compose stack only for quick starts or light usage; use managed hosting or docker-compose-full.yml for production.
  — <https://github.com/lmnr-ai/lmnr>
- Do not treat Laminar as a replacement for gateway functions such as provider routing, response caching, or rate limiting.
  — <https://github.com/lmnr-ai/lmnr/blob/main/frontend/assets/blog/2026-03-05-migrate-from-helicone-to-laminar.mdx>

## Superseded by this

- 2026-03-16 — The initial launch description is incomplete for deployment planning: the current project has v0.2.1 release changes, including configurable frontend base paths and API-key expiration metadata.

## Still unknown

- The supplied Hugging Face short link could not be retrieved, so we did not use it as evidence.

## Sources

| source | title | read |
|---|---|---|
| https://laminar.sh/ | Laminar — Open-source observability for AI agents | 2026-09-05 |
| https://github.com/lmnr-ai/lmnr | lmnr-ai/lmnr — Laminar open-source observability platform | 2026-09-05 |
| https://github.com/lmnr-ai/lmnr-python | lmnr-ai/lmnr-python — Laminar Python SDK | 2026-09-05 |
| https://github.com/lmnr-ai/lmnr/releases | lmnr-ai/lmnr releases | 2026-09-05 |
| https://laminar.sh/blog/2026-03-16-laminar-launch | Laminar raised $3M to build observability for long-running agents | 2026-09-05 |
| https://startuprise.co.uk/laminar-raises-3m-seed-round-led-by-atlantic-vc-to-expand-ai-agent-observability/ | Laminar Raises $3M Seed Round Led by Atlantic.vc To Expand AI Agent Observability | 2026-09-05 |
| https://github.com/lmnr-ai/lmnr/blob/main/frontend/assets/blog/2026-03-05-migrate-from-helicone-to-laminar.mdx | Migrate from Helicone to Laminar | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:laminar`, thread `laminar-development`, 0 dated events - → -.
- **Practical note:** As of 2026-03-18, make no implementation or adoption change yet; first verify the linked Laminar announcement, repository state, and model reference.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:cfed20af61389d834740eda8599946698c3cdb9c17f2e09d6f44e76529927b48 -->
## 2026-12-09 — Laminar releases code and a checkpoint for tissue embedding fields

Laminar is a research-use encoder that produces per-transcript tissue embeddings. The preprint and the public repository describe reusing them for cell-, bin- and region-level analysis. The benchmark results are author-reported in a preprint.

### Usage and practices

- Install the laminar-bio package, load the pretrained Elihei/laminar-b model, and run model.embed on a supported transcript table or the included example dataset. [Source](https://github.com/gerstung-lab/laminar)
- Query the resulting field by cell ID, bin, polygon or other region instead of rerunning the encoder. Use the CLI to write a field file and optional cell, bin or transcript-vector outputs. [Source](https://github.com/gerstung-lab/laminar)
- On a CPU-only first run, use offsets=1 before processing a full window. The project documents lower runtime for that setting and recommends it when no GPU is available. [Source](https://github.com/gerstung-lab/laminar)
- Keep Laminar in research workflows. The model weights carry a non-commercial license, and the outputs must not be used for diagnosis or treatment decisions. [Source](https://github.com/gerstung-lab/laminar)

### Additional evidence

- 2026-12-09: The first version of the preprint says Laminar was pretrained on 22.2 billion transcripts from 632 public imaging-based sections, representing 96.8 million cells. It evaluates a frozen encoder against 14 other methods across seven transfer tasks. [Source](https://arxiv.org/abs/2612.12003)
- 2026-12-09: The implementation names the distributable package laminar-bio and the pretrained checkpoint Elihei/laminar-b. The code is Apache-2.0, and the weights are CC BY-NC 4.0, for non-commercial use. [Source](https://github.com/gerstung-lab/laminar)

### Limits and open questions

- The paper is a preprint submitted on 2026-12-07. Its comparative results are author-reported, not peer-reviewed or independently replicated.
- No public practitioner discussion, issue report or independent benchmark specific to this Laminar release turned up in the results checked.
- The Hugging Face page could not be opened, so its live model card was not inspected. The repository and the paper do identify the checkpoint.


<!-- Retained base: 41a5568daedc1bacbafa6b8aa306e80d03d87622; article blob: 87df8cfb30772a3cd88dad581c5c4e9ea729e09d -->
