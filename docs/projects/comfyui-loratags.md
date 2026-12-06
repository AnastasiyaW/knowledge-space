---
title: ComfyUI-LoraTags
category: projects

tags: [comfyui-loratags, comfyui_loratags, project]
aliases: ["ComfyUI-LoraTags"]
---

# ComfyUI-LoraTags

**Development line:** `project:comfyui-loratags` · thread `comfyui-loratags`  
**Last event:** - · 0 dated since - · **Researched:** 2026-09-05 · confidence: medium

## What it is

ComfyUI-LoraTags is a pair of nodes for ComfyUI users who need to combine several LoRAs without losing their trigger words. — LoRA Loader (LoraTags): loads a stack of LoRAs and outputs MODEL, CLIP and TAGS. — CLIP Text Encode (Auto-Tags): adds the TAGS string to the text prompt before encoding. — Tag Manager: by the file's SHA-256 requests from Civitai the model name, the original triggers, up to four previews and a link to the model; user tags are stored alongside. Measure and limit: the repository shows 16 commits, publishes no releases, and installation via ComfyUI Manager is still marked as future. Verdict: this is an early node suitable for local installation, not a replacement for a proven LoRA loader with a long compatibility history.

## Development line

- The dated line is not written up yet; what is known stands in the sections below.

## What changed

2026-07-15 — early access to ComfyUI-LoraTags was announced by the author; this is a separate, earlier event. 2026-07-23 — ComfyUI-LoraTags appeared as a pack of two nodes: the Loader collects active LoRAs and their tags into TAGS, and Auto-Tags feeds them into the conditioning. The primary README clarifies the missing details: lookup runs by the SHA-256 of the `.safetensors` file, returns up to four previews, and the database is stored in `lora_master_tags.json`. Primary materials show no later dated version or release.

## How to use this

As of 2026-07-23, treat the linked GitHub repository as a lead for follow-up research only; do not infer a supported installation, release, or feature change from this record.

1. Clone the repository into `ComfyUI/custom_nodes/`, then restart ComfyUI and do a hard page refresh (`Ctrl+Shift+R`).
  — <https://github.com/iiTzMYUNG/ComfyUI-LoraTags>
2. Add `LoRA Loader (LoraTags)` and `CLIP Text Encode (Auto-Tags)`; connect the loader's TAGS output to the encoder's `tags` input.
  — <https://github.com/iiTzMYUNG/ComfyUI-LoraTags>
3. Add LoRA rows, choose `.safetensors` files, set the strength and enable the needed rows; in Tag Manager get tags from Civitai or add your own.
  — <https://github.com/iiTzMYUNG/ComfyUI-LoraTags>

## Best practices

- Do not edit `lora_stack_data` by hand: the node's UI serialises it.
  — <https://comfy.icu/node/LoraLoaderMasterDB>
- After updating the node, do a hard refresh: its interface loads from JavaScript, and a stale cache can break the display.
  — <https://comfy.icu/node/LoraLoaderMasterDB>
- Check the active LoRAs, their strength and file paths: a disabled row, strength 0 or a moved file will not be applied.
  — <https://comfy.icu/node/LoraLoaderMasterDB>
- Watch the prompt length with a large stack: Auto-Tags adds the triggers into the same CLIP context.
  — <https://comfy.icu/node/CLIPTextEncodeWithTags>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- GitHub history confirms 16 commits but the accessible primary page did not expose their individual dates or messages; no later dated change is asserted.
- No GitHub release is listed on the repository page, so a versioned release timeline cannot be confirmed.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/iiTzMYUNG/ComfyUI-LoraTags | GitHub — iiTzMYUNG/ComfyUI-LoraTags README | 2026-09-05 |
| https://comfy.icu/node/LoraLoaderMasterDB | ComfyUI Cloud — LoRA Loader (LoraTags) | 2026-09-05 |
| https://comfy.icu/node/CLIPTextEncodeWithTags | ComfyUI Cloud — CLIP Text Encode (Auto-Tags) | 2026-09-05 |
| https://www.patreon.com/cw/iiTzMYUNG/sitemap?l=it-IT | iiTzMYUNG Patreon sitemap | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:comfyui-loratags`, thread `comfyui-loratags`, 0 dated events - → -.
- **Practical note:** As of 2026-07-23, treat the linked GitHub repository as a lead for follow-up research only; do not infer a supported installation, release, or feature change from this record.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
