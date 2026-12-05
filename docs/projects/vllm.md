---
title: "Vllm: v0-29-0rc5 — V0 29 0Rc5"
category: "projects"
date: 2026-10-05
tags: ["project", "v0-29-0rc5", "vllm"]
aliases: ["Vllm: v0-29-0rc5"]
---

# Vllm: v0-29-0rc5 — V0 29 0Rc5

**Development line:** project:vllm · thread v0-29-0rc5  
**Last event:** 2026-10-05 · 10 dated since 2026-09-08 · **Researched:** 2026-11-25 · confidence: high

## What it is

vLLM is an open-source engine for teams serving language and multimodal models through Python or an OpenAI-compatible HTTP API.

- Offline batched inference and online serving.
- Continuous batching and paged KV-cache management.
- Speculative decoding and distributed deployment paths.

Model support, attention backends, and package installation vary by accelerator and release.

Use a pinned stable release for production, and validate upgrades against the exact model, driver, and serving configuration.

## Development line

- **2026-09-08 — vllm v0.29.0rc5 release.** Core changes set default prefix_cache_retention_interval to dense for Mamba, alongside other model improvements.
- **2026-09-08 — v0.29.0rc6 Release.** Release candidate v0.29.0rc6 of the vllm generative AI library fixes core hybrid models to apply dense prefix cache default.
- **2026-09-08 — other reporting on this date.**
  - The rc5 tag resolves to commit 7074c53, providing a fixed source identity for the Mamba prefix-cache-default change. (2026-09-08) — <https://github.com/vllm-project/vllm/releases/tag/v0.29.0rc5>
  - The rc6 tag resolves to commit 2cd1644, separating the hybrid-model dense-default repair from the preceding rc5 change. (2026-09-08) — <https://github.com/vllm-project/vllm/releases/tag/v0.29.0rc6>
- **2026-09-10 — vLLM v0.29.0 Release Notes.** v0.29.0 released with 594 commits from 277 contributors. Highlights include Model Runner V2 as default, new models (Hy4-preview, Tencent 770B/49B MoE, Qwen3.8-Flash-Next, GraniteSWA, NemotronH_Omni_Reasoning_V3, Kimi K3), speculative decoding metrics, RL weight sync with sharded_rdt P2P backend, Mamba prefix caching improvements, FlashInfer all-reduce enabled by default, and removal of ten deprecated model architectures.
  - The stable release records 594 commits from 277 contributors; Model Runner V2 became the default for all models, while Model Runner V1 remained for some ROCm models and unsupported features. (2026-09-10) — <https://github.com/vllm-project/vllm/releases/tag/v0.29.0>
- **2026-09-12 — vLLM v0.29.1rc0 Release with Dual-key Gumbel-max Watermarking.** Release candidate v0.29.1rc0 of the vLLM library adds dual-key Gumbel-max watermarking for speculative decoding.
  - The rc0 tag resolves to commit 74e48d9, fixing the exact code identity for the dual-key Gumbel-max watermarking candidate. (2026-09-12) — <https://github.com/vllm-project/vllm/releases/tag/v0.29.1rc0>
