---
title: "Happywan"
category: "projects"
date: 2026-12-07
tags: ["happywan", "happywan-model-release", "project"]
aliases: ["Happywan"]
---

# Happywan

HappyWan is Alibaba's video-generation model for creators and developers, with text-to-video, editing and extension through an API.

**Development line:** project:happywan · thread happywan-model-release  
**Last event:** 2026-12-07 · 5 dated since 2026-12-07 · **Researched:** 2026-12-08 · confidence: medium

## What it is

HappyWan is an All-in-One video-generation model for creators and developers. It works as an API option for controlled short-form production, if its regional endpoint requirements fit the deployment.

- Text-to-video
- Image-to-video guided by first and last frames
- Reference-guided generation
- Editing and extension of existing clips
- Input of text, images, video and audio
- Audio generated together with the video

Limit: up to 45 seconds, 1080P, 24 fps, and 70 reference inputs per request.

## Development line

- **2026-12-07 — Alibaba releases HappyWan video generation model.** Alibaba combined the Wan and HappyHorse teams to release HappyWan. It makes 1080p video with audio, takes up to 70 reference inputs and edits existing clips. It is available via API \(about $9 for 45 seconds at Full HD\) and on Higgsfield. The post reports blind-comparison wins over Seedance 2.5, Kling 4.0, and Wan 3.0. These are the author's claims.
- **2026-12-07 — Alibaba merges Wan and HappyHorse teams into HappyWan video generator.** Alibaba combined the Wan and HappyHorse teams into HappyWan. It makes clips up to 45 seconds at 1080p with native audio, and supports multi-reference input, video editing and extension, and a first/last-frame mode. The post cites per-second pricing. It also cites a first-place ranking in 90k blind comparisons on Higgsfield Arena under the codename Black Falcon.
- **2026-12-07 — Alibaba merges Wan and HappyHorse teams into HappyWan video generator.** Alibaba combined its Wan and HappyHorse teams into HappyWan. It makes clips up to 45 seconds at 1080p with native audio. It supports multi-reference input \(up to 70 references\), editing and scene extension, durations of 2-45 seconds and 7 aspect ratios. Pricing is listed at about $0.25 per second in 1080p and $0.13 per second in 720p. The model was earlier tested under the name Black Falcon on Higgsfield Arena, where it ranked first across 90 thousand blind comparisons.
- **2026-12-07 — HappyWan \(Wan 4.0\) released with 45-second video and 70 media references.** Alibaba's HappyWan \(Wan 4.0\) was built from the merged Wan and HappyHorse teams. It is available with 45-second generation, up to 70 media references per generation, bidirectional video extension, native audio and output up to 1080p. Per-second pricing is unchanged from Wan 3.0.
- **2026-12-07 — Alibaba merges Wan and HappyHorse into 45-second 1080p video generator.** Alibaba combined the Wan and HappyHorse teams into one video generation model. It makes videos up to 45 seconds at 1080p in one pass, with native audio, up to 70 reference inputs per request, clip editing and extension, and first/last-frame control. The post lists pricing of about $0.25 per second at 1080p and $0.13 at 720p. It says the model was tested under the codename Black Falcon in Higgsfield Arena, where it ranked first across 90 thousand blind comparisons.
- **2026-12-07 — other reporting on this date.**
  - The official API reference names two API models, \`happywan\` and \`happywan-prime\`. Prime is documented as faster, with the same capability as the standard model. The default output frame rate is 24 fps. (2026-12-07) — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
  - Alibaba Cloud’s model-selection guide lists both HappyWan tiers for text-to-video, first-frame or first-and-last-frame generation, reference-to-video, video editing, and video extension. The maximum is 45 seconds, with 480P, 720P, or 1080P output. (2026-12-07) — <https://docs.modelstudio.console.alibabacloud.com/zh/model-studio/video-generate-edit-model>
  - The official API splits the 70 references into 50 images, 10 videos, and 10 audio clips. It treats edit and extension as separate task types, not as ordinary prompt generation. (2026-12-07) — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
  - The documented API model name is \`happywan\`, not \`Wan 4.0\`. Alibaba Cloud lists \`wan3.0-video\` and \`wan3.0-video-prime\` separately, with a 30-second maximum. The available documentation therefore does not establish a formal version rename or replacement relationship. (2026-12-07) — <https://docs.modelstudio.console.alibabacloud.com/zh/model-studio/video-generate-edit-model>
  - The official API is asynchronous: callers create a task, then retrieve it. Result links and task IDs are kept for 24 hours, so download results promptly or move them to durable storage. (2026-12-07) — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
  - The page reports an Arena reading of 933 votes. It says Alibaba and Higgsfield had not officially confirmed that Black Falcon was HappyWan. (2026-12-08) — <https://modelbrief.app/zh/happywan/>
  - The page says “Wan 4.0” appears only in reseller wording, and Alibaba’s official pages use HappyWan. (2026-12-08) — <https://modelbrief.app/zh/happywan/>

## What changed

The \`happywan\` and \`happywan-prime\` API models now sit in Alibaba Cloud’s video-generation catalog next to the separately documented Wan 3.0 models, not under them. One model family covers generation, multimodal reference input, editing, and extension.

## How to use this

1. Choose \`happywan\` for the standard tier or \`happywan-prime\` for the faster tier. Then create a Model Studio workspace in the region where the model and endpoint will be used.
  — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
2. Set a Model Studio API key as \`DASHSCOPE\_API\_KEY\` and use that workspace’s regional \`maas.aliyuncs.com\` endpoint. A cross-region combination of model, endpoint and key fails.
  — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
3. Submit an asynchronous video-generation task with a prompt or media. Use \`auto\` for text or image generation, \`edit\` for editing, and \`extend\` only with a reference video.
  — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
4. Select the resolution, aspect ratio, duration, and audio setting. The documented maximum is 45 seconds. The reference cap is 50 images, 10 videos, and 10 audio clips.
  — <https://help.aliyun.com/en/model-studio/happywan-video-generation-api-reference>
5. Save the returned task ID and poll the task endpoint at a reasonable interval. Download the result before its 24-hour link window ends.
  — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>

## Best practices

- Treat generation as an asynchronous job. Save the task ID and poll, so you do not submit duplicate requests.
  — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
- Keep the model, endpoint URL, and API key in the same region. Cross-region combinations are documented to fail.
  — <https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference>
- Start with simple shots. Then add complex motion and more references, checking faces, lip sync, and text frame by frame. One practitioner reports instability with fast action and many references.
  — <https://weibo.com/2/detail/5373790842520695>

## What practitioners say

- One practitioner reports that simple shots are a safer start than fast, complex action or heavily referenced scenes. They recommend checking faces, lip sync, and captions by hand before calling an output finished. (2026-12-08)
  — <https://weibo.com/2/detail/5373790842520695>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The reviewed material calls the release a merger of Wan and HappyHorse. The official product and API pages reviewed here do not document a formal corporate-team merger or a formal successor relationship to Wan 3.0.
- No official source reviewed here backs the reported blind-comparison ranking, the benchmark wins, or the 90,000-comparison claim.
- No reproducible independent report was found on prompt settings, latency or reliability. The single community observation is anecdotal.
- The public HappyWan product page confirms a creation and editing interface. Its accessible text does not show the API’s full operational limits.

## Sources

| source | title | read |
|---|---|---|
| https://help.aliyun.com/en/model-studio/happywan-video-generation-api-reference | HappyWan - Video Generation API Reference | 2026-12-08 |
| https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference | HappyWan视频生成API参考-大模型服务平台百炼\(Model Studio\)-阿里云帮助中心 | 2026-12-08 |
| https://docs.modelstudio.console.alibabacloud.com/zh/model-studio/video-generate-edit-model | 视频生成与编辑 - Alibaba Cloud Model Studio | 2026-12-08 |
| https://www.happywan.cn/ | HappyWan - 万千想象，快乐发生 | 2026-12-08 |
| https://weibo.com/2/detail/5373790842520695 | 阿里HappyWan视频生成模型实测分析 功能与短板解析 | 2026-12-08 |
| https://modelbrief.app/zh/happywan/ | HappyWan 专题 | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:happywan, thread happywan-model-release, 5 dated events 2026-12-07 → 2026-12-07.
- **Practical note:** see the usage and practice sections above, with their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.

<!-- live-update:a94a1f2f5df05617a376709923b3fe274ca872b9f75a72061759adbadfad2919 -->
## 2026-12-09 — HappyWan enters Alibaba Cloud Model Studio for 45-second video jobs

Alibaba Cloud documentation describes HappyWan as a hosted video-generation model. It handles text, image and reference-driven video, with output up to 45 seconds.

## 2026-12-09 — HappyWan adds multimodal references to Alibaba's video API

Alibaba says HappyWan takes up to 70 image, video or audio references. It generates clips up to 45 seconds through its Model Studio service.

### Usage and practices

- Choose HappyWan in Model Studio. Keep the model, endpoint and API key in the same region. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)
- Submit an asynchronous video-generation request with a prompt, optional media references, a resolution, aspect ratio, duration and audio setting. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)
- Save the returned task ID. Query the regional task endpoint until the status is SUCCEEDED or FAILED. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)
- Download or transfer the video promptly, because the returned video URL and task ID are valid for 24 hours. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)
- Use a matching regional model, endpoint and API key. Cross-region calls fail. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)
- Poll about every 15 seconds, not in a tight loop. Video jobs take minutes, and the default task-query limit is 20 RPS. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)
- Check reference-media limits before you submit: at most 50 images, 10 videos and 10 audio files. Reference video and audio totals are each capped at 45 seconds. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-api-reference)

### What practitioners say

- One practitioner reports that the model is good value. The downsides they flag are slower generation and a visible fifth-frame stutter. (2026-12-10) [Source](https://www.reddit.com/r/accelerate/comments/1yhb6g8/happywan_previously_known_as_blackfalcon_is/)

### Additional evidence

- 2026-12-09: Alibaba Cloud documentation names the standard model `happywan`. It supports text-to-video, first-frame, last-frame, first-and-last-frame, reference-to-video and video extension, at 480P, 720P and 1080P output. [Source](https://help.aliyun.com/en/model-studio/happywan)
- 2026-12-09: Alibaba's release material says HappyWan accepts up to 70 image, video or audio reference inputs. It says the model is built on the Wan and HappyHorse video-model lines. [Source](https://www.alibabacloud.com/blog/alibabas-new-video-model-can-generate-up-to-50%25-longer-outputs_603855)

### Subsequent developments

- 2026-12-08: Alibaba Cloud publicly unveiled HappyWan. It positioned the model for short-form drama, advertising, e-commerce and social-media video workflows. [Source](https://www.alibabacloud.com/blog/alibabas-new-video-model-can-generate-up-to-50%25-longer-outputs_603855)

### Limits and open questions

- Alibaba's public documentation supports the API capabilities and limits. It does not independently establish the comparison claims about competing models, and it does not prove generation quality.
- No official weight download, repository or open-weight release was found in the sources reviewed.
- One practitioner observation is too little to settle a general verdict on reliability or quality.

<!-- Retained base: 11bb776b797398c9931ab11220b15ab469471330; article blob: 6917c7e8b9c0de7b224b35acd89244fcaa04e361 -->

<!-- live-update:30f5ed99bbf335eba723c4ef4822be144893c12cfd36112da7702979a3c4b53b -->
## 2026-12-10 — HappyWan launches with multimodal reference video generation

HappyWan is a managed video model that takes text, image, video and audio inputs. It covers reference-to-video, editing and extension.

## 2026-12-10 — HappyWan adds timestamp-based video editing

HappyWan can edit at chosen timestamps. It also generates video up to 45 seconds and accepts multimodal references.

### Usage and practices

- Pick `happywan` for text-to-video, image-to-video, reference-to-video, editing or extension. Pick `happywan-prime` for the same capabilities with faster completion. [Source](https://docs.qwencloud.com/developer-guides/getting-started/video-models)
- Send a prompt or a media array, set `reference_task_type`, then set resolution, ratio, duration and audio. Use `reference` for reference-to-video, `edit` for editing and `extend` for extension. [Source](https://docs.qwencloud.com/token-plan/best-practices/video-generation)
- Reference-to-video takes at most 50 images, 10 videos and 10 audio clips. In the prompt, call the assets Image, Video and Audio. [Source](https://docs.qwencloud.com/token-plan/best-practices/video-generation)
- The task is asynchronous: submit it, poll its task ID, and download the video right after `SUCCEEDED`. Returned video URLs expire. [Source](https://docs.qwencloud.com/token-plan/best-practices/video-generation)
- Start the prompt with the subject, setting and action. Then say what each reference should preserve, change or ignore. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-prompt-guide)
- Name references by number in the prompt and describe the exact element to inherit. This matters most for multi-subject or partial-reference work. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-prompt-guide)
- Use contiguous timestamp ranges for story beats. Keep 0.1-second timing for critical transitions. Do not put more action or dialogue in a segment than its duration can carry. [Source](https://help.aliyun.com/zh/model-studio/happywan-video-generation-prompt-guide)

### What practitioners say

- One practitioner reported cleaner motion consistency than Seedance in comparable shots. They valued the 45-second ceiling but were unsure about complex prompts. (2026-12-11) [Source](https://www.reddit.com/r/aivideos/comments/1yg0lqj/created_in_2_hours_with_happywan/)

### Additional evidence

- 2026-12-10: Release coverage says HappyWan is built from Wan and HappyHorse resources. It lists availability on the HappyWan site, Qwen AI Platform, QwenWork, Qwen App, LibTV and Flova. [Source](https://www.ithome.com/1/038/316.htm)
- 2026-12-10: The same coverage adds timestamp-based editing. A creator can target one shot or action and leave the rest of the material unchanged. [Source](https://www.ithome.com/1/038/316.htm)

### Subsequent developments

- 2026-12-08: HappyWan became publicly available through the listed HappyWan and Qwen channels. The report from that time gives a domestic API starting price of CNY 0.3 per second. [Source](https://www.ithome.com/1/038/316.htm)

### Superseded guidance (retained for history)

- 2026-12-10: The earlier 20-reference input limit is replaced by a stated limit of 70 references for HappyWan. [Source](https://x.com/HappyWanAI/status/2129968179116113926)

### Limits and open questions

- No model card, weights release or independent benchmark method was found. Treat the preference percentages in the release post as vendor-reported until the arena protocol and samples are available independently.
- The two 2026-12-10 entries point to the same public post. They look like one launch announcement covered twice.


<!-- Retained base: b14d87f22e32c547b6f9c0e7d6f968a1a65fcf40; article blob: dc7fb70b33a7407037aef44006a315b276d3394e -->

<!-- live-update:027a7f174ec8c68c6a95c17729e4e046308096554c4aa4465d05a0d46fd78300 -->
## 2026-12-11 — Alibaba Cloud documents HappyWan video model

HappyWan is an all-in-one video model from Alibaba Cloud. It covers generation, reference-led creation, editing of a selected range, and extension, with output up to 45 seconds at 1080P. Official documentation does not establish the Wan 4.0 label or the reported arena percentages.

### Usage and practices

- Choose `happywan` for the standard model. Choose a Prime variant when you need it to finish faster. [Source](https://docs.qwencloud.com/api-reference/video-generation/happywan-video/create-task)
- Submit an asynchronous request with at least a prompt or media. Refer to uploaded reference assets as `Image 1`, `Video 1` and `Audio 1`. [Source](https://docs.qwencloud.com/api-reference/video-generation/happywan-video/create-task)
- Set the task type: `auto` for text or image generation, `reference` for reference-led work, `edit` with adaptive ratio and duration `-1`, or `extend` with video input. Then select 480P, 720P, or 1080P and a duration from 2 to 45 seconds. [Source](https://docs.qwencloud.com/api-reference/video-generation/happywan-video/create-task)
- Write the prompt as subject, scene, and action. When you use assets, say what each one should retain, change, or ignore. [Source](https://docs.qwencloud.com/developer-guides/accuracy-tuning/happywan-prompt-guide)
- For multi-shot work, describe the shots in order. Give timing, camera, sound, and continuity of positions, facing, props, and lighting. [Source](https://docs.qwencloud.com/developer-guides/accuracy-tuning/happywan-prompt-guide)
- Use only the references you need. Name the exact person, object, or visual property to take from each asset, so the instructions do not conflict. [Source](https://docs.qwencloud.com/developer-guides/accuracy-tuning/happywan-prompt-guide)

### What practitioners say

- One practitioner reports a keep rate of roughly one in three for clips over 20 seconds. They recommend checking that a downstream pipeline has not converted the native 24 fps output to 30 fps before judging motion quality. (2026-12-10) [Source](https://www.reddit.com/r/SoraAi/comments/1yghd35/happy_wan_wan_40_does_45s_takes_now_which_means/)

### Additional evidence

- 2026-12-11: Alibaba Cloud's launch material describes HappyWan as a unified video model. It lists 45-second single-pass generation, up to 70 multimodal references, targeted editing, and multilingual audio support. It does not substantiate a fourth-generation Wan designation or the reported blind-arena percentages. [Source](https://www.youtube.com/watch?v=-WJvhER4bxs)
- 2026-12-11: The deployable standard model identifier is `happywan`. The API also lists `happywan-prime` and `happywan-prime-us` as faster variants with the same capabilities. API documentation limits reference input to 50 images, 10 videos, and 10 audio clips. [Source](https://docs.qwencloud.com/api-reference/video-generation/happywan-video/create-task)

### Limits and open questions

- The official material reviewed calls the model HappyWan and `happywan`. It does not call it the fourth generation of Wan or Wan 4.0.
- The official material reviewed does not support the reported 81% and 59% blind-arena preferences.
- Official pricing is per input/output second and resolution. The reviewed sources do not support a universal $9 per-generation price.

<!-- Retained base: 5bc5ed3d3dd86883d5a60d2217c5b8f4874052f2; article blob: 107e4a986989093d402580cd3465a305d58b57c8 -->
