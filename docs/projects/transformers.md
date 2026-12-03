---
title: "Transformers: release-v5-20-0"
category: "projects"
date: 2026-07-16
tags: ["project", "release-v5-20-0", "transformers"]
aliases: ["Transformers: release-v5-20-0"]
---

# Transformers: release-v5-20-0

**Development line:** project:transformers · thread release-v5-20-0  
**Last event:** 2026-07-16 · 4 dated since 2026-07-03 · **Researched:** 2026-11-25 · confidence: high

## What it is

Transformers is Hugging Face’s Python library for loading pretrained models, running inference with pipelines and fine-tuning with Trainer.

It provides model, processor and task-level APIs for text, vision, audio and multimodal workloads.

Model availability and runtime requirements vary by architecture and release.

We use the stable package for production and test model-specific upgrades before deployment.

## Development line

- **2026-07-03 — Hugging Face Transformers Releases v5.13.0 with Support for Kimi, MiMo, Nemotron, Qwen3 ASR, and VideoPrism.** Hugging Face released Transformers v5.13.0, adding support for Kimi K2.5, 2.6, and 2.7, Xiaomi MiMo-V2-Flash, NVIDIA Nemotron 3.5 ASR / Nemotron ASR Streaming, Alibaba Qwen3 ASR and Forced Aligner, Zyphra ZAYA1-8B, and Google DeepMind VideoPrism.
  - v5.13.0 uses one Kimi architecture implementation for Kimi K2.5 through K2.7. (2026-07-03) — <https://github.com/huggingface/transformers/releases/tag/v5.13.0>
- **2026-07-11 — Patch release v5.13.1.** Patch release v5.13.1 enabled Transformers for the latest vllm release. It fixed custom code issues with new linear layer type names and \_LazyAutoMapping.register.
  - The patch also made legacy-layer remapping more defensive for custom models. (2026-07-11) — <https://github.com/huggingface/transformers/releases/tag/v5.13.1>
- **2026-07-15 — Transformers v5.14.0 release adds Inkling and TIPSv2 models.** On 2026-07-15 the Hugging Face Transformers project published release v5.14.0. The release adds the Inkling open-weights multimodal model \(975B total parameters, 41B active\) and TIPSv2 model variants. It notes breaking changes to GPTNeoX and GPTBigCode weight naming and attention backend behavior for vLLM compatibility. It also includes kernel fixes, a FlashAttention-based SDPA prefill update, and generation improvements such as multi-token prediction support.
  - Inkling accepts text, image and audio inputs and generates text. The release’s 975B total and 41B active parameter figures apply to that integration. (2026-07-15) — <https://github.com/huggingface/transformers/releases/tag/v5.14.0>
- **2026-07-16 — Transformers: release-v5-20-0 update.** Transformers v5.14.1 fixed Inkling-related failures affecting assisted generation with EncoderDecoderCache and SDPA prefill with StaticCache without padding.

## What changed

v5.13.0 added Kimi, MiMo, Nemotron ASR, Qwen3 ASR, ZAYA1-8B and VideoPrism integrations. v5.13.1 repaired vLLM and custom-code compatibility around updated linear-layer names and lazy auto-mapping registration. v5.14.0 added Inkling and TIPSv2 support, generation updates, and compatibility-relevant GPTNeoX/GPTBigCode changes. v5.14.1 corrected Inkling integration issues in assisted generation and SDPA prefill.

## How to use this

1. Install the stable Transformers package, then verify the installation with a small pipeline inference call.
  — <https://huggingface.co/docs/transformers/main/installation>
2. Load a pretrained model, run inference through Pipeline, or fine-tune through Trainer according to the task.
  — <https://huggingface.co/docs/transformers/en/quicktour>
3. For Inkling specifically, upgrade to at least v5.14.0 and use the any-to-any pipeline with a compatible checkpoint and GPU configuration.
  — <https://github.com/huggingface/blog/blob/main/thinkingmachines-inkling.md>

## Best practices

- Prefer the stable package for normal use. Install from source only when testing unreleased changes or a pending fix, because the latest source version may not be stable.
  — <https://huggingface.co/docs/transformers/main/installation>
