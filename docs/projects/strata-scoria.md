---
title: "Strata (scoria fork)"
category: "projects"
date: 2026-12-07
tags: ["project", "strata-scoria", "strata-scoria-inference-fork"]
aliases: ["Strata (scoria fork)"]
---

# Strata \(scoria fork\)

Strata Scoria is a community fork of the Strata local LLM engine for running Qwen3.8-Flash-Next on Linux.

**Development line:** project:strata-scoria · thread strata-scoria-inference-fork  
**Last event:** 2026-12-07 · 2 dated since 2026-12-07 · **Researched:** 2026-12-07 · confidence: medium

## What it is

Strata Scoria is a community fork of the Strata local LLM engine. It is for people who run the 512-expert Qwen3.8-Flash-Next model from source on Linux. It adds an opt-in floating expert tier, memory controls and inference-path changes. It has been tested on one AMD desktop and one NVIDIA laptop configuration. The gains are the fork author's own measurements, not an independent benchmark.

## Development line

- **2026-12-07 — Strata Scoria fork speeds up Qwen3.8-Flash-Next inference on consumer GPUs.** Strata Scoria, a community fork of the Strata inference engine, reports large speedups over stock Strata for the full Qwen3.8-Flash-Next model. The desktop has an RX 7800 XT and 32 GB RAM. The laptop has an RTX 5060 with 8 GB. On the desktop, reported prefill rose to roughly 1,900 tokens/s and decode to about 63 tokens/s. On the laptop, prefill reached about 1,120 tokens/s and decode 60-69 tokens/s. The fork supports Linux only, built from source, and each change sits behind its own flag.
- **2026-12-07 — Strata fork speeds up local Qwen3.8-Flash-Next inference.** A fork of the Strata inference tool, published as strata-scoria, reportedly raised prefill speed about 7.6x and decode speed about 4-5.5x for the full Qwen3.8-Flash-Next model on consumer hardware. The two setups were an RX 7800 XT with 32 GB RAM, and an RTX 5060 laptop with 48 GB RAM. The fork is Linux-only, built from source, and each change sits behind its own flag.
- **2026-12-07 — Test setups behind the published measurements.**
  - The published measurements name the tested desktop as an RX 7800 XT with 16 GB VRAM, 32 GB RAM, HIP and a full UD-IQ3\_XXS model. The comparison used stock Strata v0.2.23 on the same hardware, model and roughly 90K-token prompt. The desktop result is one paired run with no interval, because stock could not complete a row. (2026-12-08) — <https://github.com/dzubakin/strata-scoria>
  - The fork documentation gives the laptop configuration as an RTX 5060 Laptop GPU with 8 GB VRAM, 48 GB RAM, CUDA 13 and a full UD-IQ2\_XS model with dense projections at Q6\_K. It reports three paired runs for that setup. It presents the fork as a non-official Strata release, with each fork change opt-in. (2026-12-08) — <https://github.com/dzubakin/strata-scoria>

## What changed

Strata Scoria adds opt-in mechanisms that keep a fixed expert base resident and rotate additional experts in from storage. The aim is to run the full 512-expert model within limited system memory. The documented scope is Linux source builds with tested HIP and CUDA configurations. Windows, Metal and SYCL remain untested.

## How to use this

1. Clone the repository and build the engine from source for the installed HIP or CUDA architecture.
  — <https://github.com/dzubakin/strata-scoria>
2. Prepare a compatible Qwen3.8-Flash-Next model with the upstream setup. Point the run configuration at the locally built executable.
  — <https://github.com/dzubakin/strata-scoria>
3. Record a routing trace for the workload you intend to run and create expert masks with the supplied tool. Start with the floating tier disabled, then size float-extras for the RAM available.
  — <https://github.com/dzubakin/strata-scoria>

## Best practices

- Leave several GiB of RAM free when choosing float-extras. The repository estimates that each added slot per layer costs about 94 MiB on UD-IQ3\_XXS.
  — <https://github.com/dzubakin/strata-scoria>
- Use the measured floating-slot path for performance decisions. Static masks and custom base sizes have replay results, not benchmark results.
  — <https://github.com/dzubakin/strata-scoria>
- Change one opt-in fork setting at a time. Compare against the same model, prompt and hardware, as the repository's benchmark rows do.
  — <https://github.com/dzubakin/strata-scoria>

## Superseded by this

- This page replaces no earlier material.

## Still unknown

- The public material gives no independent reproduction of the reported benchmark results.
- The project has not documented testing for Windows, Metal or SYCL.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/dzubakin/strata-scoria | GitHub - dzubakin/strata-scoria: Strata Scoria | 2026-12-08 |
| https://habr.com/ru/articles/1117050/ | Полная Qwen3.8-Flash-Next на 32 ГБ ОЗУ и 16 ГБ VRAM: форк Strata ускорил префилл в 7,6 раза, а декод — в 4-5,5 раза | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:strata-scoria, thread strata-scoria-inference-fork, 2 dated events 2026-12-07 → 2026-12-07.
- **Practical note:** Build from source on Linux, start with the floating tier disabled, and treat the speed figures as the fork author's own measurements.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
