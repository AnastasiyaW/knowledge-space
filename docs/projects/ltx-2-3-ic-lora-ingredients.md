---
title: LTX-2.3 IC-LoRA Ingredients — LTX-2.3
category: projects
date: 2026-06-19
tags: [ltx-2-3, ltx-2-3-ic-lora-ingredients, ltx_2_3, project]
aliases: ["LTX-2.3 IC-LoRA Ingredients"]
---

# LTX-2.3 IC-LoRA Ingredients — LTX-2.3

**Development line:** `project:ltx-2-3-ic-lora-ingredients` · thread `ltx-2-3`  
**Last event:** 2026-06-19 · 1 dated since 2026-06-19 · **Researched:** 2026-09-05 · confidence: medium

## What it is

LTX-2.3 IC-LoRA Ingredients is an IC-LoRA for practitioners of LTX-2.3-22B: it takes a composite reference sheet as a static video and generates a new clip from a text action. Capabilities: consistency of characters, costumes, props and location; separation of the sheet description from the action; work through a specialized IC-LoRA workflow. Working training bucket: 768×448, 121 frames, 24 fps. Verdict: this is not a general T2V module and not a tool for editing a finished video, but a narrow way to keep repeating scene elements consistent.

## Development line

- **2026-06-19 — Lightricks published an LTX-2.3 IC-LoRA Ingredients model page.** On 2026-06-19, a Hugging Face model page for Lightricks' LTX-2.3-22B IC-LoRA Ingredients was recorded in this development line. The dated link establishes a distinct LTX-2.3 model artifact, but the supplied evidence does not establish its release notes, capabilities, or recommended workflow.

## What changed

2026-06-19 — the model appeared in the line as LTX-2.3-22b-IC-LoRA-Ingredients; the card clarifies that it is a reference-sheet control for the dev version of LTX-2.3-22B, with file `ltx-2.3-22b-ic-lora-ingredients-0.9.safetensors`, rank 128 and a recommended checkpoint at step 12,000.

2026-06-17 — a third-party index dates the official release to 17 June, not 19 June; 19 June remains the date of the recorded event, not a confirmed release date.

## How to use this

As of 2026-06-19, practitioners should treat LTX-2.3-22B IC-LoRA Ingredients as a separately tracked LTX-2.3 model artifact and consult its Hugging Face page before selecting it for an ingredients-related workflow.

1. Get access to the gated repository, download the Ingredients LoRA and a compatible LTX-2.3-22B base.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
2. Build one reference sheet on a black background: separate clean panels for characters, props and location; turn the sheet into a static video that matches the output resolution and fps, with a length of at least 121 frames.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
3. In ComfyUI, load the base LTX-2.3-22B model and the Ingredients LoRA through the IC-LoRA/reference workflow, then feed the static-video sheet into the control/reference input.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
4. Write the prompt in two sections: `Reference sheet:` for the content of the panels and `Generated video:` for the action or frame.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
5. For a reproducible start, use the official ComfyUI workflow, which fixes `ltx-2.3-22b-dev.safetensors` and the Ingredients LoRA.
  — <https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/2.3/LTX-2.3_ICLoRA_Ingredients_Single_Stage_Distilled.json>

## Best practices

- Start with LoRA strength 1.0 to test the pipeline; the card recommends 1.4 as a working value.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
- Stay in the training bucket 768×448, 121 frames, 24 fps; other resolutions, much longer clips, and runs without a reference sheet are outside the training distribution.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
- Give critical characters and objects large, clean panels; for a face, add a frontal close-up and a full turnaround, without placing text on the panel.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>
- Do not use a regular LoRA loader unless it passes the reference video path: it will load the weights but will not apply reference conditioning.
  — <https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients>

## Superseded by this

- 2026-06-17 — the assumption that Ingredients is a universal text-to-video tool or an editor of an existing clip is wrong: it requires reference-sheet conditioning and generates a new clip.
- 2026-06-17 — the recommendation to feed a short reference clip is obsolete: the reference static video must have at least 121 frames.

## Still unknown

- The official card read on 2026-09-05 does not show its own publication date; the 2026-06-17 release date is confirmed only by a secondary index.
- No dated primary source was found explaining the difference between the event date 2026-06-19 and the 2026-06-17 date in the index.
- Current compatibility with LTX-2.5 is not confirmed: official LTX documentation warns that a LoRA works only with the model it was trained on.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients | Lightricks/LTX-2.3-22b-IC-LoRA-Ingredients model card | 2026-09-05 |
| https://github.com/Lightricks/ComfyUI-LTXVideo/blob/master/example_workflows/2.3/LTX-2.3_ICLoRA_Ingredients_Single_Stage_Distilled.json | LTX-2.3 IC-LoRA Ingredients Single Stage Distilled workflow | 2026-09-05 |
| https://github.com/NitishMamadgi/awesome-ltx2.3-ic_lora | awesome-ltx2.3-ic_lora index | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:ltx-2-3-ic-lora-ingredients`, thread `ltx-2-3`, 1 dated events 2026-06-19 → 2026-06-19.
- **Practical note:** As of 2026-06-19, practitioners should treat LTX-2.3-22B IC-LoRA Ingredients as a separately tracked LTX-2.3 model artifact and consult its Hugging Face page before selecting it for an ingredients-related workflow.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
