---
title: "Fast Dpdfnet"
category: "projects"
date: 2026-12-09
tags: ["fast-dpdfnet", "fast-dpdfnet-release", "project"]
aliases: ["Fast Dpdfnet"]
---

# Fast Dpdfnet

**Development line:** project:fast-dpdfnet · thread fast-dpdfnet-release  
**Last event:** 2026-12-09 · 2 dated since 2026-12-09 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Fast-DPDFNet is an ONNX optimization and streaming-inference package for developers running Ceva DPDFNet on desktop or server CPUs. It ships:

- optimized ONNX files
- a CLI for optimization, denoising and benchmarking
- a Python streaming API
- batched streams
- optional INT8 weights

The CLI takes 8 kHz or 16 kHz 16-bit PCM WAV. Streaming chunks are documented at 40-100 ms. The performance results are repository benchmarks on one CPU configuration, so reproduce them on the target hardware.

## Development line

- **2026-12-09 — Fast-DPDFNet open-source real-time speech denoiser released on GitHub.** On 2026-12-09 an open-source version of DPDFNet, named Fast-DPDFNet, went up on GitHub. It processes audio in 40–100 ms chunks and cleans several streams in one pass. The author reports a 3.1x speedup on a single stream and 6.4x with eight streams on INT8 weights.
- **2026-12-09 — Fast-DPDFNet real-time voice denoising tool released.** Fast-DPDFNet, an accelerated version of DPDFNet, was released for real-time voice noise suppression. It reportedly removes background noise such as traffic and nearby speech, with chunks of about 40–100 ms. It points to a GitHub repository.
- **2026-12-09 — other reporting on this date.**
  - The release adds a drop-in ONNX path whose tensor metadata matches upstream DPDFNet. It also adds a CLI for model optimization, WAV denoising and local benchmarking. Production inference is documented with numpy and onnxruntime; PyTorch and ONNX are optional conversion dependencies. (undated; repository page observed 2026-12-10) — <https://github.com/suyash-singh101/fast-dpdfnet>
  - The benchmark table gives its peak 6.4x result for batch-8 INT8 inference on one AMD EPYC-Rome CPU thread. It reports a 2.9 MB INT8 model against an 8.4 MB upstream baseline. These numbers are measured by the author, not by an independent benchmark. (2026-12-09) — <https://karmazinmedia.com/en/news/2026-12-09-2131-fast-dpdfnet-real-time-denoiser>

## What changed

2026-12-09 — Fast-DPDFNet was published as an Apache-2.0 package. It optimizes DPDFNet ONNX inference for local, streamed and batched CPU speech denoising.

## How to use this

1. Install with pip install ., then run fast-dpdfnet optimize --model baseline --output-dir ./models. This downloads the upstream model and builds the optimized ONNX variants.
  — <https://github.com/suyash-singh101/fast-dpdfnet>
2. Run fast-dpdfnet enhance noisy.wav clean.wav. The input must be an 8 kHz or 16 kHz 16-bit PCM WAV.
  — <https://github.com/suyash-singh101/fast-dpdfnet>
3. For a service, create one StreamState per stream and call process\_chunk or process\_batch. Run the supplied benchmark command on the deployment machine before sizing capacity.
  — <https://github.com/suyash-singh101/fast-dpdfnet>

## Best practices

- Treat the published throughput numbers as specific to their hardware. Run fast-dpdfnet benchmark on the target machine with the precision, chunk size and number of concurrent streams you plan to use.
  — <https://github.com/suyash-singh101/fast-dpdfnet>
- Use the drop-in ONNX files if you already have a sherpa-onnx DPDFNet integration. Use the streaming runtime if the goal is batching concurrent streams.
  — <https://github.com/suyash-singh101/fast-dpdfnet>

## What practitioners say

- One GitHub requester says the package would need target-speaker isolation before they would see it as a CPU alternative to tools such as Krisp or CrystalSound. No maintainer response is shown. (2026-12-07)
  — <https://github.com/suyash-singh101/fast-dpdfnet/issues/1>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The repository page shows no publication date, release object, tagged version or independent replication of the performance numbers.
- The performance table covers one AMD EPYC-Rome thread and the project's own evaluation setup. It does not establish throughput or quality on other hardware or audio workloads.
- The two 2026-12-09 entries appear to describe the same repository release, not two separate steps.
- No maintainer response, completed practitioner deployment report or independent benchmark was found in the public material reviewed.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/suyash-singh101/fast-dpdfnet | GitHub - suyash-singh101/fast-dpdfnet: Cut CPU usage by up to 82%-84% \(5.6x-6.4x faster\) and model size by 67% for Ceva-IP/DPDFNet real-time speech enhancement · GitHub | 2026-12-10 |
| https://karmazinmedia.com/en/news/2026-12-09-2131-fast-dpdfnet-real-time-denoiser | This 2.8 MB denoiser mutes the strangers talking behind you | 2026-12-10 |
| https://github.com/suyash-singh101/fast-dpdfnet/issues/1 | Voice profiles support? · Issue \#1 · suyash-singh101/fast-dpdfnet · GitHub | 2026-12-10 |
| https://hotrepo.ai/zh/suyash-singh101/fast-dpdfnet | suyash-singh101/fast-dpdfnet：DPDFNet语音降噪优化推理 | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:fast-dpdfnet, thread fast-dpdfnet-release, 2 dated events 2026-12-09 → 2026-12-09.
- **Practical note:** See the usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
