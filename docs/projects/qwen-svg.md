---
title: "Qwen"
category: "projects"
date: 2026-12-10
tags: ["project", "qwen", "qwen-model-and-capability-releases", "qwen-svg", "qwen-video", "qwen_model_updates"]
aliases: ["Qwen", "Qwen3.5-122B-A10B-FP8"]
---

# Qwen

Qwen-SVG is a Qwen research release that writes images, animation, text and audio as one SVG file, for creators and developers.

**Development line:** project:qwen-svg · thread qwen-model-and-capability-releases  
**Last event:** 2026-12-10 · 6 dated since 2026-03-03 · **Researched:** 2026-12-10 · confidence: high

## What it is

Qwen-SVG is a Qwen research release for creators and developers who want an inspectable single-file web graphic instead of a raster or video export. It represents images, animation, multilingual text and audio as SVG and JavaScript-readable code. The public repository has documentation, examples and a technical report, but no runnable model. So it is useful for studying and editing the supplied SVG examples. It is not usable for a Qwen-SVG generation workflow today.

## Development line

- **2026-03-03 — Qwen3.5-122B-A10B-FP8 checkpoint reference.** On 2026-03-03 the Qwen development line linked the Hugging Face repository Qwen/Qwen3.5-122B-A10B-FP8. It is a dated reference to a separate Qwen checkpoint. The supplied evidence does not establish release notes, capabilities or licensing terms.
- **2026-06-30 — Qwen3-ASR-1.7B-hf checkpoint reference.** On 2026-06-30 the Qwen development line linked the Hugging Face repository Qwen/Qwen3-ASR-1.7B-hf. The ASR in the name points to speech recognition, so the Qwen line extends into that area. Nothing more is claimed from the link alone.
- **2026-12-10 — Qwen releases Qwen-SVG multimodal framework.** Qwen announced Qwen-SVG, a multimodal framework that generates images, video, text and audio through one interpretable SVG code representation. A CodeAudio module decodes the audio in the browser. The open GitHub repository and a technical report in PDF were published.
- **2026-12-10 — Qwen releases Qwen-SVG unified SVG-based multimodal framework.** Qwen announced Qwen-SVG, a multimodal framework that generates images, video, text and audio through a single interpretable SVG code representation. An open GitHub repository and a technical report were published.
- **2026-12-10 — Qwen-SVG introduced as single-file SVG generator.** Qwen-SVG was presented as a generator that puts images, text, animation and sound inside one readable SVG file. A JavaScript decoder assembles speech, effects and music in the browser without re-querying the model. The authors call it a first step and say SVG cannot yet capture the full complexity of the real world.
- **2026-12-10 — Qwen-SVG generates image, text, animation and sound in one SVG file.** Qwen-SVG is presented as a generator that puts images, text, animation and audio inside a single human-readable SVG file. The scene can be edited by hand and played in a browser without re-querying a model. The authors say SVG cannot yet capture real-world complexity and call this a first step. The project code is at github.com/QwenLM/Qwen-SVG.
- **2026-12-10 — other reporting on this date.**
  - The repository names the four representations behind the release. CodeImage uses paths and gradients. CodeVideo uses timed transforms or CSS keyframes. CodeLanguage uses text or vector paths. CodeAudio is rebuilt by a JavaScript decoder. (2026-12) — <https://github.com/QwenLM/Qwen-SVG>
  - The release materials include one audio example: 107 lines of code reconstruct 73,168 audio samples. The documented Mandarin sample uses 16 kHz audio, 64 ms windows and a 32 ms hop. (2026-12) — <https://github.com/QwenLM/Qwen-SVG>
  - The browser renders the scene and JavaScript decodes the audio. The supplied example may need a click when browser autoplay restrictions block sound. (2026-12) — <https://github.com/QwenLM/Qwen-SVG>
  - The public repository lists a technical report and English and Chinese READMEs. It does not list a downloadable checkpoint, inference package or hosted endpoint. (2026-12) — <https://github.com/QwenLM/Qwen-SVG>

## What changed

Qwen-SVG defines CodeImage, CodeVideo, CodeLanguage and CodeAudio as one code-based representation. The supplied examples open in a browser and can be edited at the level of an element, a keyframe or an audio coefficient. The stated limit is SVG expressiveness: the project says it cannot yet capture the full complexity of the real world.

## How to use this

1. Start with the supplied SVG examples: download one and open it in a browser. Click the scene if audio autoplay is blocked.
  — <https://github.com/QwenLM/Qwen-SVG>
2. Edit visual structure through paths, gradients and grouped elements. Edit typeset text through text elements. Edit motion through timed transforms or CSS keyframes.
  — <https://github.com/QwenLM/Qwen-SVG>
3. Treat CodeAudio as browser-decoded content. Its SVG coefficients are read by the included JavaScript, not played by native SVG audio.
  — <https://github.com/QwenLM/Qwen-SVG>

## Best practices

- Keep grouped visual elements, text elements and animation rules separate, so one part can change without regenerating the whole scene.
  — <https://github.com/QwenLM/Qwen-SVG>
