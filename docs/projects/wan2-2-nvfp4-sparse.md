---
title: Wan2.2-NVFP4-Sparse
category: projects
date: 2026-06-05
tags: [project, wan, wan2-2-nvfp4-sparse, wan2-2-nvfp4-sparse-development]
aliases: ["Wan2.2-NVFP4-Sparse"]
---

# Wan2.2-NVFP4-Sparse

**Development line:** `project:wan2-2-nvfp4-sparse` · thread `wan2-2-nvfp4-sparse-development`  
**Last event:** 2026-06-05 · 1 dated since 2026-06-05 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Wan2.2-NVFP4-Sparse, named LightWan2.2-A14B on the card since 27 July, is a version of Wan2.2-T2V/I2V-A14B for Blackwell owners who need a four-step local video generator. Capabilities: T2V; I2V; NVFP4 high/low pairs; dynamic sparse attention. Measure and limit: the author's table on RTX 5090 gives 9.1–26.7 s at 4 steps for 480p/720p, but the path requires RTX 50/Blackwell and T5/VAE, and I2V also requires an image encoder. Verdict: it makes sense as a specialized LightX2V pipeline; its claimed advantages on other hardware are not confirmed.

## Development line

- **2026-06-05 — Hugging Face reference for Wan2.2-NVFP4-Sparse.** Wan2.2-NVFP4-Sparse — named T2V/I2V high/low NVFP4 weights, including Comfy variants, appeared and were reordered; two ambiguous duplicates were removed from the root.

## What changed

2026-05-28: Wan2.2-NVFP4-Sparse — the model repository was initialized on Hugging Face. 2026-05-29: Wan2.2-NVFP4-Sparse — LightX2V announced the Wan 2.2 14B variant for T2V and I2V with NVFP4 quantization-aware step distillation and sparse attention for Blackwell; more than 50× on a single RTX 5090 is claimed. 2026-06-05: Wan2.2-NVFP4-Sparse — named T2V/I2V high/low NVFP4 weights, including Comfy variants, appeared and were reordered; two ambiguous duplicates were removed from the root. 2026-06-09: Wan2.2-NVFP4-Sparse — the card formalized I2V as the base model and added a separate launch path with an image encoder and input image. 2026-07-18: Wan2.2-NVFP4-Sparse — the instructions were moved from the outdated distill catalog to the current wan22/extreme scripts, and sequence-parallel variants for multiple GPUs were added. 2026-07-27: Wan2.2-NVFP4-Sparse — the card was renamed LightWan2.2-A14B; the old address now redirects to the new one.

## How to use this

From 2026-06-05, practitioners should treat the linked Hugging Face repository as a candidate source for Wan2.2-NVFP4-Sparse and verify its model card, files, license, and compatibility before use.

1. Check the platform: this path requires NVIDIA RTX 50-series or another Blackwell architecture; on other GPUs, do not count on the claimed NVFP4 mode.
  — <https://huggingface.co/lightx2v/LightWan2.2-A14B>
2. Run the recommended container lightx2v/lightx2v:26052801-cu130-5090, or build LightX2V and the NVFP4 kernel with CUTLASS following the card's instructions.
  — <https://huggingface.co/lightx2v/LightWan2.2-A14B>
3. Download the high/low NVFP4 weight pair that matches the task, T2V or I2V, and prepare Wan2.2 T5 and VAE; for I2V, also prepare the image encoder and the source image.
  — <https://huggingface.co/lightx2v/LightWan2.2-A14B>
4. In the configuration, specify the paths to both checkpoint files, high_noise_quantized_ckpt and low_noise_quantized_ckpt; the starting T2V configuration sets 4 steps, 81 frames, 480×832 and a sparse-attention ratio of 0.9.
  — <https://github.com/ModelTC/LightX2V/blob/main/configs/wan22/extreme/wan_moe_t2v_distill_nvfp4_sparse_attn.json>
5. For T2V, set lightx2v_path and model_path in the current run_wan22_moe_t2v_extreme.sh, then run it; the script calls model_cls wan2.2_moe with the T2V extreme config.
  — <https://github.com/ModelTC/LightX2V/blob/main/scripts/wan22/extreme/run_wan22_moe_t2v_extreme.sh>
6. For I2V, set the same paths and image_path in run_wan22_moe_i2v_extreme.sh; the script uses the I2V extreme config and saves an MP4 result.
  — <https://github.com/ModelTC/LightX2V/blob/main/scripts/wan22/extreme/run_wan22_moe_i2v_extreme.sh>

## Best practices

- Use the recommended Docker image and the official extreme scripts: they are the documented route for this model, not just a general Hub widget for Diffusers.
  — <https://huggingface.co/lightx2v/LightWan2.2-A14B>
- Keep the high- and low-noise weights as a pair and set both explicit paths in the configuration; do not go back to the removed generic high_nvfp4/low_nvfp4 filenames.
  — <https://github.com/ModelTC/LightX2V/blob/main/configs/wan22/extreme/wan_moe_t2v_distill_nvfp4_sparse_attn.json>
