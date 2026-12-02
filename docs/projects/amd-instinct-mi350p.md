---
title: "AMD Instinct MI350P: amd-instinct-mi350p-launch — Amd Instinct Mi350P Launch"
category: "projects"
date: 2026-12-01
tags: ["amd-instinct-mi350p", "amd-instinct-mi350p-launch", "project"]
aliases: ["AMD Instinct MI350P: amd-instinct-mi350p-launch"]
---

# AMD Instinct MI350P: amd-instinct-mi350p-launch — Amd Instinct Mi350P Launch

AMD Instinct MI350P is a CDNA 4 PCIe data-center accelerator for organizations running generative-AI workloads in existing servers.

## What it is

AMD Instinct MI350P provides:

- 144 GB HBM3E memory.
- 128 compute units.
- PCIe 5.0 x16.
- MXFP4 and MXFP6 support.
- ROCm compatibility.

One card has 4 TB/s peak theoretical memory bandwidth and a 600 W maximum board-power setting, configurable to 450 W. It is a PCIe option for inference deployments that do not require an eight-GPU OAM platform.

## Development line

- **2026-05-07 — AMD Instinct MI350P: amd-instinct-mi350p-launch update.** AMD announced the MI350P PCIe card for enterprise AI in existing data-center infrastructure.
- **2026-10-08 — AMD Instinct MI350P: amd-instinct-mi350p-launch update.** A vLLM issue reported separate MXFP4 activation-quantization launches and a slow INT4 W4A16 Triton path on a single MI350P. The issue was marked in progress.
- **2026-12-01 — AMD releases Instinct MI350P PCIe accelerator.** AMD released the Instinct MI350P, its first PCIe-attached server accelerator in four years, with 144 GB HBM3E memory and no need for an eight-GPU platform. vLLM LLM inference tests compared it with NVIDIA H200 NVL and RTX PRO 6000 Blackwell.
- **2026-12-01 — AMD releases Instinct MI350P PCIe accelerator.** AMD released the Instinct MI350P, its first PCIe-attached server accelerator in four years, with 144 GB HBM3E and no need for an eight-GPU platform. Early vLLM LLM benchmarks compared it with NVIDIA H200 NVL and RTX PRO 6000 Blackwell.
- **2026-12-01 — AMD specifications.** AMD specifies the MI350P as a 128-compute-unit card with 144 GB HBM3E, up to 4 TB/s peak theoretical memory bandwidth, PCIe 5.0 x16, and a 600 W maximum board-power setting configurable to 450 W. (2026-05-07) — <https://www.amd.com/en/blogs/2026/amd-instinct-mi350p-pcie-gpus-run-enterprise-ai-on-your.html>

## What changed

On 2026-05-07, AMD announced MI350P as a 144 GB HBM3E PCIe card for deployment in existing data-center infrastructure. On 2026-10-08, a vLLM user documented a gfx950 MXFP4 and INT4 inference-kernel bottleneck on a single MI350P. The related work remained in progress.

## How to use this

1. Install a supported AMD GPU driver. Use the documented vLLM Docker path or a compatible pip environment for ROCm.
  — <https://rocm.docs.amd.com/en/7.13.0-preview/ai-inference/vllm.html>
2. Use an MI350-compatible vLLM build and ROCm 7.0 or later. MI350 is gfx950 in the vLLM hardware requirements.
  — <https://github.com/vllm-project/vllm/blob/main/docs/getting_started/installation/gpu.rocm.inc.md>
3. Serve the model with vLLM. Set memory utilization and concurrency for the model, then validate latency and throughput on the target precision and batch shape.
  — <https://github.com/vllm-project/vllm/issues/60581>

## Best practices

- Prefer the documented Docker deployment path when possible. AMD recommends it for vLLM serving on supported GPUs.
  — <https://rocm.docs.amd.com/en/7.13.0-preview/ai-inference/vllm.html>
- Keep MI350 on ROCm 7.0 or later and use the ROCm-specific vLLM build. A generic PyPI installation can select incompatible CUDA wheels.
  — <https://github.com/vllm-project/vllm/blob/main/docs/getting_started/installation/gpu.rocm.inc.md>
- Benchmark the intended checkpoint and precision on the card before committing capacity. One MI350P user found the MXFP4 path substantially faster than an INT4 W4A16 path in its tested configuration.
  — <https://github.com/vllm-project/vllm/issues/60581>

## What practitioners say

- One vLLM practitioner reported that an MXFP4 checkpoint was preferable to the tested INT4 W4A16 checkpoint on a single MI350P because the latter used a slower kernel path. This was a workload-specific observation, not an AMD product claim. (2026-10-08)
  — <https://github.com/vllm-project/vllm/issues/60581>

## Superseded by this

- Applying the MI350-series maximum of 288 GB HBM3E and 8 TB/s to an individual MI350P card is obsolete. AMD distinguishes the card's 144 GB and 4 TB/s specifications from the larger MI350X and MI355X products.
  — <https://www.amd.com/en/products/accelerators/instinct/mi350.html>

## Still unknown

- Public material reviewed here does not establish an MI350P list price or a general commercial-availability date by region.
- The reported vLLM performance limitation is one configuration. It does not establish performance for other models, precisions, ROCm releases, or server designs.

## Sources

| source | title | read |
|---|---|---|
| https://www.amd.com/en/blogs/2026/amd-instinct-mi350p-pcie-gpus-run-enterprise-ai-on-your.html | AMD Instinct MI350P PCIe GPUs: Run Enterprise AI on Your Existing Infrastructure | 2026-12-02 |
| https://www.amd.com/en/products/accelerators/instinct/mi350.html | AMD Instinct MI350 Series GPUs | 2026-12-02 |
| https://www.amd.com/zh-cn/support/downloads/drivers.html/accelerators/instinct/instinct-mi350-series/amd-instinct-mi350p.html | AMD Instinct MI350P Drivers and Downloads | 2026-12-02 |
| https://rocm.docs.amd.com/en/7.13.0-preview/ai-inference/vllm.html | vLLM inference and serving on ROCm | 2026-12-02 |
| https://github.com/vllm-project/vllm/blob/main/docs/getting_started/installation/gpu.rocm.inc.md | vLLM ROCm GPU installation requirements | 2026-12-02 |
| https://github.com/vllm-project/vllm/issues/60581 | ROCm gfx950 MXFP4 activation quantization and INT4 W4A16 performance issue | 2026-12-02 |

## Agent brief {#agent-brief}

- **Subject:** project:amd-instinct-mi350p, thread amd-instinct-mi350p-launch, 4 dated events 2026-05-07 → 2026-12-01.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
