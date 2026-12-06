---
title: Tencent Hunyuan — Hunyuan model releases
category: projects
date: 2025-07-04
tags: [hunyuan, hunyuan-model-releases, project, tencent-hunyuan, tencent_hunyuan]
aliases: ["Hunyuan-A13B", "Tencent Hunyuan"]
---

# Tencent Hunyuan — Hunyuan model releases

**Development line:** `project:tencent-hunyuan` · thread `hunyuan-model-releases`  
**Last event:** 2025-07-04 · 2 dated since 2024-07-02 · **Researched:** 2026-09-04 · confidence: high

## What it is

Tencent Hunyuan is not one sequential model but a brand of several incompatible families: HunyuanDiT for image generation and Hunyuan-A13B for text, reasoning and tool calling. Hunyuan-A13B: 80B parameters, 13B active, 256K context. Practical conclusion: for a new LLM project, take A13B and its official serving path; choose DiT only to support an existing T2I pipeline.

## Development line

- **2024-07-02 — Tencent Hunyuan resources around HunyuanDiT v1.2 were recorded.** On 2024-07-02, the record linked the HunyuanDiT-v1.2 model page, the Hunyuan-Captioner Space, and Tencent-Hunyuan’s Hugging Face profile. From the links alone, this establishes a dated public-resource record around HunyuanDiT v1.2 and captioning tooling, but not whether those assets were released or updated that day.
- **2025-07-04 — Tencent Hunyuan A13B Instruct resources were recorded.** 80B total and 13B active parameters, thinking/no-thinking modes, 256K context, and the official Transformers, vLLM, SGLang and Docker paths.

## What changed

2024-07-02 — HunyuanDiT v1.2 was available as a package of weights and code for bilingual text-to-image generation; this is not an LLM. 2024-07-08 — HYDiT/HunyuanDiT v1.2 was released; the official repository separates this update from the materials published on 2 July. 2024-07-15 — standardized ComfyUI workflows and LoRA compatibility were added for HunyuanDiT 1.1/1.2. 2025-06-27 — Tencent opened Hunyuan-A13B-Pretrain, Instruct, Instruct-FP8 and Instruct-GPTQ-Int4; this is a separate MoE LLM line, not the next version of the DiT. 2025-07-04 — the relevance of this step is confirmed by the A13B release: 80B total and 13B active parameters, thinking/no-thinking modes, 256K context, and the official Transformers, vLLM, SGLang and Docker paths.

## How to use this

As of 2025-07-04, practitioners should treat Tencent Hunyuan’s dated public references as separate checkpoints: inspect the HunyuanDiT v1.2/captioning resources for the 2024 image-model line and the A13B Instruct model plus code repository for the 2025 language-model line, rather than assuming they are one interchangeable implementation.

1. Choose `tencent/Hunyuan-A13B-Instruct` for a chat, reasoning or tool-calling service; load it through Transformers with `trust_remote_code=True` and the standard chat template.
  — <https://huggingface.co/tencent/Hunyuan-A13B-Instruct>
2. For a local OpenAI-compatible API, start A13B with `vllm serve "tencent/Hunyuan-A13B-Instruct"`.
  — <https://huggingface.co/tencent/Hunyuan-A13B-Instruct>
3. Turn off reasoning with `enable_thinking=False` or the `/no_think` prefix when latency matters more than extended reasoning.
  — <https://github.com/Tencent-Hunyuan/Hunyuan-A13B>
4. For an existing HunyuanDiT image pipeline, use the Diffusers pipeline `Tencent-Hunyuan/HunyuanDiT-v1.2-Diffusers`; a distilled variant is available for faster output.
  — <https://github.com/Tencent-Hunyuan/HunyuanDiT>

## Best practices

- Do not mix the weights, API and expectations of HunyuanDiT with A13B: these are a T2I diffusion transformer and an MoE LLM, respectively.
  — <https://github.com/Tencent-Hunyuan/HunyuanDiT>
- For HunyuanDiT ControlNet, use the distilled base weights: the published ControlNet weights were trained on them.
  — <https://github.com/Tencent-Hunyuan/HunyuanDiT>
- For A13B in local serving, use the official container or a documented backend, and check the thinking-mode behavior on your own tasks before adding it to an agent route.
  — <https://github.com/Tencent-Hunyuan/Hunyuan-A13B>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The two dated points concern different modalities: HunyuanDiT is image generation, Hunyuan-A13B is a language MoE model. There is no evidence that A13B replaces DiT.
- For the 2024-07-02 event, no independent primary material was found that dates the release of v1.2 to 2 July exactly; the official changelog gives the v1.2 release as 2024-07-08.
- 2025-07-04 — the official repository dates the opening of the four A13B variants to 2025-06-27; source: https://github.com/Tencent-Hunyuan/Hunyuan-A13B. New separate events: 2024-07-08 — release of HYDiT v1.2; 2024-07-15 — ComfyUI workflows and LoRA compatibility; source: https://huggingface.co/Tencent-Hunyuan/HunyuanDiT-v1.2.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/Tencent-Hunyuan/HunyuanDiT-v1.2 | Tencent-Hunyuan/HunyuanDiT-v1.2 model card | 2026-09-05 |
| https://github.com/Tencent-Hunyuan/HunyuanDiT | Tencent-Hunyuan/HunyuanDiT | 2026-09-05 |
| https://huggingface.co/tencent/Hunyuan-A13B-Instruct | tencent/Hunyuan-A13B-Instruct model card | 2026-09-05 |
| https://github.com/Tencent-Hunyuan/Hunyuan-A13B | Tencent-Hunyuan/Hunyuan-A13B | 2026-09-05 |
| https://developer.cloud.tencent.com/article/2536652?policyId=1003 | 腾讯混元首款开源混合推理MoE模型发布，性能优异，激活参数仅13B | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:tencent-hunyuan`, thread `hunyuan-model-releases`, 2 dated events 2024-07-02 → 2025-07-04.
- **Practical note:** As of 2025-07-04, practitioners should treat Tencent Hunyuan’s dated public references as separate checkpoints: inspect the HunyuanDiT v1.2/captioning resources for the 2024 image-model line and the A13B Instruct model plus code repository for the 2025 language-model line, rather than assuming they are one interchangeable implementation.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
