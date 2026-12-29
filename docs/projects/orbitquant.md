---
title: OrbitQuant
category: projects

tags: [orbitquant, orbitquant-development, project]
aliases: ["OrbitQuant"]
---

# OrbitQuant

**Development line:** `project:orbitquant` · thread `orbitquant-development`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-05 · confidence: high

## What it is

OrbitQuant is a Python library and a post-training quantization method for image and video diffusion transformers. Capabilities: RPBH rotation, shared Lloyd–Max codebooks, W2A4–W4A6 recipes, Transformers/Diffusers/PyTorch integrations, and packed CUDA, Triton and Metal execution. Limitation: for an unknown architecture, module coverage does not prove that quality is preserved, so the result must be measured before the artifact is published. Verdict: this is a practical route to data-free low-bit inference, but not a universal replacement for checking the quality of a specific model.

## Development line

- The dated line is not written up yet; what is known stands in the sections below.

## What changed

2026-07-07 — the OrbitQuant method page was published for calibration-free weight-and-activation quantization of image and video diffusion transformers. 2026-07-09 — the first series of OrbitQuant packages, 0.1.0–0.1.6, was released on PyPI. 2026-07-10 — versions 0.2.0–0.3.1 were released. 2026-07-11 — version 0.4.0 was released. 2026-07-12 — version 0.5.0 was released. 2026-07-14 — versions 0.6.0–0.9.0 were released. 2026-08-04 — the current version according to the verified registry, 0.9.2, was published.

## How to use this

As of 2026-07-07, treat OrbitQuant as an unresearched project reference and verify its purpose, capabilities, and status before using it in practice.

1. Install the Hugging Face integration: `pip install "orbitquant[hf]"`.
  — <https://github.com/iamwavecut/OrbitQuant>
2. Before conversion, load the model and check the machine-readable coverage via `inspect_linear_module_policy()`; separately examine the skipped and unsupported modules.
  — <https://github.com/iamwavecut/OrbitQuant>
3. For Transformers, pass `OrbitQuantConfig(target_policy="auto")` to `from_pretrained()`, then save the packed artifact via `save_pretrained()`.
  — <https://github.com/iamwavecut/OrbitQuant>
4. For Diffusers, create `build_diffusers_pipeline_quantization_config(...)`, quantize the `transformer` component and load the pipeline in BF16.
  — <https://github.com/iamwavecut/OrbitQuant>
5. In ComfyUI, connect the matching OrbitQuant loader to the original Diffusers pipeline, specify the local `artifact_path`, and use the returned pipeline further down the graph.
  — <https://pypi.org/project/comfyui-orbitquant/>

## Best practices

- Do not update Triton separately from PyTorch: the package uses the Triton from PyTorch's Linux wheels as a CUDA fallback.
  — <https://github.com/iamwavecut/OrbitQuant>
- For unknown architectures, first check the policy coverage and measure generation quality; automatic module detection is not a guarantee of quality.
  — <https://github.com/iamwavecut/OrbitQuant>
- Use `auto_fused` for the packed runtime, and `dequant_bf16` only as an explicit compatibility/debug path.
  — <https://pypi.org/project/comfyui-orbitquant/>
- Before loading a ComfyUI artifact, check the manifest, checksums, source metadata, bit settings and target policy.
  — <https://pypi.org/project/comfyui-orbitquant/>

## Superseded by this

- 2026-08-04 — OrbitQuant versions before 0.9.2 are not the current release in the verified PyPI release history.
- 2026-07-09 — the early 0.1.0–0.1.6 series was replaced by later releases; for a new installation, check the current version on PyPI.

## Still unknown

- The method page and the article describe the research OrbitQuant, while the PyPI/GitHub implementation is declared a clean-room implementation; their practical interfaces and later release notes should not be attributed to the original 2026-07-07 publication.
- No primary dated changelog was found explaining the substantive differences between all package versions 0.1.0–0.9.2; release dates and numbers are confirmed, but not the full change-by-change scope.

## Sources

| source | title | read |
|---|---|---|
| https://saurabhcantina.github.io/orbitquant/ | OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers | 2026-09-05 |
| https://arxiv.org/abs/2607.02461 | OrbitQuant: Data-Agnostic Quantization for Image and Video Diffusion Transformers | 2026-09-05 |
| https://github.com/iamwavecut/OrbitQuant | iamwavecut/OrbitQuant | 2026-09-05 |
| https://pypi.org/project/orbitquant/ | orbitquant · PyPI | 2026-09-05 |
| https://pypi.org/project/comfyui-orbitquant/ | comfyui-orbitquant · PyPI | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:orbitquant`, thread `orbitquant-development`, 0 dated events - → -.
- **Practical note:** As of 2026-07-07, treat OrbitQuant as an unresearched project reference and verify its purpose, capabilities, and status before using it in practice.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
