---
title: ProxyPose
category: projects
date: 2026-07-11
tags: [project, proxypose, proxypose-development]
aliases: ["ProxyPose"]
---

# ProxyPose

**Development line:** `project:proxypose` · thread `proxypose-development`  
**Last event:** 2026-07-11 · 1 dated since 2026-07-11 · **Researched:** 2026-09-05 · confidence: high

## What it is

ProxyPose is a method and an open implementation for computer vision researchers who need a 6-DoF trajectory of a local surface or object from monocular video. Features: RGB video and one point in the first frame; generation of a proxy video with a colored polyhedron; pose recovery by geometric PnP; application to objects, the camera and faces. Limitation: fast motion, reflective and texture-poor surfaces can cause drift or blur the proxy frames. Verdict: practical for reproducible research evaluation on a GPU, if a generative stage and a check of the results are acceptable.

## Development line

- **2026-07-11 — ProxyPose public project resources linked.** On 2026-07-11, ProxyPose was presented through linked project, source-code, and Hugging Face resources. This is a material public development-line event because it establishes a discoverable project presence, although the linked resources' technical claims and release status were not independently researched.

## What changed

2026-07-11 — the project page, source code and weights of ProxyPose for 6-DoF pose tracking via video-to-video translation were published.

## How to use this

As of 2026-07-11, practitioners should use the linked project page, repository, and Hugging Face resource as the starting points for evaluating ProxyPose, while treating this link-only event as unverified for technical capabilities and release details.

1. Clone the repository, create a Python 3.10 environment, install PyTorch CUDA 12.1, PyTorch3D and the ProxyPose package.
  — <https://github.com/ruihangzhang97/proxypose>
2. Open the local annotator with `proxypose-annotate --input-video ...`, select a point in the first frame, and save a JSON file with the coordinates.
  — <https://github.com/ruihangzhang97/proxypose>
3. If needed, estimate the focal length through Depth Anything 3; otherwise a fixed horizontal FOV of 45° is used.
  — <https://github.com/ruihangzhang97/proxypose>
4. Run `proxypose-infer` with the video, the JSON points and the output path; for a smaller model, pass the Wan2.1-T2V-1.3B configuration.
  — <https://github.com/ruihangzhang97/proxypose>

## Best practices

- Start with 14B for quality, and choose 1.3B for fast experiments or limited VRAM; the LoRA and the base model must match the chosen size.
  — <https://github.com/ruihangzhang97/proxypose>
- Use the focal length estimated by Depth Anything 3 when geometric accuracy matters more than a quick start.
  — <https://github.com/ruihangzhang97/proxypose>
- Check trajectories manually on fast, reflective and texture-poor scenes: these cases are stated as sources of drift and degraded contour detection.
  — <https://ruihangzhang97.github.io/proxypose/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The date the current Wan2.1-T2V-1.3B support was added to the repository is not confirmed by the available commit history, so it is not recorded as a separate dated event.

## Sources

| source | title | read |
|---|---|---|
| https://ruihangzhang97.github.io/proxypose/ | ProxyPose — 6-DoF Pose Tracking via Video-to-Video Translation | 2026-09-05 |
| https://github.com/ruihangzhang97/proxypose | Official ProxyPose repository and installation guide | 2026-09-05 |
| https://arxiv.org/abs/2607.06555 | ProxyPose: 6-DoF Pose Tracking via Video-to-Video Translation | 2026-09-05 |
| https://github.com/ruihangzhang97/proxypose/issues/2 | Issue #2: Request for Wan2.1-T2V-1.3B ProxyPose variant | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:proxypose`, thread `proxypose-development`, 1 dated events 2026-07-11 → 2026-07-11.
- **Practical note:** As of 2026-07-11, practitioners should use the linked project page, repository, and Hugging Face resource as the starting points for evaluating ProxyPose, while treating this link-only event as unverified for technical capabilities and release details.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
