---
title: MiniMax H3
category: projects
date: 2026-07-31
tags: [minimax, minimax-h3, project]
aliases: ["MiniMax H3"]
---

# MiniMax H3

**Development line:** `project:minimax-h3` · thread `minimax-h3`  
**Last event:** 2026-07-31 · 1 dated since 2026-07-31 · **Researched:** 2026-09-04 · confidence: high

## What it is

MiniMax H3 is a 33B open-weight audiovisual video base model for creators and developers choosing local 768p generation or an API-backed 2K workflow.

- Inputs: text, first/last frames, or image, video, and audio references.
- Output: synchronized video with native stereo audio; FL2VA covers text/keyframe work and Ref2VA covers multimodal reference work.
- Limit: 4–15 seconds; Context-IR and H3-Regenerate-2K remain hosted in the official full-2K workflow.

## Development line

- **2026-07-31 — MiniMax publishes an official MiniMax H3 blog entry.** MiniMax launched H3 with multimodal context and native-stereo video up to 2K/15 seconds; weights were promised for a later release.

## What changed

- 2026-07-31: MiniMax launched H3 with multimodal context and native-stereo video up to 2K/15 seconds; weights were promised for a later release.
- 2026-08-03: MiniMax opened H3 Base weights, with FL2VA and Ref2VA checkpoints while Context-IR and 2K regeneration stayed in the hosted pipeline.
- 2026-08-10: A linked AMA clarified prompt/workflow guidance and future local-release plans; it was not a new versioned model release.
- 2026-08-27: fal released H3 Max, a post-trained MiniMax H3 derivative offered through fal.

## How to use this

From 2026-07-31, start with the official MiniMax H3 page to evaluate the project. Do not infer features or deployment readiness from early materials alone.

1. For the hosted path, create an API key and POST an application/json request with Bearer authentication to the H3 video-generation endpoint.
  — <https://platform.minimax.io/docs/api-reference/video-generation-v2-create>
2. Choose MiniMax-H3, include one non-empty text item, then add either first/last frames or reference image, video, and audio inputs; the two input modes cannot be mixed in one request.
  — <https://platform.minimax.io/docs/api-reference/video-generation-v2-create>
3. Set H3 resolution to 768P or 2K and duration from 4 to 15 seconds, then poll the task or register a callback for queued, running, succeeded, failed, or cancelled states.
  — <https://platform.minimax.io/docs/api-reference/video-generation-v2-create>
4. For local 768p, download FL2VA for text/first-last-frame work or Ref2VA for multimodal reference work, then serve the matching H3-Base checkpoint with a supported framework.
  — <https://www.minimax.io/news/minimax-h3-open-source>
5. For a hosted post-trained derivative instead of the open Base, use fal's H3 Max through its Playground or API.
  — <https://blog.fal.ai/introducing-h3-max-by-fal/>

## Best practices

- Use Context-IR as a planning/preprocessing stage, or reproduce its structure from the provider prompt guidance, before sending work to H3 Base.
  — <https://www.minimax.io/news/minimax-h3-open-source>
- For first/last-frame work, follow the Base guide's frame-alignment instruction and describe a continuous path to the final frame; keep later shot cut times strictly increasing.
  — <https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md>
- For full reference, define each Subject, Picture, Video, and Audio label once and preserve its meaning; state whether audio is copied or only referenced.
  — <https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md>
- Treat local H3 Base output as 768p; use the declared full 2K workflow instead of assuming Context-IR or H3-Regenerate-2K ships with the weights.
  — <https://www.minimax.io/news/minimax-h3-open-source>
- Review the Community License before commercial or hosted deployment: it excludes several territories and requires separate authorization above US$20 million annual revenue.
  — <https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE>

## Superseded by this

- 2026-08-03: the 2026-07-31 state in which MiniMax H3 weights were only planned for release in the coming days.

## Still unknown

- Whether MiniMax-H3-Max on the MiniMax API and H3 Max on fal share the same checkpoint.
- Whether MiniMax released H3-Context-IR, H3-Regenerate-2K, or their sparse-attention implementation for local use.
- Minimum GPU or VRAM requirements for local serving; the SGLang command is an example with four GPUs, not a minimum specification.

## Sources

