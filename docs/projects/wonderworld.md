---
title: WonderWorld
category: projects
date: 2024-12-30
tags: [project, wonderworld, wonderworld-development]
aliases: ["WonderWorld"]
---

# WonderWorld

**Development line:** `project:wonderworld` · thread `wonderworld-development`  
**Last event:** 2024-12-30 · 2 dated since 2024-07-11 · **Researched:** 2026-09-05 · confidence: high

## What it is

WonderWorld is the code of a research method for 3D-generation developers: from one starting picture it builds and interactively completes linked 3D scenes, driven by camera motion and text descriptions. Capabilities: FLAGS representation, layered generation, guided depth diffusion; performance benchmark — 9.5 seconds per scene on A6000. Verdict: a reproducible research stack that requires a CUDA GPU with 48 GB of memory, not a ready cloud product.

## Development line

- **2024-07-11 — WonderWorld project website linked.** On 2024-07-11, the record linked a public WonderWorld project website. The dated link establishes a public project reference, but does not show whether it marked a launch, update, or repost.
- **2024-12-30 — WonderWorld GitHub repository linked.** On 2024-12-30, the record linked the WonderWorld GitHub repository. This adds a code-hosting reference to the development line, but the dated links alone do not establish whether the repository was newly published or merely referenced.

## What changed

2024-07-11 — the project page presented interactive generation of linked 3D scenes from one picture; the preprint of 2024-06-13 specifies FLAGS and guided depth diffusion and claims a time of under 10 seconds on A6000. 2024-12-30 — public code appeared, turning the method into a reproducible local pipeline with configurations, interactive viewing and saving of the generated scene. 2025-06-11 — the work was published at CVPR 2025 as a Highlight; this is a publication status, not a new version of the public code.

## How to use this

From 2024-12-30, practitioners evaluating WonderWorld should consult the linked project page and GitHub repository together; the dated links alone do not establish installation, reproduction, or release-readiness guidance.

1. Clone the repository, create a Python 3.10 environment and install the dependencies per the README on a CUDA-compatible machine with 48 GB of GPU memory.
  — <https://github.com/KovenYu/WonderWorld>
2. Download the RepViT-SAM checkpoint into the repository root and, if needed, set an OpenAI key only for automatic generation of scene descriptions.
  — <https://github.com/KovenYu/WonderWorld>
3. Configure the example YAML, run run.py on the server, open the local viewer through an SSH tunnel, and choose a new viewpoint with key R; X saves the result.
  — <https://github.com/KovenYu/WonderWorld>

## Best practices

- Start from the ready example.yaml and change parameters one at a time; the README covers depth_conditioning and camera parameters, and the current project page warns that complex objects may produce holes and floaters when the viewpoint changes.
  — <https://github.com/KovenYu/WonderWorld>
- Use a manually written scene description if an external LLM is not needed; use_gpt=False keeps the description under the operator's control.
  — <https://github.com/KovenYu/WonderWorld>
- Save successful worlds and load them via load_gen instead of regenerating them.
  — <https://github.com/KovenYu/WonderWorld>

## Superseded by this

- 2024-06-13 — the preprint's claim that "code will be released" is outdated: the public repository now contains installation and launch instructions.
- 2024-06-13 — the preprint-only status is outdated: the project page lists CVPR 2025 (Highlight).

## Still unknown

- The original date and exact volume of the repository's first public commit are not confirmed by an independent dated GitHub API response; the 2024-12-30 event confirms the presence of a repository link, but not the date of a specific commit.
- The public README does not state a supported status after the five commits shown, so it cannot be claimed that the project is actively maintained.

## Sources

| source | title | read |
|---|---|---|
| https://wonderworld-2024.github.io/ | WonderWorld 2024 project page | 2026-09-05 |
| https://github.com/KovenYu/WonderWorld | KovenYu/WonderWorld repository and README | 2026-09-05 |
| https://arxiv.org/abs/2406.09394 | WonderWorld: Interactive 3D Scene Generation from a Single Image | 2026-09-05 |
| https://kovenyu.com/wonderworld/ | WonderWorld project page | 2026-09-05 |
| https://openaccess.thecvf.com/content/CVPR2025/papers/Yu_WonderWorld_Interactive_3D_Scene_Generation_from_a_Single_Image_CVPR_2025_paper.pdf | WonderWorld CVPR 2025 paper | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:wonderworld`, thread `wonderworld-development`, 2 dated events 2024-07-11 → 2024-12-30.
- **Practical note:** From 2024-12-30, practitioners evaluating WonderWorld should consult the linked project page and GitHub repository together; the dated links alone do not establish installation, reproduction, or release-readiness guidance.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
