---
title: "Tufazip: tufazip-lossless-neural-compressor — Tufazip Lossless Neural Compressor"
category: "projects"
date: 2026-11-20
tags: ["project", "tufazip", "tufazip-lossless-neural-compressor"]
aliases: ["Tufazip: tufazip-lossless-neural-compressor"]
---

# Tufazip: tufazip-lossless-neural-compressor — Tufazip Lossless Neural Compressor

**Development line:** project:tufazip · thread tufazip-lossless-neural-compressor  
**Last event:** 2026-11-20 · 1 dated since 2026-11-20 · **Researched:** 2026-11-22 · confidence: medium

## What it is

TufaZip is an open-source lossless text compressor for machine learning practitioners and compression researchers. It uses neural sequence modeling alone, with no hybrid heuristic compressor like PPM.

- Prediction: a decoder-only Transformer predicts the next token online.
- Adaptation: per-token backpropagation updates the parameters deterministically.
- Coding: an arithmetic coder does the entropy compression.

It needs roughly 74 GB of memory and multiple days of compute on accelerator clusters to process benchmark corpora. It is an experimental baseline for pure neural prediction, not a general-purpose tool for low-latency archiving.

## Development line

- **2026-11-20 — Tufa Labs releases TufaZip, a single-transformer lossless text compressor.** Tufa Labs released TufaZip, a lossless text compressor in which one transformer model learns during compression. On the enwik9 benchmark (1 GB of English Wikipedia) it compressed the data to 105.4 MB, 13th on the leaderboard. Compression takes about a week and roughly 74 GB of memory.
  - Tufa Labs specified a 12-layer, 163-million-parameter decoder-only Transformer. It starts from an offline-trained 4.33 MB quantized prior model. Weights are updated deterministically on each token by online backpropagation, during both compression and decompression. With arithmetic coding the result on the 1 GB enwik9 benchmark is 105.39 MB. (2026-11-20) — <https://tufalabs.ai/research/tufazip/>

## What changed

A single transformer now keeps adapting its weights while it compresses. It does not use a frozen model or heuristic fallbacks. The result checks pure sequence prediction on a standard benchmark.

## How to use this

1. Start compression from the pre-trained compact base prior model and the token dictionary.
  — <https://tufalabs.ai/research/tufazip/>
2. Stream the input text through the 12-layer Transformer to get next-token probability distributions.
  — <https://tufalabs.ai/research/tufazip/>
3. Encode those distributions into the compressed bitstream with the arithmetic coder.
  — <https://tufalabs.ai/research/tufazip/>
4. Apply per-token deterministic backpropagation online, so the weights update in step during encoding and decoding.
  — <https://tufalabs.ai/research/tufazip/>

## Best practices

- Use high-memory hardware with at least 74 GB of available system memory, so the online model state fits during benchmark runs.
  — <https://tufalabs.ai/research/tufazip/>
- Keep floating-point operations deterministic across encoder and decoder environments, so the weights do not drift during online gradient descent.
  — <https://tufalabs.ai/research/tufazip/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Commit history and a non-redirect code repository URL could not be verified from the first public search results.
- No independent, non-redirect Chinese documentation or community post URL could be fetched to check first-hand.

## Sources

| source | title | read |
|---|---|---|
| https://tufalabs.ai/research/tufazip/ | TufaZip: Lossless Compression with Online Learning Transformers | 2026-11-22 |

## Agent brief {#agent-brief}

- **Subject:** project:tufazip, thread tufazip-lossless-neural-compressor, 1 dated events 2026-11-20 → 2026-11-20.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:ac045b51bc6527a0a26e8d9c5c54ec41fa266f7baed4b9005d3de1bddf611b50 -->
## 2026-11-30 — Tufazip reports a neural text-compression benchmark result

Tufazip uses a 12-layer Transformer, a compact prior trained offline, and online learning during decoding. Its reported archive total includes decoder files.

## 2026-11-30 — Tufazip v2 benchmark total includes decoder overhead

The Large Text Compression Benchmark lists Tufazip v2 at 105,388,353 bytes. That total combines a 100,958,324-byte enwik9 payload with a 4,430,029-byte decompressor archive.

### Usage and practices

- Use the repository as the benchmark implementation. Obtain the documented v2 decoder package and required payload, then run it in the stated Linux, Python, CUDA, and two-B200 environment. [Source](https://github.com/Tufalabs/tufazip)
- Compare the ranked total, not only the compressed payload. The benchmark adds the decompressor archive and associated files to the compressed enwik9 size. [Source](https://www.mattmahoney.net/dc/text.html)
- Track offline training separately from compression and decompression time and memory. The benchmark ranking excludes these operating costs. [Source](https://www.mattmahoney.net/dc/text.html)

### Additional evidence

- 2026-11-30: The project’s research note describes the final system as a 12-layer, 163M-parameter Transformer. It starts from a 34M-parameter offline model quantized to 4.33 MB, while the decoder repeats online learning instead of receiving the full learned model. [Source](https://tufalabs.ai/research/tufazip/)
- 2026-11-30: The benchmark records v2 as submitted on 2026-09-30. It lists a 100,958,324-byte enwik9 payload, a 4,430,029-byte decompressor archive, and a 105,388,353-byte total. It also records that offline training time is excluded from compression time. [Source](https://www.mattmahoney.net/dc/text.html)

### Subsequent developments

- 2026-09-30: Tufazip v2 was submitted to the Large Text Compression Benchmark with an offline-trained, quantized Cycle 2 Transformer prior. Its reported total was 105,388,353 bytes. [Source](https://www.mattmahoney.net/dc/text.html)

### Limits and open questions

- The public repository documents an enwik9-focused benchmark workflow. No evidence was found that it supports or validates general-purpose arbitrary-file compression.
- No qualifying public practitioner discussion or issue report was found in the completed research lanes.
- The benchmark page establishes the submission data and current listing. It does not independently reproduce the run in this research pass.

<!-- Retained base: 7dcb5129d4168bb805341f3cd0b986520ca09a1a; article blob: eb1e5a4517074d214b4715092e2a2b8355bbd1aa -->