| source | title | read |
|---|---|---|
| https://www.minimax.io/blog/minimax-h3 | MiniMax H3: An Open Model Breaking the Boundaries Between Tasks and Modalities - MiniMax Research | MiniMax | 2026-09-04 |
| https://www.minimax.io/news/minimax-h3-open-source | Open General Intelligence: MiniMax H3 Is Now Open Source - MiniMax News | MiniMax | 2026-09-04 |
| https://www.reddit.com/r/StableDiffusion/comments/1vh9rtw/ama_minimax_h3_team_ask_us_anything_about_our/ | AMA: MiniMax H3 Team — Ask us anything about our open video generation model, training, and future plans : r/StableDiffusion | 2026-09-04 |
| https://platform.minimax.io/docs/api-reference/video-generation-v2-create | Create Video Generation Task - MiniMax API Docs | 2026-09-04 |
| https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md | docs/VIDEO_PROMPT_WRITING_GUIDE_base_en.md · MiniMaxAI/MiniMax-H3 at main | 2026-09-04 |
| https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md | docs/VIDEO_PROMPT_WRITING_GUIDE_ref_en.md · MiniMaxAI/MiniMax-H3 at main | 2026-09-04 |
| https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE | LICENSE · MiniMaxAI/MiniMax-H3 at main | 2026-09-04 |
| https://blog.fal.ai/introducing-h3-max-by-fal/ | Introducing H3 Max by fal | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `project:minimax-h3`, thread `minimax-h3`, 1 dated events 2026-07-31 → 2026-07-31.
- **Practical note:** From 2026-07-31, start with the official MiniMax H3 page to evaluate the project. Do not infer features or deployment readiness from early materials alone.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:d336eed43fa2789e79635be365c8a2a0bb09b0d8651d55809dfa1659a5457423 -->
## 2026-09-05 — MiniMax H3 Semantic Bridge adds an adapter for H3's FL2VA text path

MiniMax H3 Semantic Bridge is a ComfyUI conditioning adapter for the standard MiniMax H3 FL2VA text-conditioned workflow. It is a community project, not an official MiniMax or SenseNova release. Ref2VA support was not released because author tests degraded singing and lip-sync.

### Usage and practices