- Apply sparse attention primarily at high resolution; enable CPU offload only when memory is short, because the card warns about lower throughput.
  — <https://huggingface.co/lightx2v/LightWan2.2-A14B>
- Before production use, compare your own prompt set with the FP8 base for prompt adherence: one open but unresolved issue reported worse prompt following in FP4, and this does not equal a confirmed general quality regression.
  — <https://github.com/ModelTC/LightX2V/issues/1147>

## Superseded by this

- Instructions referring to the generic high_nvfp4.safetensors and low_nvfp4.safetensors are outdated: both files were removed from the repository. Obsolete since 2026-06-05 ([source](https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/0191e9d9499dfc0bc7fcfbc24b678e94b918c405)).
- Instructions with the paths scripts/wan22/distill/run_wan22_moe_*_extreme.sh are outdated: the card moved the launch to scripts/wan22/extreme and added sequence-parallel variants. Obsolete since 2026-07-18 ([source](https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/3eef5caddabe719c0a96fd8f3f703f5f1f235f8b)).
- Wan2.2-NVFP4-Sparse as the current card name is outdated: on the card it is replaced by LightWan2.2-A14B; the old URL is kept as a redirect. Obsolete since 2026-07-27 ([source](https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/27213d1d4a6cfb1ecd9c60d214764c917d0f6c45)).

## Still unknown

- The July 19, 2026 LightX2V blog entry named in the project README returned 404 during verification, so it is not used as evidence of a model or runtime update.
- The RTX 5090 timings and 50×-plus claim are author-reported; no independent Blackwell reproduction was run here.
- Issue #1147 reports weaker prompt adherence than an FP8 comparison, but it is unassigned and has no maintainer response or reproducible benchmark, so it does not prove a general quality regression.
- The Hub shows generic Diffusers sample code, but no execution was found proving that it replaces the documented LightX2V setup with explicit high/low checkpoint paths and NVFP4 kernels.
- July 27 proves the model-card rename and the old URL currently redirects, but the exact timestamp of the Hugging Face repository redirect was not exposed.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/lightx2v/Wan2.2-NVFP4-Sparse | Historical Wan2.2-NVFP4-Sparse URL, redirecting to LightWan2.2-A14B | 2026-09-06 |
| https://huggingface.co/lightx2v/LightWan2.2-A14B | LightWan2.2-A14B model card | 2026-09-06 |
| https://huggingface.co/lightx2v/LightWan2.2-A14B/commits/main | LightWan2.2-A14B commit history | 2026-09-06 |
| https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/0191e9d9499dfc0bc7fcfbc24b678e94b918c405 | Remove extra NVFP4 safetensors files | 2026-09-06 |
| https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/4dbf88dc61135c02943f3f54c99acee05ed856db | Model-card update adding the I2V route | 2026-09-06 |
| https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/3eef5caddabe719c0a96fd8f3f703f5f1f235f8b | Model-card update moving to extreme and sequence-parallel scripts | 2026-09-06 |
| https://huggingface.co/lightx2v/LightWan2.2-A14B/commit/27213d1d4a6cfb1ecd9c60d214764c917d0f6c45 | Model-card update renaming LightWan2.2-A14B | 2026-09-06 |
| https://github.com/ModelTC/LightX2V/blob/main/README.md | LightX2V English README and dated release log | 2026-09-06 |
| https://github.com/ModelTC/LightX2V/blob/main/README_zh.md | LightX2V Simplified Chinese README and dated release log | 2026-09-06 |
| https://github.com/ModelTC/LightX2V/blob/main/configs/wan22/extreme/wan_moe_t2v_distill_nvfp4_sparse_attn.json | T2V NVFP4 sparse-attention configuration | 2026-09-06 |
| https://github.com/ModelTC/LightX2V/blob/main/scripts/wan22/extreme/run_wan22_moe_t2v_extreme.sh | T2V extreme launch script | 2026-09-06 |
| https://github.com/ModelTC/LightX2V/blob/main/scripts/wan22/extreme/run_wan22_moe_i2v_extreme.sh | I2V extreme launch script | 2026-09-06 |
| https://lightx2v-en.readthedocs.io/en/latest/getting_started/model_structure.html | LightX2V model format and loading guide | 2026-09-06 |
| https://github.com/ModelTC/LightX2V/issues/1147 | Open community report on NVFP4 prompt adherence | 2026-09-06 |

## Agent brief {#agent-brief}

- **Subject:** `project:wan2-2-nvfp4-sparse`, thread `wan2-2-nvfp4-sparse-development`, 1 dated events 2026-06-05 → 2026-06-05.
- **Practical note:** From 2026-06-05, practitioners should treat the linked Hugging Face repository as a candidate source for Wan2.2-NVFP4-Sparse and verify its model card, files, license, and compatibility before use.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