- **2026-09-17 — v0.30.0rc1: Isolate supplemental FlashInfer BF16 autotuning.** Release candidate v0.30.0rc1 includes a bugfix isolating supplemental FlashInfer BF16 autotuning (#57285), signed off by jiahanc and co-authored by OpenAI Codex.
  - The release title identifies the change as issue #57285 and confines it to supplemental FlashInfer BF16 autotuning. (2026-09-17) — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0rc1>
- **2026-09-18 — vllm v0.30.0rc2 release.** Release candidate v0.30.0rc2 for the vllm project adds bugfixes and development updates.
  - The rc2 tag resolves to commit 4de8478, providing a fixed source identity for this pre-release step; the release page does not provide further user-facing detail. (2026-09-18) — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0rc2>
- **2026-09-22 — vLLM v0.30.0 release highlights 762 commits from 315 contributors.** Release v0.30.0 introduces new models (DeepSeek-V4.1-Flash, DeepGEMM Mega-mHC, async Engram prefetch), Fast Start persistent weight-cache daemon, Gumbel-max watermarking, Model Runner V2 with MTP/EAGLE3 speculative decoding, HiSparse host-resident KV tier, and performance kernels for Qwen3.8-Flash-Next and Kimi K3.
  - The stable release records 762 commits from 315 contributors and identifies Fast Start as a per-GPU daemon that keeps post-quantized, tensor-parallel-sharded weights in GPU memory for CUDA-IPC remapping. (2026-09-22) — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0>
- **2026-09-29 — v0.31.0rc1: [CI/Build] Skip the snapshot runtime on CUDA 12.x images (#59118).** Skip the snapshot runtime on CUDA 12.x images in the CI build pipeline.
  - The rc1 tag resolves to commit ee09ef4; the change is explicitly a CUDA 12.x image CI/build adjustment, not a serving-runtime behavior change. (2026-09-29) — <https://github.com/vllm-project/vllm/releases/tag/v0.31.0rc1>
- **2026-09-30 — vLLM v0.31.0rc2 Released.** vLLM published release candidate v0.31.0rc2, featuring a bugfix for Mamba to keep the prompt-end prefill checkpoint under sparse runtime conditions.
  - The rc2 tag resolves to commit 7a7283a and identifies the affected path as Mamba sparse-runtime handling of the prompt-end prefill checkpoint. (2026-09-30) — <https://github.com/vllm-project/vllm/releases/tag/v0.31.0rc2>
- **2026-10-05 — Vllm: v0-29-0rc5 update.** vLLM v0.31.0 became stable with 717 commits from 307 contributors; its highlights include DeepSeek-V4.1-Flash performance work and additional Mamba/cache-related execution changes.

## What changed

Model Runner V2 became the default. The line expanded model and speculative-decoding support, refined Mamba and prefix-cache behavior, added Gumbel-max watermarking, introduced persistent GPU weight caching and host-resident KV storage, and fixed CUDA-image builds and Mamba checkpoints.

## How to use this

1. Choose an accelerator-supported installation route and create an isolated Python environment before installing vLLM.
  — <https://docs.vllm.ai/en/latest/getting_started/quickstart/>
2. For offline work, load a supported model through the Python API and submit a batch of prompts.
  — <https://docs.vllm.ai/en/latest/getting_started/quickstart/>
3. For online work, launch the documented OpenAI-compatible server and use the matching client API endpoint.
  — <https://docs.vllm.ai/en/latest/getting_started/quickstart/>
4. Pin the release image or wheel for deployment instead of relying on an unversioned artifact.
  — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0>

## Best practices

- Match the installation path to the target accelerator; vLLM documents separate paths for NVIDIA CUDA, AMD ROCm, Intel XPU, Apple Silicon, CPU, and plugins.
  — <https://docs.vllm.ai/en/latest/getting_started/installation/>
- Pre-download compiled kernels on newer NVIDIA GPUs when startup latency matters, because otherwise vLLM may download and compile them during startup.
  — <https://docs.vllm.ai/en/latest/getting_started/quickstart/>
- Treat runner, cache, and environment-variable changes as upgrade work: v0.30.0 removed previously deprecated environment variables and changed several serving interfaces.
  — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0>

## Superseded by this

- v0.29.0 release candidates are superseded as a production baseline by v0.29.0 stable.
  — <https://github.com/vllm-project/vllm/releases/tag/v0.29.0>
- v0.30.0 release candidates are superseded as a production baseline by v0.30.0 stable.
  — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0>
- The deprecated VLLM_PREFIX_CACHE_RETENTION_INTERVAL and VLLM_MM_HASHER_ALGORITHM environment variables were removed in v0.30.0.
  — <https://github.com/vllm-project/vllm/releases/tag/v0.30.0>
- v0.31.0 release candidates are superseded as a production baseline by v0.31.0 stable.
  — <https://github.com/vllm-project/vllm/releases/tag/v0.31.0>

## Still unknown

- The subject key is named for v0.29.0rc5, while the included sequence extends through v0.31.0rc2; the evidence supports treating it as one continuous vLLM release-development line.
- No qualified Simplified-Chinese release analysis or practitioner report for these exact core releases was found. English evidence was not substituted for the Chinese lane.
- No qualified community page was found that discussed one of these exact release steps with a dated practitioner assessment.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/vllm-project/vllm/releases/tag/v0.29.0rc5 | Release v0.29.0rc5 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.29.0rc6 | Release v0.29.0rc6 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.29.0 | Release v0.29.0 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.29.1rc0 | Release v0.29.1rc0 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.30.0rc1 | Release v0.30.0rc1: Isolate supplemental FlashInfer BF16 autotuning | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.30.0rc2 | Release v0.30.0rc2 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.30.0 | Release v0.30.0 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.31.0rc1 | Release v0.31.0rc1: Skip the snapshot runtime on CUDA 12.x images | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.31.0rc2 | Release v0.31.0rc2 | 2026-11-25 |
| https://github.com/vllm-project/vllm/releases/tag/v0.31.0 | Release v0.31.0 | 2026-11-25 |
| https://docs.vllm.ai/en/latest/getting_started/quickstart/ | Quickstart | 2026-11-25 |
| https://docs.vllm.ai/en/latest/getting_started/installation/ | Installation | 2026-11-25 |

## Agent brief {#agent-brief}

- **Subject:** project:vllm, thread v0-29-0rc5, 10 dated events 2026-09-08 → 2026-10-05.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:48447d0acadcc742535d67152450c490583cc13a48a381442e3368b97d75e68f -->
# 2026-12-01 — vLLM v0.35.0rc0 adds LHBNC support to OffloadingConnector

vLLM v0.35.0rc0 is a release candidate for practitioners using LHBNC with OffloadingConnector for KV-cache offload.

It adds LHBNC KV-cache-layout support for KV offload through OffloadingConnector. The change is linked to closure of an earlier LHBNC native CPU-offload correctness report. Validate restored-prefix outputs before production deployment.

### Usage and practices

- Start vLLM with `vllm serve <model>`. Configure `OffloadingConnector` as the KV connector, set `kv_role` to `kv_both`, and set a CPU-memory allocation in `kv_connector_extra_config`. [Source](https://docs.vllm.ai/en/v0.30.0/features/kv_offloading_usage/)
- For multi-tier offload, set `spec_name` to `TieringOffloadingSpec` and provide the ordered secondary-tier configuration. The CPU tier remains the only tier with direct GPU access. [Source](https://docs.vllm.ai/en/v0.30.0/features/kv_offloading_usage/)
- Select LHBNC only in the release candidate being evaluated. Then test a cache-hit workload that moves a prefix from the CPU tier back to GPU before relying on the output. [Source](https://github.com/vllm-project/vllm/issues/60004)
- Treat `cpu_bytes_to_use` as a total allocation across workers, not a per-worker allocation. Choose block or chunk sizing deliberately because the configuration options are mutually constrained. [Source](https://docs.vllm.ai/en/v0.30.0/features/kv_offloading_usage/)
- Validate restored-prefix outputs after enabling LHBNC. A prior report found silent incorrect CPU-tier cache-hit outputs under this layout, so storage and hit metrics alone were insufficient evidence. [Source](https://github.com/vllm-project/vllm/issues/60004)

### What practitioners say

- One practitioner reported that LHBNC with native CPU offload could produce incorrect text after a CPU-tier prefix-cache hit, even though the system recorded stores and hits normally. (2026-10-05) [Source](https://github.com/vllm-project/vllm/issues/60004)

### Additional evidence

- 2026-12-01: The release tag points to commit `6b013f5`. The linked LHBNC offload defect was marked completed through pull request `#69883` on the same date. This connects the release-candidate feature to the earlier native CPU-offload failure report. [Source](https://github.com/vllm-project/vllm/issues/60004)

### Subsequent developments

- 2026-10-05: A practitioner reported that explicitly selecting `VLLM_KV_CACHE_LAYOUT=LHBNC` with native CPU offload could return incorrect output after restoring a prefix from the CPU tier. The report included a reproduction using DeepSeek-R1-Distill-Qwen-14B on an A100. [Source](https://github.com/vllm-project/vllm/issues/60004)

### Superseded guidance (retained for history)

- 2026-12-01: Guidance telling OffloadingConnector users to avoid LHBNC because it could restore incorrect native CPU-offload data is obsolete for the v0.35.0rc0 change set. The release candidate adds LHBNC support and closes the linked defect. [Source](https://github.com/vllm-project/vllm/releases/tag/v0.35.0rc0)

### Limits and open questions

- No first-party benchmark or compatibility matrix was found for LHBNC with the v0.35.0rc0 OffloadingConnector implementation.
- The supplied release page exposes the tag, commit, timestamp, and change title, but its rendered release body was unavailable during retrieval.
- The research did not establish whether a subsequent stable release replaced this release candidate.

<!-- Retained base: 335f4674ca4089c2c956d338df171f093d8192bb; article blob: e3638c1b4813b8bfed2e0b33b3314112ef805333 -->

<!-- live-update:b7c2827e14f09e0f53269b63b578be9e7dd9b785ed0342f9d8a73a5cc3039e14 -->
## 2026-12-04 — vLLM v0.35.0rc1 updates FlashInfer for SM90 support

vLLM v0.35.0rc1 updates flashinfer-python to 0.7.6.post1. The update restores SM90 attention-output support.

### Usage and practices

- Create an environment for the target accelerator and install vLLM with the matching backend. On NVIDIA GPUs, download the precompiled kernels. [Source](https://docs.vllm.ai/en/stable/getting_started/quickstart/)
- Start a server with `vllm serve` and the chosen model. [Source](https://docs.vllm.ai/en/stable/getting_started/quickstart/)
- Send OpenAI-compatible completion or chat-completion requests to the server endpoint. [Source](https://docs.vllm.ai/en/stable/getting_started/quickstart/)
- Run `vllm download-kernels` after installing or upgrading, so the precompiled kernels are there before startup. [Source](https://docs.vllm.ai/en/stable/getting_started/quickstart/)
- Set `--generation-config vllm` to get vLLM defaults instead of the generation parameters from a model repository. [Source](https://docs.vllm.ai/en/stable/getting_started/quickstart/)
- Leave attention-backend selection on automatic unless a deployment has a tested reason to pick a backend. [Source](https://docs.vllm.ai/en/stable/getting_started/quickstart/)

### Additional evidence

- 2026-12-04: A technical analysis from the same time narrows the affected path to FlashInfer kernel selection on H100 SXM systems. It describes a fused-MoE regression and names 0.7.6 as the preceding dependency version. [Source](https://alcybr.com/blog/vllm-release-candidate-addresses-h100-fused-moe-regression)

### Superseded guidance (retained for history)

- 2026-12-04: On the affected vLLM release-candidate dependency path, flashinfer-python 0.7.6 is replaced by 0.7.6.post1. [Source](https://alcybr.com/blog/vllm-release-candidate-addresses-h100-fused-moe-regression)

### Limits and open questions

- The name given for this release was v0-29-0rc5, but the release itself is v0.35.0rc1. Public evidence does not say whether these are aliases or separate version lines.
- The first-party release page gives the dependency bump and the SM90 AO restoration. It does not state the H100 SXM scope that the secondary analysis reports.

<!-- Retained base: 6ebb39380b0e58d05edafb9de6b6e5d3e9566a8e; article blob: c2c0214df4faa909945c24c8a8e204332d17e2d2 -->