- Treat v5.14.0 as a migration point for code relying on GPTNeoX \`embed\_out\` naming or GPTBigCode attention-backend behavior.
  — <https://github.com/huggingface/transformers/releases/tag/v5.14.0>
- Plan capacity before local inference for full Inkling checkpoints: the documented bf16 checkpoint requires 2 TB VRAM and the NVFP4 checkpoint requires 600 GB VRAM.
  — <https://github.com/huggingface/blog/blob/main/thinkingmachines-inkling.md>

## Superseded by this

- Code expecting GPTNeoX \`embed\_out\` as the output head is superseded by the v5.14.0 remapping to \`lm\_head\`.
  — <https://github.com/huggingface/transformers/releases/tag/v5.14.0>
- Using v5.14.0 for affected Inkling assisted-generation and unpadded StaticCache SDPA prefill paths is superseded by the v5.14.1 fixes.
  — <https://github.com/huggingface/transformers/releases?after=v4.2.0>

## Still unknown

- The subject display names release-v5-20-0, but all reviewed events concern v5.13.0 through v5.14.0. The supplied subject name may be a branch-label mismatch.
- No qualifying Simplified-Chinese source was retained.
- No practitioner community discussion meeting the required evidence standard was found in the completed searches.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/huggingface/transformers/releases/tag/v5.13.0 | Release v5.13.0 | 2026-11-25 |
| https://github.com/huggingface/transformers/releases/tag/v5.13.1 | Patch release v5.13.1 | 2026-11-25 |
| https://github.com/huggingface/transformers/releases/tag/v5.14.0 | Release v5.14.0 | 2026-11-25 |
| https://github.com/huggingface/transformers/releases?after=v4.2.0 | Transformers releases | 2026-11-25 |
| https://huggingface.co/docs/transformers/main/installation | Transformers installation | 2026-11-25 |
| https://huggingface.co/docs/transformers/en/quicktour | Transformers quickstart | 2026-11-25 |
| https://github.com/huggingface/blog/blob/main/thinkingmachines-inkling.md | Thinking Machines Inkling on Hugging Face | 2026-11-25 |

## Agent brief {#agent-brief}

- **Subject:** project:transformers, thread release-v5-20-0, 4 dated events 2026-07-03 → 2026-07-16.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:13cd2592f441ad483607f133c911c5c29a414f93a344e46f9274c90f7105bb72 -->
# Transformers v5.25.0 — 2026-12-01

Transformers v5.25.0 добавляет архитектуры моделей и меняет загрузку kernels для разработчиков, которые используют Pipeline или `from_pretrained`.

Релиз поддерживает несколько новых архитектур. `kernels` теперь обязательная зависимость и включается по умолчанию при вызове `from_pretrained`. Обработка видео и pooling indices в Molmo2 получили несовместимые изменения.

### Usage and practices

- Установите стабильную версию Transformers с PyTorch. Затем создайте Pipeline или загрузите совместимую модель через `from_pretrained`. [Source](https://huggingface.co/docs/transformers/main/index)
- До обновления проверьте модельную карточку и документацию установленной версии. Для v5 не используйте устаревшие вызовы. [Source](https://huggingface.co/docs/transformers/main/index)
- Если kernels, включённые по умолчанию, меняют поведение или не подходят окружению, передайте `use_kernels=False` в `from_pretrained`. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)
- Зафиксируйте используемую версию. До написания или обновления кода сверяйте документацию этой версии и модельную карточку. [Source](https://huggingface.co/docs/transformers/main/index)
- Для явного выбора реализации attention зафиксируйте версию Hub kernel в идентификаторе. Совместимость проверьте по оборудованию, драйверам и требованиям kernel. [Source](https://huggingface.co/docs/transformers/v5.2.0/en/kernel_doc/loading_kernels)

### Additional evidence

- 2026-12-01: Ergo — MoE-модель с 1,1 трлн параметров, 55 млрд активных параметров и контекстом до 1 млн токенов. Для Molmo2VideoProcessor пример с видео длительностью 9,72 с при 25 fps теперь даёт 21 кадр вместо 19. Старые кэшированные результаты нужно пересоздать. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### Superseded guidance (retained for history)

- 2026-12-01: Прежнее поведение без автоматического включения kernels при `from_pretrained` устарело. Чтобы его сохранить, теперь передавайте `use_kernels=False`. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)
- 2026-12-01: Прежние Molmo2-кэши видеовходов и результаты, зависящие от старого выбора кадров, нельзя считать эквивалентными результатам v5.25.0. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### Limits and open questions

- Ключ subject содержит release-v5-20-0, но единственное проверенное событие и публичный релиз относятся к v5.25.0. Связь этого ключа с версией 5.20.0 не подтверждена.

<!-- Retained base: 500b41b18a2bfb10135ea8fcd0f94dce0b549dbc; article blob: 0d8d685ca5a82d3f80403622b27a012c9ce3d4c7 -->

<!-- live-update:03ea612114e15f780f755b7eb44ae5043be79f8c6d1cab6070889935ea77605b -->
# Transformers v5.25.0

Transformers v5.25.0 is a model framework for developers using supported architectures, kernels and Molmo2.

Transformers v5.25.0 expands supported architectures. It makes the kernels package and kernel loading the normal installation path. It also changes Molmo2 video-frame and pooling-index behavior.

### Usage and practices

- Install the stable PyTorch extra with `uv pip install "transformers\[torch\]"`, or follow the installation guidance for another backend. [Source](https://huggingface.co/docs/transformers/main/index)
- Start inference with a task pipeline and a Hub model. Replace them with the task-specific model and processor APIs when the workload needs more control. [Source](https://huggingface.co/docs/transformers/main/index)
- Load a compatible architecture through `AutoModel`, `AutoConfig` or `AutoTokenizer` with `from_pretrained()`; the Auto classes infer the architecture from the supplied model. [Source](https://huggingface.co/docs/transformers/model_doc/auto)
- If an upgrade must preserve earlier kernel behavior, pass `use_kernels=False` to `from_pretrained`. Otherwise, test the new default on the target hardware. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)
- Before writing or upgrading v5 code, check the installed version. Read its matching versioned documentation and the v5 migration guide instead of relying on older APIs. [Source](https://huggingface.co/docs/transformers/main/index)
- Read each selected model’s Hub model card. A model may require specific arguments or a minimum Transformers version. [Source](https://huggingface.co/docs/transformers/main/index)
- Regenerate Molmo2 video caches after upgrading because frame sampling can differ from earlier releases. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### What practitioners say

- A practitioner reported that, in a pre-release build, batched audio spectrograms with dynamic-range clipping could vary with the length of another waveform in the batch. They supplied a deterministic reproduction and advised testing batched and single-item preprocessing. (2026-11-29) [Source](https://github.com/huggingface/transformers/issues/51469)

### Additional evidence

- 2026-12-01: The release specifies that Ergo has 1.1T total parameters, 55B active parameters and a 1M-token context window. It also says the bundled Kolibri 1.1 reference implementation supports only eager and SDPA attention. For upgrades, Molmo2 video processing can change from 19 to 21 sampled frames for a 9.72-second, 25-fps input. Code that relies on batch-global pooling-index offsets must change. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### Superseded guidance (retained for history)

- 2026-12-01: Treating `kernels` as a separately installed optional dependency, with `use_kernels=False` as the default loading behavior, is obsolete for v5.25.0 installations. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### Limits and open questions

- The supplied display and thread name say release-v5-20-0. The reviewed event title, artifact and release URL identify v5.25.0, so the dated event is treated as v5.25.0.
- No useful Simplified Chinese public source was verified for this release.

<!-- Retained base: 4ef5c348f7389dc4f04ad7686f5ba8c81a26ef85; article blob: 030ffa2f15e17b6f06580d4aa78d6f4cffd2fc0f -->

<!-- live-update:4b3242fea7ea563ac036463e3d6e6bce7e1b04f2f78ecf3050caed5278c1cc03 -->
# Transformers v5.25.1 patches chat templates, Gemma 4, and kernel compatibility

Transformers v5.25.1 fixes chat templates, Gemma 4 inputs, and compatibility for developers using the library.

### Usage and practices

- Isolate the Python environment. Install the PyTorch extra with uv pip install "transformers\[torch\]", then run the documented pipeline smoke test. [Source](https://huggingface.co/docs/transformers/installation)
- Load the chat model’s tokenizer. Represent the conversation as role/content dictionaries, then call apply\_chat\_template before generation so the model receives its expected control tokens. [Source](https://huggingface.co/docs/transformers/chat_templating)
- Use a virtual environment and run the documented pipeline check after installation. The guide says the current package has been tested with Python 3.11\+ and PyTorch 2.6\+. [Source](https://huggingface.co/docs/transformers/installation)
- Use each model’s supplied chat template instead of inserting control tokens manually. Models fine-tuned from the same base can need different chat formats. [Source](https://huggingface.co/docs/transformers/chat_templating)
- For v5 or later, check the installed version’s documentation and the V5 migration guide before using older APIs. Read the model card for model-specific minimum-version and template requirements. [Source](https://pypi.org/project/transformers/)

### Additional evidence

- 2026-12-02: PyPI records two universal Python 3 distribution artifacts for transformers 5.25.1. Both were uploaded on December 2 with Trusted Publishing provenance tied to the huggingface/transformers repository commit 377606c. [Source](https://pypi.org/project/transformers/5.25.1/)
- 2026-12-02: The release notes list five fixes: tokenizer-configured control-token sanitization in chat templates, Gemma 4 per-layer inputs under tensor parallelism, activate\_past\_recording’s default value, mamba-ssm v6 and flash-attn4 v2 use, and kernel compatibility adjustments. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.1)

### Limits and open questions

- The subject display name refers to release-v5-20-0. The sole reviewed event and its public release page identify v5.25.1. The supplied evidence does not show whether this is an intentional umbrella subject or a naming mismatch.
- No qualified Simplified-Chinese source was found in the executed Chinese searches. English sources were not substituted for that lane.

<!-- Retained base: fda589b47ce686e8315e23f314acb0f94335b2f6; article blob: d9c7857b38efee24618915486e50befacf9d9cf3 -->