- Install the released custom-node archive under ComfyUI/custom_nodes/. Place MiniMaxH3_SemanticBridge_v1.safetensors under ComfyUI/models/semantic_bridge/, restart ComfyUI, and start from the supplied workflow reference. [Source](https://huggingface.co/speach1sdef178/MiniMax-H3-Semantic-Bridge/blob/8c2d9b0edb844d6002864a9addd61458dbe81c22/README.md)
- Use v1 only with the standard MiniMax H3 FL2VA/text-conditioned route. Do not put it into Ref2VA or another reference-conditioned workflow. [Source](https://huggingface.co/speach1sdef178/MiniMax-H3-Semantic-Bridge/blob/8c2d9b0edb844d6002864a9addd61458dbe81c22/README.md)
- Begin at alpha 0.10 with per-token magnitude matching. Compare native H3 and bridge-enabled output using the same prompt, seed, and generation settings. Treat the published alpha 0.15 comparisons as examples rather than a universal preset. [Source](https://huggingface.co/speach1sdef178/MiniMax-H3-Semantic-Bridge/blob/8c2d9b0edb844d6002864a9addd61458dbe81c22/README.md)
- Keep the author's representation-space cosine measurements separate from video-quality claims. The release says they measure agreement with a teacher-derived representation, not perceptual quality or universal prompt-adherence improvement. [Source](https://huggingface.co/speach1sdef178/MiniMax-H3-Semantic-Bridge/blob/8c2d9b0edb844d6002864a9addd61458dbe81c22/README.md)

### Additional evidence

- 2026-09-05: The public repository is speach1sdef178/MiniMax-H3-Semantic-Bridge at revision 8c2d9b0edb844d6002864a9addd61458dbe81c22. Public files include the v1 adapter, custom-node archive, workflow examples, checksums, README, research material, NOTICE, and licenses. This is a community project, not an official MiniMax or SenseNova release. [Source](https://huggingface.co/speach1sdef178/MiniMax-H3-Semantic-Bridge/tree/8c2d9b0edb844d6002864a9addd61458dbe81c22)
- 2026-09-05: The author reports that v1 belongs only on the standard MiniMax H3 FL2VA/text-conditioned route. Ref2VA/reference-audio experiments degraded singing and lip-sync, so no Ref2VA node was released. Alpha 0.10 is the author's starting point. The alpha 0.15 A/B examples are qualitative illustrations, not proof of general gains. [Source](https://www.reddit.com/r/StableDiffusion/comments/1w7wtco/i_tried_transferring_semantic_representations/)

### Limits and open questions

- No independent reproduction, standardized human-preference benchmark, or separate third-party performance validation was found for this exact adapter as of 2026-09-05.
- The 5-6M parameter count, representation metrics, training split, and compatibility claims are author-published release claims, not independently audited here.
- Chinese queries found no exact zh-CN announcement, tutorial, or independent reproduction for MiniMax H3 Semantic Bridge. The examined MiniMaxH3 CondBridge Qwen3.5-4B result is a different project and must not be merged into this event.
- We did not download or run the package. Runtime compatibility, artifact integrity beyond the named revision, license interpretation, and practical video gains remain unverified.

<!-- Retained base: 10a35259638c923851e915e3b979bbd355ddaf2b; article blob: 3d4f380ad8d34d47f874ef8a5bfdcd7a04126e47 -->

<!-- live-update:71f37afc1afa7b9771cd1a16db8d14948463f58af1f1b5584133448d4f1ef68b -->
## 2026-11-18 — MiniMax H3 community tools add face-swap, sampling, and node optimizations

Community releases for MiniMax H3 add a four-stage ComfyUI face-swap pipeline, Spectrum v0.2.30 integration, DenoMix tiled-sampler workflows and FastDerope rotary embedding patches.

### Usage and practices

- Clone the four-stage face-swap pipeline and install it as a custom node in the ComfyUI custom\_nodes directory. [Source](https://github.com/neohh/minimax-h3-faceswap-pipeline)
- Install ComfyUI-Spectrum-MiniMax-H3 to get the spectrum schedule nodes and calibrate the attention layers. [Source](https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3)
- Load the DenoMix tiled-sampler workflow and checkpoints for high-resolution latent upscaling. [Source](https://hf.co/Deno2026/MiniMax-H3-DenoMix)
- Apply the FastDerope node patch to the rotary positional embedding layer. It speeds up attention processing during frame generation. [Source](https://github.com/tazmannner/ComfyUI-H3-FastDerope)
- Run subject tracking and facial mask generation as a first pass, before the latent composite replacement, so the boundary stays stable. [Source](https://github.com/neohh/minimax-h3-faceswap-pipeline)
- In DenoMix, keep the overlap margins between tiles consistent on high-resolution video frames, so tile boundaries do not show breaks. [Source](https://hf.co/Deno2026/MiniMax-H3-DenoMix)
- In FastDerope, check that the rotary embedding dimension parameters match the exact MiniMax H3 model variant, so attention does not diverge. [Source](https://github.com/tazmannner/ComfyUI-H3-FastDerope)

### Additional evidence

- 2026-11-18: The four-stage face-swap repository splits replacement into segmentation masking, reference feature extraction, latent blending and composite post-refinement. [Source](https://github.com/neohh/minimax-h3-faceswap-pipeline)
- 2026-11-18: ComfyUI-Spectrum-MiniMax-H3 v0.2.30 adds adaptive noise scheduling and parameter sweeping, calibrated for MiniMax H3 attention maps. [Source](https://github.com/xmarre/ComfyUI-Spectrum-MiniMax-H3)
- 2026-11-18: The DenoMix release ships tiled-sampler workflows built to remove seam artifacts in high-resolution latent diffusion passes. [Source](https://hf.co/Deno2026/MiniMax-H3-DenoMix)
- 2026-11-18: The ComfyUI-H3-FastDerope node patches rotary positional embeddings to speed up inference and fix sequence distortion at extended frame counts. [Source](https://github.com/tazmannner/ComfyUI-H3-FastDerope)

### Superseded guidance (retained for history)

- 2026-11-18: Unpatched rotary embedding implementations and un-tiled latent sampling, which caused frame seams and positional drift in long sequences. [Source](https://github.com/tazmannner/ComfyUI-H3-FastDerope)

### Limits and open questions

- Benchmarks for the Turbo multi-GPU execution and the audio retake studio could not be verified from the primary repository documentation.
- Direct links to community discussions on Reddit and forums could not be verified.

<!-- Retained base: 2b6b5eee14d533d859230f73d69fabb93305e572; article blob: c1148c23f3104a2f6a1590eda5a318d2fd4c8c8b -->

<!-- live-update:4946e4366fd8dc73bb2e2865c7f67c91751e9bd6735b3f9a57834850637995ac -->
## 2026-11-21 — MiniMax-H3 ref2va pruned INT8 checkpoint released

Comfy-Org published the pruned INT8 convrot ref2va diffusion model for MiniMax-H3. It generates synchronized video and stereo audio.

### Usage and practices

- Download minimax\_h3\_ref2va\_pruned\_int8\_convrot.safetensors from the Comfy-Org/MiniMax-H3 repository into the ComfyUI models/diffusion\_models directory. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors)
- Put the MiniMax-H3 text encoder and the dual video and audio VAE checkpoints into their own ComfyUI model directories. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3)
- In ComfyUI, import the reference-to-video workflow JSON, connect the ref2va diffusion loader node, set the sampler steps and resolution, then queue the generation. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3)
- Use the pruned INT8 convrot variant to keep the diffusion model's memory footprint workable on consumer GPUs. The audio stays synchronized. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors)
- Map both the video VAE node and the stereo audio VAE node in the ComfyUI pipeline, so the output does not come out silent or corrupted. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3)

### Additional evidence

- 2026-11-21: The Comfy-Org MiniMax-H3 repository holds the exact ref2va checkpoint, minimax\_h3\_ref2va\_pruned\_int8\_convrot.safetensors, under diffusion\_models. It uses pruned INT8 convolution-rotation quantization and is packaged for synchronized reference-to-video-audio generation. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors)

### Superseded guidance (retained for history)

- 2026-11-21: Direct reference-to-video generation needed full-precision weights until the pruned INT8 convolution-rotation checkpoints became available. [Source](https://huggingface.co/Comfy-Org/MiniMax-H3/blob/main/diffusion_models/minimax_h3_ref2va_pruned_int8_convrot.safetensors)

### Limits and open questions

- The upstream primary training repository and the complete training logs from MiniMax/Hailuo remain proprietary. Open weights and quantization wrappers are mainly maintained and repackaged by Comfy-Org and community repositories on Hugging Face.


<!-- Retained base: 220fcf56fb877799e9f79a6a0605e627689377dc; article blob: 788ff9bfb1a78451e5b5c9ba0f2b627eb87d5e88 -->

<!-- live-update:3221052fd034d0fed1ce1e1620d2429d56bb36055e5fe2efbf4c1ddc97a5541d -->
## 2026-11-30 — MiniMax H3 gains an ncnn/Vulkan local implementation

The h3-ncnn-vulkan implementation provides local video and stereo-audio generation from text, keyframes, and multimodal references.

### Usage and practices

- Download the platform package or build it from source. Place the executable where the package root can invoke it. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Download the converted h3 model directory. Pass it with -m models/h3 when the default model location is not used. [Source](https://huggingface.co/nihui-szyl/h3-ncnn)
- Confirm that the GPU and driver support Vulkan. Reserve disk space for the weights and streamed-weight scratch space. Estimate RAM and VRAM for the intended output before generating. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Run a text workflow with a prompt, dimensions, frame count, and output path. Add keyframes or reference media only for the matching workflow. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Start with the smaller text-to-video model subset. Download the complete folder only if needed, and add FL2VA or Ref2VA files only for those workflows. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Use --estimate-memory with explicit RAM and VRAM budgets before a large render. Set H3\_WEIGHT\_TMPDIR to a disk-backed location with tens of GiB free when paging weights. [Source](https://github.com/nihui/h3-ncnn-vulkan)
- Keep the modulation bank aligned with the selected workflow and reference modalities. Use a current executable to load the converted weight package. [Source](https://huggingface.co/nihui-szyl/h3-ncnn)

### What changed

- 2026-11-30: The implementation is named h3-ncnn-vulkan. It supports text-to-video-and-audio, first/last-frame-to-video-and-audio, and multimodal-reference workflows. It implements MiniMax H3 rather than introducing a new MiniMax base model. [Source](https://github.com/nihui/h3-ncnn-vulkan)

### Limits and open questions

- The repository was still changing after the event. Its current README therefore cannot prove that every currently documented feature existed on 2026-11-30.
- The 5 GB VRAM and 128 GB disk figures from the event summary were not corroborated by the current implementation documentation. The repository instead makes resource needs output-dependent and lists about 128 GB for one current text-to-video download set.
- No dated public source was found that independently establishes the exact original release timestamp or an historical repository snapshot for the event.


<!-- Retained base: 6b07645ab3138ca006667bb301ec514e06dc28b7; article blob: dbe78e9f8c8b9ec1a4dd811d8f3f0b2dc5f1126e -->

<!-- live-update:765bac3541a72310615790352b8a0a1542ba9f194a0aeb8664e8014cff97cfb0 -->
## 2026-12-04 — MiniMax-H3 tests repository adds pi-H3 adapter files

The pi-H3 adapters for MiniMax H3 come in two-step and four-step workflows. Both take text, first-frame and last-frame conditioning.

### Usage and practices

- Install LakonLab and load the compatible pruned MiniMax H3 pipeline. Then load the pi-H3 adapter subfolder that matches the two- or four-step workflow. [Source](https://huggingface.co/Lakonik/pi-H3)
- Write a detailed multimodal prompt. Add an image or last\_image input when you need first- or last-frame conditioning. [Source](https://huggingface.co/Lakonik/pi-H3)
- In ComfyUI, use the maintained ComfyUI-piFlow workflows. Choose the INT8 ConvRot adapter only there. [Source](https://huggingface.co/Lakonik/pi-H3)
- Prefer the DWD adapters. The publisher recommends them, and the INT8 ConvRot files work only in ComfyUI. [Source](https://huggingface.co/Lakonik/pi-H3)
- For pi-H3 1.5, use detailed prompts in the MiniMax H3 format. Short or loosely structured prompts can perform worse than they did on pi-H3 1.0. [Source](https://huggingface.co/Lakonik/pi-H3)
- If ComfyUI nodes fail to load, update ComfyUI-piFlow from its maintained repository first. Try local workarounds only after that. [Source](https://huggingface.co/Lakonik/pi-H3/discussions/2)

### What practitioners say

- Users reported that ComfyUI custom nodes failed to load. They then reported that updating the maintained ComfyUI-piFlow repository fixed it. (2026-12-01) [Source](https://huggingface.co/Lakonik/pi-H3/discussions/2)
- One user reported that Ref2VA worked with the DWD workflow. Stacking LoRAs did not work in that setup. (2026-12-04) [Source](https://huggingface.co/Lakonik/pi-H3/discussions/5)

### Additional evidence

- 2026-12-04: The added pi-H3 family is a set of adapters for MiniMax H3 with two- and four-step variants. DWD variants output video pixels without the final VAE decode. Non-DWD variants use the native H3 VAE. The documented adapters support text, first-frame and last-frame conditioning. [Source](https://huggingface.co/Lakonik/pi-H3)

### Limits and open questions

- The public experiments repository directory would not render, so its exact file list and commit metadata could not be independently confirmed.
- The repository addition is dated. No separately dated first-party release note ties the upload to the upstream pi-H3 release version.
- The current model card documents pi-H3 1.5 but gives no precise publication date for the 1.5 update.

<!-- Retained base: 6ebb39380b0e58d05edafb9de6b6e5d3e9566a8e; article blob: 1977b38ca09fe7aca0e8ed56a385197776dfb46c -->

<!-- live-update:64e325b4ebd055424b8a393be16ff9dcb61997c8772298224efa5f10541c21de -->
## 2026-12-07 — CodecOPSD LoRA integration released for MiniMax-H3 Ref2VA

CodecOPSD adds reference-token pruning and a companion LoRA workflow for MiniMax-H3 Ref2VA in ComfyUI. It uses two custom nodes, so loading the LoRA alone does not reproduce the documented workflow.

### Usage and practices

- Clone CodecOPSD and copy its comfyui folder into ComfyUI/custom\_nodes/ComfyUI-CodecOPSD. Install the folder requirements with ComfyUI's Python, then restart ComfyUI. [Source](https://github.com/Kiteretsu77/CodecOPSD/blob/main/comfyui/README_H3_Ref2VA.md)
- Put the listed MiniMax-H3 Ref2VA base files, the Pika H3 Flex LoRA and codecopsd\_minimax\_h3\_ref2va.safetensors in the ComfyUI model folders that the integration guide names. [Source](https://github.com/Kiteretsu77/CodecOPSD/blob/main/comfyui/README_H3_Ref2VA.md)
- Load a supplied Ref2VA workflow and keep both CodecOPSD nodes in the model path. The reference-to-video node does the pruning. The CodecOPSD LoRA node adapts the model to the retained tokens. [Source](https://github.com/Kiteretsu77/CodecOPSD/blob/main/comfyui/README_H3_Ref2VA.md)
- Start with the supplied defaults. A 70% priority drop is described as the most stable setting for ordinary RGB reference video. Lower the drop for strong camera motion or busy scenes. [Source](https://github.com/Kiteretsu77/CodecOPSD)
- Do not install the full CodecOPSD repository into ComfyUI, because it pins its own PyTorch. Install only the ComfyUI-node requirements, using ComfyUI's Python. [Source](https://github.com/Kiteretsu77/CodecOPSD/blob/main/comfyui/README_H3_Ref2VA.md)
- Compare against the baseline on the same GPU, references, resolution, frame count, sampler and seed. The published accelerated configurations combine pruning with other optimizations, so a different setup skews the result. [Source](https://github.com/Kiteretsu77/CodecOPSD)

### What practitioners say

- One practitioner found large speed gains with motion-video references on a 12 GB RTX 5070, and little or no gain with photo-only references. One tested output also missed a requested action. The creator advised reading the result by reference type, not as a universal speedup. (2026-12-05) [Source](https://www.youtube.com/watch?v=rCKSvvPOYDs)

### Additional evidence

- 2026-12-07: The MiniMax-H3 Ref2VA implementation needs two companion ComfyUI nodes. One does reference encoding and codec pruning. The other applies the CodecOPSD LoRA to reference rows and removes pruned tokens before the DiT. It is therefore not equivalent to loading the LoRA alone. [Source](https://github.com/Kiteretsu77/CodecOPSD/blob/main/comfyui/README_H3_Ref2VA.md)

### Subsequent developments

- 2026-11-22: CodecOPSD released inference and training code for MiniMax-H3 Ref2VA and MiniMax-H3-Image, including one-command inference and Gradio demos. [Source](https://github.com/Kiteretsu77/CodecOPSD)
- 2026-11-23: The CodecOPSD research paper was submitted to arXiv. It defines codec-based condition-token pruning and on-policy self-distillation for a DiT adapter. [Source](https://arxiv.org/abs/2611.31184)
- 2026-11-24: CodecOPSD-H3-Ref2VA weights were released on Hugging Face for MiniMax-H3 reference-to-video generation. [Source](https://github.com/Kiteretsu77/CodecOPSD)
- 2026-11-27: CodecOPSD-H3-Image weights were released for the separate MiniMax-H3-Image reference-to-image workflow. [Source](https://github.com/Kiteretsu77/CodecOPSD)
- 2026-12-02: Native ComfyUI support for MiniMax-H3 Ref2VA was added, with example workflows and two custom nodes. [Source](https://github.com/Kiteretsu77/CodecOPSD)
- 2026-12-08: Native ComfyUI support for MiniMax-H3-Image was added, with Standard and Extra Accelerated workflows. [Source](https://github.com/Kiteretsu77/CodecOPSD)

### Superseded guidance (retained for history)

- 2026-12-02: The old advice to treat CodecOPSD as a conventional LoRA, loaded without reference-token pruning, no longer applies to the native Ref2VA ComfyUI integration. [Source](https://github.com/Kiteretsu77/CodecOPSD/blob/main/comfyui/README_H3_Ref2VA.md)

### Limits and open questions

- The repository URL for the 2026-12-07 release could not be opened in a public browser during research. The exact converted-checkpoint filename and revision history are therefore unconfirmed.
- Published speed figures are author-reported. They depend on reference count, reference type, resolution, frame count, hardware and additional acceleration settings.
- The public evidence does not establish that the converted community artifact and the upstream HikariDawn checkpoint are byte-identical.

<!-- Retained base: 10e83d62d6634640186c27a278638897546b1250; article blob: 57d1d694ec01203b72ca5d75c61c200e20969f8a -->

<!-- live-update:f1a7b50e8354743ec54313b3c79470e43cdc6724aee8d9119eb2005dfb3d3467 -->
## 2026-09-06 — MiniMax H3 update pending public verification

A reported LoRA and pipeline update came with no public details. It could not be independently tied to a specific MiniMax H3 release.

## 2026-09-06 — MiniMax H3 update pending public verification

A reported LoRA and pipeline update came with no public details. It could not be independently tied to a specific MiniMax H3 release.

## 2026-09-06 — MiniMax H3 community workflow components documented

Third-party pages describe a panoramic LoRA, flow-aligned regeneration, continuity tooling and a general ComfyUI prompt builder. None of them is documented as an official MiniMax release.

## 2026-09-06 — MiniMax H3 community RefMod guide documented

A community guide covers installing a ComfyUI custom node and placing RefMod files. It gives no independently verified training-time or generation-performance results.

### Usage and practices

- Choose FL2VA for text or optional first/last-frame generation. Choose Ref2VA when the job needs image, video or audio references. [Source](https://github.com/MiniMax-AI/MiniMax-H3)
- Download only the checkpoint family the chosen runtime needs. Then deploy it with a supported framework: SGLang, vLLM, diffusers or ComfyUI. [Source](https://github.com/MiniMax-AI/MiniMax-H3)
- Start with the official reproducible 768p T2VA, FL2VA or Ref2VA cases. Change prompts, references or community extensions only after that. [Source](https://huggingface.co/MiniMaxAI/MiniMax-H3)
- For panoramic experiments, use the community LoRA only with its documented FL2VA baseline. Package the resulting 21:9 frame as equirectangular media when the player requires it. [Source](https://huggingface.co/shamanic/minimax-h3-equi360-lora)
- Use the checkpoint for the task, FL2VA or Ref2VA, and do not download both families without need. [Source](https://github.com/MiniMax-AI/MiniMax-H3)
- Use H3-Context-IR or follow the prompt guidance before generation. The official release calls Context-IR important for complex multimodal inputs. [Source](https://www.minimax.cn/news/minimax-h3-open-source)
- Validate a stock workflow before adding acceleration or repair components. Community reports describe motion stutter that depends on the model variant and the camera movement. [Source](https://www.reddit.com/r/comfyui/comments/1ydyncd/the_minimax_stutter_issue_and_some_fixes/)

### What practitioners say

- One ComfyUI practitioner reports stutter during certain combined camera and subject motions. They found a workaround for FL2VA and had not found an equivalent fix for Ref2VA. (2026-12-06) [Source](https://www.reddit.com/r/comfyui/comments/1ydyncd/the_minimax_stutter_issue_and_some_fixes/)

### Additional evidence

- 2026-09-06: The equirectangular LoRA page specifies H3 FL2VA, LoRA strength 1.0, 21:9 at 768P for five seconds, and prompt expansion disabled. So the reported 360-degree support is a tested community configuration, not a general H3 capability. [Source](https://huggingface.co/shamanic/minimax-h3-equi360-lora)
- 2026-09-06: The flow-aligned repository describes a progressive handoff from low to high resolution, plus trajectory-guided refinement. It is a third-party ComfyUI implementation, not an official MiniMax release. [Source](https://github.com/xmarre/MiniMax-H3-Flow-Aligned-Regenerate)
- 2026-09-06: The continuity repository describes a resumable chain. Each segment replays the previous segment's last frame and uses AddGuide. It also offers a repair node that pins both ends. [Source](https://github.com/loopforge0/ComfyUI-H3-Continuous)
- 2026-09-06: The cited prompt-builder repository describes a general ComfyUI cinematic prompt and reference-loader node, designed around several image workflows. It does not itself establish MiniMax H3-specific support. [Source](https://github.com/yedp123/ComfyUI-Cinematic-Prompt)
- 2026-09-06: The RefMod guide names ComfyUI-MiniMaxH3Mod as the custom-node system it requires. It places RefMod weights in models/refmods and gives individual files as about 1.1 to 1.6 MB. The guide presents all this as a community research project. [Source](https://huggingface.co/datasets/malcolmrey/various/blob/main/h3-center/docs/MINIMAX_H3_REFMODS_INSTALLATION_AND_USAGE_GUIDE.md)

### Subsequent developments

- 2026-08-03: MiniMax announced the open release of MiniMax H3. It has FL2VA and Ref2VA base variants, 4-to-15-second audio-video output, and a separate H3-Regenerate-2K path. [Source](https://www.minimax.cn/news/minimax-h3-open-source)

### Limits and open questions

- Two of the 2026-09-06 entries have no public URLs. They cannot be independently tied to a specific release or repository.
- The cited community repositories and model pages show no reliable publication date that matches the 2026-09-06 event date.
- The Civitai and lightx2v URLs were not used, because their public pages could not be independently verified.
- The community RefMod guide is not an official MiniMax compatibility or performance benchmark.


<!-- Retained base: 442441d94424b22245b8f961408b7655357b1520; article blob: 28e67508ddcfc34403324d635ba36242587593c2 -->
