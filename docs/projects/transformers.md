---
title: "Transformers"
category: "projects"
date: 2026-07-16
tags: ["project", "release-v5-20-0", "transformers"]
aliases: ["Transformers"]
---

# Transformers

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

Transformers v5.25.0 adds model architectures and changes how kernels are loaded for developers who use Pipeline or `from_pretrained`.

The release supports several new architectures. `kernels` is now a required dependency and is enabled by default when `from_pretrained` is called. Video processing and pooling indices in Molmo2 received incompatible changes.

### Usage and practices

- Install the stable version of Transformers with PyTorch. Then create a Pipeline or load a compatible model via `from_pretrained`. [Source](https://huggingface.co/docs/transformers/main/index)
- Before upgrading, check the model card and the documentation for the installed version. For v5, do not use outdated calls. [Source](https://huggingface.co/docs/transformers/main/index)
- If kernels enabled by default change behaviour or do not suit the environment, pass `use_kernels=False` to `from_pretrained`. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)
- Pin the version you use. Before writing or updating code, check the documentation for this version and the model card. [Source](https://huggingface.co/docs/transformers/main/index)
- For an explicit choice of attention implementation, pin the Hub kernel version in the identifier. Check compatibility against hardware, drivers and kernel requirements. [Source](https://huggingface.co/docs/transformers/v5.2.0/en/kernel_doc/loading_kernels)

### Additional evidence

- 2026-12-01: Ergo — a MoE model with 1.1 trillion parameters, 55 billion active parameters and a context of up to 1 million tokens. For Molmo2VideoProcessor, an example with a 9.72 s video at 25 fps now yields 21 frames instead of 19. Old cached results need to be regenerated. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### Superseded guidance (retained for history)

- 2026-12-01: The previous behaviour, without automatic kernel enabling in `from_pretrained`, is outdated. To keep it, now pass `use_kernels=False`. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)
- 2026-12-01: Earlier Molmo2 video-input caches and results that depend on the old frame selection cannot be considered equivalent to v5.25.0 results. [Source](https://github.com/huggingface/transformers/releases/tag/v5.25.0)

### Limits and open questions

- The subject key contains release-v5-20-0, but the only verified event and the public release relate to v5.25.0. The link of this key to version 5.20.0 is not confirmed.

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

<!-- live-update:3ec1106e1e45d0412e760792763f136308c6a39ce3602048d1aba11eba96f70b -->
## 2026-12-04 — Transformers v5.26.0 adds Qwen4, Molmo3, WeatherNext 2 and Liquid Codec support

The release adds Qwen4 and Qwen4 MoE, Molmo3, WeatherNext 2 and Liquid Codec. It updates the Hub kernels to mamba-ssm v6 and flash-attn4 v2. It also brings breaking changes to RotaryEmbedding and Indexer.

### Usage and practices

- Install the stable package with PyTorch, then run the documented pipeline smoke test. [Source](https://huggingface.co/docs/transformers/installation)
- Use pipeline for a task-level interface. Load a tokenizer and a task-specific AutoModel class when the application needs direct control. [Source](https://huggingface.co/docs/hub/en/transformers)
- In a v5 project, check the installed version first. Read the matching documentation and model card, then follow the v5 migration guidance before writing integration code. [Source](https://huggingface.co/docs/transformers/main/index)
- Pin a Hub revision by commit hash when you need reproducibility. A commit-addressed load uses the cached files and skips repeated Hub checks. [Source](https://huggingface.co/docs/transformers/installation)
- Read the documentation for the installed version. Do not carry older-version APIs into a v5 integration. [Source](https://huggingface.co/docs/transformers/main/index)
- Treat a source install as experimental, not as a replacement for the stable release, because the source version may be unstable. [Source](https://huggingface.co/docs/transformers/installation)

### What practitioners say

- A maintainer reports that Qwen4-Exp and Qwen4 MoE fail with CPU or disk offload in v5.26.0. Anyone relying on device\_map="auto" should test that path before adopting the release. (2026-12-04) [Source](https://github.com/huggingface/transformers/issues/51714)

### Additional evidence

- 2026-12-04: The release names Qwen4ForCausalLM for text generation and Qwen4ForConditionalGeneration for image and video inputs. Its documented example checkpoint is Qwen/Qwen4-27B. [Source](https://github.com/huggingface/transformers/releases/tag/v5.26.0)
- 2026-12-04: WeatherNext 2 support covers a 0.25° full-resolution checkpoint and a 1° Mini checkpoint, both with six-hour ensemble forecasts. Liquid Codec turns 24 kHz audio into 12 codebooks of 2,016 codes at 12.5 Hz. [Source](https://github.com/huggingface/transformers/releases/tag/v5.26.0)
- 2026-12-04: The release time is reported as 02:09 UTC. The same report mentions a multi-token prediction addition and restored Flash Attention support for eligible Gemma 4 E2B and E4B checkpoints. [Source](https://www.jls42.org/zh/news/ia-actualites-04-dec-2026)
- 2026-12-04: A reported v5.26.0 limitation hits Qwen4-Exp and Qwen4 MoE. CPU or disk offload can fail on the first forward pass. Loading fully on GPU is reported as unaffected. [Source](https://github.com/huggingface/transformers/issues/51714)

### Superseded guidance (retained for history)

- 2026-12-04: Earlier RotaryEmbedding canonical-parent names and pre-refactor Indexer integrations do not work with this release. [Source](https://github.com/huggingface/transformers/releases/tag/v5.26.0)

### Limits and open questions

- The public issue was still in review when read. It is not known whether a v5.26.x patch has fixed the offload defect.
- PyPI package availability and kernel compatibility in specific deployments were not tested.

<!-- Retained base: 30bd9889eb11c7e589130eab7b3174368d9677ad; article blob: f5aa445b789a57a8cf34e2795f7ca96e8aafa088 -->

<!-- live-update:e641a7eb8c8ea390faafd23af09da1014ce841a7d4766552dfcb9968e7f47cd2 -->
## 2026-12-04 — Transformers v5.26.0 adds Qwen4, Molmo3, WeatherNext 2 and Liquid Codec support

Transformers v5.26.0 adds the Qwen4 and Qwen4 MoE model classes, Molmo3 grounding support, WeatherNext 2 checkpoints and Liquid Codec audio processing. It also changes the RotaryEmbedding parent names and refactors Indexers.

### Usage and practices

- Install a pinned Transformers version with the framework extras it needs, then check the install with a pipeline call. [Source](https://huggingface.co/docs/transformers/installation)
- Load the checkpoint with an Auto model and its matching preprocessor through from\_pretrained\(\). Prepare inputs, then run generation or task inference. [Source](https://huggingface.co/docs/transformers/en/quicktour)
- Use AutoConfig, AutoModel and AutoTokenizer where they apply, so the checkpoint configuration picks the matching implementation. [Source](https://huggingface.co/docs/transformers/en/model_doc/auto)
- For reproducibility, load a model by commit hash, not a moving branch or tag. Cached commit files are then reused without rechecking the Hub. [Source](https://huggingface.co/docs/transformers/installation)
- Read the release notes before upgrading. v5.26.0 contains breaking changes to RotaryEmbedding parent names and Indexers. [Source](https://github.com/huggingface/transformers/releases/tag/v5.26.0)

### Additional evidence

- 2026-12-04: Qwen4 support exposes Qwen4ForCausalLM for text generation and Qwen4ForConditionalGeneration for image and video inputs. The example uses Qwen/Qwen4-27B. The same release adds Molmo3 for image and video grounding and WeatherNext 2 support for the 0.25-degree and 1-degree Mini checkpoints. Liquid Codec processes 24 kHz audio through 12 codebooks at 12.5 Hz. [Source](https://github.com/huggingface/transformers/releases/tag/v5.26.0)

### Superseded guidance (retained for history)

- 2026-12-04: Guidance and integrations that depend on the earlier RotaryEmbedding canonical parent names or the pre-refactor Indexer interfaces are obsolete. [Source](https://github.com/huggingface/transformers/releases/tag/v5.26.0)

### Limits and open questions

- The supplied display name reads release-v5-20-0, but the reviewed event URL and label say v5.26.0. The event evidence follows the reviewed release URL.
- No useful Simplified Chinese-language source was qualified.

<!-- Retained base: ee066b8f18764621b487e9175453e56423a07a3f; article blob: a562ec9022c779a6bfb98a346572607d752c77fd -->

<!-- live-update:7e1464bbf9881bc8039bf2c760f1b4ba9f9a60b34aa85828d04655e90cf41434 -->
## 2026-12-07 — Transformers v5.27.0 adds Cohere ASR v2 support

Transformers v5.27.0 adds Cohere ASR v2 support for the Cohere Transcribe 2.0 checkpoint. It covers long-audio processing and word-timestamp alignment. The release also fixes kernels, device maps and tensor parallelism.

### Usage and practices

- Create an isolated Python environment. Install the stable Transformers release with its PyTorch extra and pin the version, so deployments stay reproducible. [Source](https://huggingface.co/docs/transformers/main/en/installation)
- Load the checkpoint and its processor from the Hub. For Cohere Transcribe 2.0, use the processor and model support added by the Cohere ASR v2 integration. [Source](https://github.com/huggingface/transformers/pull/51833)
- Before moving an existing application to v5.27.0, apply the v5 migration guide. Retest the model-loading, generation, preprocessing and training paths your application uses. [Source](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)
- Read the model card for every checkpoint. Model-specific arguments, chat templates and minimum Transformers versions can differ. [Source](https://github.com/huggingface/transformers/blob/main/README.md?plain=1)
- Treat a v5 upgrade as a migration. Replace removed APIs and validate behavior, so nothing depends on deprecated v4 interfaces. [Source](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md)
- For Cohere ASR v2 word timestamps in Japanese or Chinese, check that every expected character appears in the timestamp chunks until the open byte-fallback issue is resolved. [Source](https://github.com/huggingface/transformers/issues/51851)

### What practitioners say

- One practitioner reports that Japanese and Chinese characters encoded through tokenizer byte fallback can be missing from Cohere ASR v2 word-timestamp output, although they appear in the transcript. (2026-12-08) [Source](https://github.com/huggingface/transformers/issues/51851)

### Additional evidence

- 2026-12-07: The merged implementation names `CohereLabs/cohere-transcribe-2.0` as the supported product checkpoint. It adds a Conformer encoder, a Transformer decoder, long-audio chunking in the processor, and CTC plus word-boundary timestamp alignment. The pull request merged with 131 checks passing. [Source](https://github.com/huggingface/transformers/pull/51833)

### Subsequent developments

- 2026-12-08: A practitioner reported that `CohereAsrV2Processor.align_word_timestamps` can omit byte-fallback characters from Japanese and Chinese timestamp chunks. The report affects a development build and is still open. If you need word timestamps for these languages, validate the output before relying on it. [Source](https://github.com/huggingface/transformers/issues/51851)

### Limits and open questions

- The open timestamp-alignment report was filed against `5.28.0.dev0`. Whether it affects the released 5.27.0 package is not established by the available evidence.


<!-- Retained base: 5953552d6f010c69e76c92d44ce0c533ebb2be06; article blob: 6ec381af95980081788ca2eef0ebaa1f92e0203a -->

<!-- live-update:058ee4f75b30dc1f79e4c6cdb7eefe5e81626687d4ab6c043985cbd00c4674af -->
## 2026-12-07 — Transformers v5.27.0 adds Cohere ASR v2 support

Transformers v5.27.0 adds Cohere ASR v2, also called Cohere Transcribe 2.0 in the integration work. It comes with model-specific long-audio chunking and timestamp alignment.

### Usage and practices

- Install a Transformers release that contains Cohere ASR v2. Load \`CohereLabs/cohere-transcribe-2.0\` with \`AutoProcessor\` and transcribe through the model-specific processor. [Source](https://github.com/huggingface/transformers/issues/51851)
- For word timestamps, request alignment logits during generation, then call \`align\_word\_timestamps\`. Check Japanese and Chinese results before publishing timestamps. [Source](https://github.com/huggingface/transformers/issues/51851)
- Do not assume the generic \`automatic-speech-recognition\` pipeline builds the required transcription prompt. Use the documented model-specific request flow. [Source](https://www.arex-research.com/articles/ea496dbe-29a5-456b-9a45-9bb89734cb35)
- Read the breaking-change list before upgrading. Flash Attention mask overlays now fail loudly instead of being ignored, and MoE and cache behavior changed. [Source](https://github.com/huggingface/transformers/releases/tag/v5.27.0)
- For CJK transcription with word timestamps, test representative audio and inspect the returned chunks. An unresolved report says byte-fallback characters go missing. [Source](https://github.com/huggingface/transformers/issues/51851)

### What practitioners say

- One practitioner reports that the new word-timestamp alignment can omit byte-fallback Japanese and Chinese characters. As a local workaround they propose merging byte pieces before CTC-label mapping. (2026-12-08) [Source](https://github.com/huggingface/transformers/issues/51851)

### Additional evidence

- 2026-12-07: The implementation entered the library through PR \#51833 under the name Cohere Transcribe 2.0. It adds a Conformer encoder, a Transformer decoder, processor-level long-audio chunking and word-timestamp alignment. The alignment combines a CTC timestamp head with a word-boundary head. [Source](https://github.com/huggingface/transformers/pull/51833)

### Subsequent developments

- 2026-12-08: An open issue reports that CohereAsrV2Processor word-timestamp alignment can omit Japanese or Chinese characters encoded through byte fallback. The report gives a local workaround, not an upstream fix. Validate CJK timestamps before relying on them. [Source](https://github.com/huggingface/transformers/issues/51851)

### Superseded guidance (retained for history)

- 2026-12-07: The old assumption that Flash Attention silently ignores mask overlays no longer holds. v5.27.0 raises an error for that incompatible combination. [Source](https://github.com/huggingface/transformers/releases/tag/v5.27.0)

### Limits and open questions

- The release label says release-v5-20-0, but the dated entry and all checked evidence concern v5.27.0. It looks like a label mismatch.
- The CJK timestamp issue was reported against main as 5.28.0.dev0, not a confirmed packaged v5.27.0 install. Whether it affects the release package is unverified.


<!-- Retained base: defc9b9e85b8735cd6173eb4f656f17d04de6a95; article blob: b80692c920faabab5ca9226c0246f62574f2cd16 -->

<!-- live-update:443b7c222d1032495594f7d2204f320564e4ca722ae3be3a30bcfceadf2af363 -->
## 2026-12-07 — Transformers v5.27.0 adds Cohere ASR v2 support

Transformers v5.27.0 adds Cohere ASR v2, in 2.15B and 0.45B Nano variants. The release also brings kernel updates, breaking changes and fixes.

### Usage and practices

- Create a virtual environment, install a supported PyTorch build, then install Transformers. Run the documented pipeline smoke test. [Source](https://huggingface.co/docs/transformers/en/installation)
- Create a pipeline for the task. Name a supported Hub model when the default model is not appropriate. [Source](https://huggingface.co/docs/transformers/en/main_classes/pipelines)
- Use a virtual environment and a released package for normal deployments. The documentation notes that source installs track the latest code and may not be stable. [Source](https://huggingface.co/docs/transformers/en/installation)
- Read the release's breaking changes before upgrading, particularly if you use Flash Attention, Granite Docling, or cache behavior the release affects. [Source](https://github.com/huggingface/transformers/releases/tag/v5.27.0)

### What practitioners say

- One practitioner reported that the full Cohere Transcribe 2 model worked well for medical dictation. Earlier ASR models had missed a drug name. Some specialized names still needed post-processing. (2026-12-07) [Source](https://www.reddit.com/r/LocalLLaMA/comments/1yf38ub/coherelabscoheretranscribe20_hugging_face/)

### Additional evidence

- 2026-12-07: Cohere ASR v2 is a Conformer encoder-decoder and the successor to Cohere ASR. It comes in 2.15B and 0.45B Nano variants. The release states support for 14 languages, optional language detection, verbatim or clean transcripts, long-audio chunking, and word-level timestamps at 10 ms or 80 ms resolution. [Source](https://github.com/huggingface/transformers/releases/tag/v5.27.0)

### Limits and open questions

- No first-party implementation documentation for the v5.27.0 Cohere ASR v2 integration was accessible, so we give no model-specific code or hardware requirements.


<!-- Retained base: 4b315e3f3744559579bee6a84329f2d935ee3776; article blob: 54aafe23b7d79cb7ab272ec8b2c54c1cd9265f9a -->