- Test complex SVG output in the target browser first. Practitioners report that non-trivial SVG filters can be slow or fail in some browser engines.
  — <https://news.ycombinator.com/item?id=50837516>
- Do not build a production generation pipeline on Qwen-SVG until a runnable release and its access terms are published.
  — <https://github.com/QwenLM/Qwen-SVG>

## What practitioners say

- Several community commenters find the demos interesting but want a usable release before judging it. One comparison with another SVG project came up without a reproducible test. (2026-12-10)
  — <https://linux.do/t/topic/3337675?tl=en%EF%BC%8C%E7%81%B5%E6%84%9F%E4%B8%80%E9%97%AA%EF%BC%8C%E8%BF%98%E6%84%A3%E7%9D%80%E5%B9%B2%E5%98%9B%EF%BC%8C%E6%88%91%E6%90%9Ewindsurf%29>
- Hacker News commenters praise the code-based approach. Their concerns are the unspecified model size, no prompt-output pairs in the README, browser compatibility and audio quality. (2026-12-11)
  — <https://news.ycombinator.com/item?id=50837516>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No public checkpoint, inference code, API, model size, license or benchmark results were found in the primary repository materials that were reviewed.
- The official Qwen blog could not be accessed, so its publication time and any details unique to that page are unverified.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/QwenLM/Qwen-SVG | GitHub - QwenLM/Qwen-SVG | 2026-12-11 |
| https://github.com/QwenLM/Qwen-SVG/blob/main/README.zh-CN.md | Qwen-SVG/README.zh-CN.md at main · QwenLM/Qwen-SVG · GitHub | 2026-12-11 |
| https://news.ycombinator.com/item?id=50837516 | Qwen-SVG \| Hacker News | 2026-12-11 |
| https://linux.do/t/topic/3337675?tl=en%EF%BC%8C%E7%81%B5%E6%84%9F%E4%B8%80%E9%97%AA%EF%BC%8C%E8%BF%98%E6%84%A3%E7%9D%80%E5%B9%B2%E5%98%9B%EF%BC%8C%E6%88%91%E6%90%9Ewindsurf%29 | Qwen SVG：首次尝试以纯代码形式统一视觉、语言和音频生成 - 前沿快讯 - LINUX DO | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:qwen-svg, thread qwen-model-and-capability-releases, 6 dated events 2026-03-03 → 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:30a9046aa1cd3d620e549f8f13517a541a320fcf902850348c6a367eb58d78b8 -->
## 2026-12-11 — Qwen-SVG technical report defines multimodal output as code

Qwen-SVG treats image, video, multilingual text and audio generation as one code-generation problem. Its CodeAudio representation is reconstructed by JavaScript.

## 2026-12-11 — Qwen-SVG project publishes examples and a technical report

Qwen-SVG documents nine multimodal generation tasks and provides example SVG sources. The public repository does not yet provide a runnable model package.

## 2026-12-11 — Qwen-SVG shows editable visual, text, motion, and audio documents

Qwen-SVG writes visual elements, animation, text and audio as SVG-oriented code. That is why the published examples can be rendered and edited. Public model access is not available in the reviewed materials.

### Usage and practices

- Download one of the example SVG sources from the project README and open it in a browser to render it. [Source](https://github.com/QwenLM/Qwen-SVG/blob/main/README.md)
- For an audiovisual example, click the rendered scene if the browser blocks audio autoplay. [Source](https://github.com/QwenLM/Qwen-SVG/blob/main/README.md)
- Edit the text, paths, gradients, transforms or animation keyframes as ordinary source code. Reload the file in the browser to see the result. [Source](https://github.com/QwenLM/Qwen-SVG/blob/main/README.md)

### Additional evidence

- 2026-12-11: The technical report names executable code as the shared representation. It lists CodeLanguage, CodeImage, CodeVideo and MDCT-based CodeAudio. A JavaScript renderer rebuilds the audio from code parameters. [Source](https://arxiv.org/abs/2612.15631)
- 2026-12-11: The public release includes example SVG sources that open in a browser, among them an audiovisual scene. The repository tree seen today holds the report and README files, not a runnable model package. [Source](https://github.com/QwenLM/Qwen-SVG)
- 2026-12-11: The available first-party material supports calling Qwen-SVG a research and sample-source release. It is not a generally available generative service. The README itself calls SVG's expressive limits an initial exploration. [Source](https://github.com/QwenLM/Qwen-SVG/blob/main/README.md)

### Subsequent developments

- 2026-12-09: The Qwen-SVG technical report was submitted to arXiv. It defines unified vision-language-audio generation as a code-generation problem across nine tasks. [Source](https://arxiv.org/abs/2612.15631)

### Limits and open questions

- The first-party materials examined show no public model weights, inference code, API documentation, license, parameter count, training-data description or independently reproducible benchmark result.
- The public materials show and describe Qwen-SVG outputs. They give too little implementation detail to say how anyone could run the model itself.


<!-- Retained base: 775dda41cbbfb76554c5f70aa53691fbee0adb00; article blob: 2d2bda8b6d9831dde4868f06192c312e6cced6ab -->
