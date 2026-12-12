---
title: "Dexter-1 0.8B"
category: "projects"
date: 2026-12-10
tags: ["dexter-1-0-8b", "dexter-1-0-8b-release", "project"]
aliases: ["Dexter-1 0.8B"]
---

# Dexter-1 0.8B

Dexter-1 0.8B is a mouse-only vision-language-action model for developers building computer-use agents.

**Development line:** project:dexter-1-0-8b · thread dexter-1-0-8b-release  
**Last event:** 2026-12-10 · 13 dated since 2026-12-10 · **Researched:** 2026-12-10 · confidence: medium

## What it is

Dexter-1 0.8B is a vision-language-action model for developers building computer-use agents. It takes a short instruction and screen pixels, then runs mouse actions: clicks, scrolling, dragging and short action sequences. It needs no DOM or accessibility tree.

The released weights have 0.8 billion parameters. Typing is not supported in this release.

It works as a fast mouse-execution layer. Multi-step work and error recovery still need a planner model.

## Development line

- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** On 2026-12-10, Steelman Labs came out of stealth and released Dexter-1 0.8B, its first computer-use model. It is described as a VLA that takes a prompt, perceives the screen as video and performs mouse actions. The release includes MCP client and server code. The claim is SOTA on ComponentBench.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs came out of stealth and released Dexter-1 0.8B, its first computer-use model (a VLA that takes a prompt, perceives the screen as video and performs mouse actions). The release includes an MCP client and server. The post claims SOTA results on ComponentBench and strong Hardbench performance when paired with Sol 6.2.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs exited stealth and released Dexter-1 0.8B, a computer-use vision-language-action model that takes a prompt, perceives the screen as video and performs mouse actions. The release includes an MCP client and server. The team reports SOTA results on ComponentBench and competitive quality on Hardbench.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs exits stealth and releases Dexter-1 0.8B, described as a VLA model for computer use that takes a prompt, perceives the screen as video and performs mouse actions. The release includes an MCP client and server. The post reports SOTA on ComponentBench and claims performance comparable to a larger model on Hardbench at three times the speed.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs came out of stealth and released Dexter-1 0.8B, described as the first VLA for computer use that takes a prompt, perceives the screen as video and performs mouse actions. The release includes an MCP client and server. It is said to run on Mac and well on 4090-class GPUs. The claims are SOTA on ComponentBench and comparable quality to a frontier model on Hardbench at three times the speed.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs announced its first computer-use model, Dexter-1 0.8B, a VLA that takes a prompt, perceives the screen as video and executes mouse actions. The release includes MCP client and server code. The post cites SOTA results on ComponentBench and claims competitive quality on Hardbench with Sol 6.2 at three times the speed. It also calls on readers to upvote on Twitter and Hacker News.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs announced it is coming out of stealth and releasing Dexter-1 0.8B, a vision-language-action model for computer use that takes a prompt, treats the screen as video and performs mouse actions. The release includes MCP, client and server code. The company claims SOTA results on ComponentBench and Hardbench-related browser-use performance. The post also asks supporters to upvote on Twitter and Hacker News.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs came out of stealth and released Dexter-1 0.8B, a vision-language-action model for computer use that takes a prompt, perceives the screen as video and performs mouse actions. The release includes MCP client and server code. The company claims SOTA results on ComponentBench and Hardbench-related performance.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs came out of stealth and released Dexter-1 0.8B, a vision-language-action model for computer use that takes a prompt, perceives the screen as video and performs mouse actions. The release includes an MCP client and server. The team claims SOTA results on ComponentBench and strong Hardbench performance paired with Sol 6.2.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs announced it is coming out of stealth and releasing Dexter-1 0.8B, a computer-use vision-language-action model that takes a prompt, treats the screen as video and performs mouse actions. The release includes an MCP client and server. It runs on Mac and GPU-class hardware. The claims are SOTA on ComponentBench and comparable quality to a frontier model on Hardbench at three times the speed. The post also asks readers to upvote the launch on Twitter and Hacker News.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs came out of stealth and released Dexter-1 0.8B, described as its first computer-use model and a vision-language-action model that takes a prompt, treats the screen as video and performs mouse actions. The release includes MCP client and server code. The post claims state-of-the-art results on ComponentBench. Paired with Sol 6.2, it also claims comparable quality to Claude Fable 5.2 on Hardbench at three times the speed.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs announced it is coming out of stealth and releasing its first computer-use model, Dexter-1 0.8B. The announcement was posted with a link to the source.
- **2026-12-10 — Steelman Labs releases Dexter-1 0.8B computer-use model.** Steelman Labs announced the release of Dexter-1 0.8B, its first computer-use vision-language-action model. It takes a prompt, perceives the screen as video and performs mouse actions. The release includes an MCP client and server. The team reports SOTA results on ComponentBench and strong Hardbench performance when paired with Sol 6.2.
- **2026-12-10 — other reporting on this date.**
  - The release published weights as SteelmanLabs/Dexter-1-0.8B. The intended design separates execution from reasoning. Dexter receives screen pixels and handles mouse actions. Another LLM plans the steps and recovers from errors. The model does not require a DOM or accessibility tree. Maintainer replies narrow the release to mouse control: it can scroll, drag, tell left and right clicks apart, hold buttons and produce up to three actions. It cannot type. (2026-12-10) — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>

## What changed

Public sources confirm the initial open-weight release and its mouse-focused planner-executor design. No later development step was verified.

## How to use this

1. Download the Dexter-1 0.8B weights linked from the release discussion.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>
2. Pair Dexter with a separate LLM that plans the task and handles recovery. Dexter is the executor from screen pixels to mouse actions.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>
3. Send a short mouse-oriented instruction together with the current screen view, such as clicking a target or dragging a control to a requested position.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>

## Best practices

- Keep planning and error recovery in the larger planner model. Use Dexter for frequent cursor-level actions, where its small size helps.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>
- Build current workflows around mouse operations. Route text entry through another mechanism, because this release does not type.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>
- Do not assume the model needs page structure. The documented workflow runs from screen pixels, with no DOM or accessibility tree.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>

## What practitioners say

- One practitioner asked whether the lack of typing reduced Dexter to a grounding model. The maintainer answered that scrolling, drag-and-drop, button holds and reactions to changing screens make it an action model, and agreed that typing was deferred. (2026-12-10)
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>
- One practitioner called the split architecture sensible: a small pixel model executes cursor actions, and a larger LLM spends its capacity on planning. (2026-12-10)
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>

## Superseded by this

- Descriptions implying that the initial Dexter-1 0.8B release gives full keyboard-and-mouse computer control are obsolete. The verified release is mouse-focused and does not type.
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>

## Still unknown

- The Hugging Face model page was discoverable at https://huggingface.co/SteelmanLabs/Dexter-1-0.8B but could not be fetched. Its license, inference dependencies, hardware requirements, context format and model-card benchmark tables were not independently verified.
- Search did not locate a public Steelman Labs source repository for the announced MCP client and server, so exact installation and launch commands remain unverified.
- The ComponentBench and Hardbench claims could not be checked against a public evaluation report, reproducible harness or complete result table. They are left out of practitioner guidance and public-news copy.
- No useful Simplified Chinese source about this exact release was found.
- The 13 dated entries appear to be duplicate copies of one release announcement, not 13 distinct development steps.

## Sources

| source | title | read |
|---|---|---|
| https://x.com/SteelmanLabs/status/2131104407936815426?s=20 | Steelman Labs release announcement for Dexter-1 0.8B | 2026-12-11 |
| https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/ | Dexter-1 0.8B open source VLA model for faster computer and browser use | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:dexter-1-0-8b, thread dexter-1-0-8b-release, 13 dated events 2026-12-10 → 2026-12-10.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:539baa5b86e8a40d26570bdca2e88f092f2c945e17ef7cc8ea2baa321ffc2db3 -->
## 2026-12-11 — Dexter-1 0.8B open computer-use model released

Dexter-1 0.8B is an open-weight model under Apache-2.0 that controls the mouse by sight, for GUI and browser agents.

## 2026-12-11 — Dexter-1 0.8B computer-control model released

Dexter-1 0.8B is the mouse-action executor for a planner model. It ships with weights, a server, a client and MCP integrations.

## 2026-12-11 — Dexter-1 0.8B visual mouse-control model released

Dexter-1 0.8B reads screen frames, a cursor crop and recent mouse state. From these it predicts mouse actions for computer-use workflows.

## 2026-12-11 — Dexter-1 0.8B open mouse-control model released

Dexter-1 0.8B comes with a local server and client for mouse actions. It also has integrations for supported agent clients.

## 2026-12-11 — Dexter-1 0.8B computer-use model released

Dexter-1 0.8B is a compact open model. It moves the cursor, clicks, drags and scrolls from visual input.

### Usage and practices

- Install the Dexter plugin for the supported agent client. Restart the client if its instructions say so. [Source](https://github.com/Steelman-Labs/dexter)
- Start the prediction server with the repository's CUDA command on a 4090-class GPU. Then point the client at its WebSocket endpoint. [Source](https://github.com/Steelman-Labs/dexter)
- Have the planner send short mouse-level instructions. The client streams current frames and mouse states. [Source](https://github.com/Steelman-Labs/dexter)
- Use a planner LLM for task decomposition and recovery. Dexter-1 is meant to be the mouse manipulator, not the complete agent. [Source](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- Run live work on a 4090-class GPU. Apple-silicon MLX serving is a slow evaluation path only: latency is 700 ms or greater, and gestures can fail. [Source](https://github.com/Steelman-Labs/dexter)
- When a remote client connects, expose the CUDA server through a TCP port. An HTTP endpoint alone is not enough. [Source](https://github.com/Steelman-Labs/dexter)

### What practitioners say

- Reddit participants asked why there is no typing. A project representative said keyboard input is left to the planner in this release and is on the roadmap. (2026-12-11) [Source](https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/)
- One practitioner argued for splitting fast pixel-level mouse control from high-level planning. That way a large VLM is not needed for every cursor movement. (2026-12-10) [Source](https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/)

### Additional evidence

- 2026-12-11: The release is an Apache-2.0 0.8B model derived from Hcompany/Holo-3.1-0.8B. Its weights came out on 2026-12-10. [Source](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- 2026-12-11: The reported 92.1% HardBench result used the Steelman Labs harness with gpt-6.2-sol as planner. The stated token cost leaves out Dexter GPU time. [Source](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- 2026-12-11: The action loop takes the newest frame, a frame from 200 ms earlier, a cursor-centered crop, two seconds of mouse state and four learned tokens. It classifies status and predicts position and gesture type. [Source](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)
- 2026-12-11: The repository has integrations for Claude Code, Codex and Pi. Its local Apple-silicon path is described as a trial path, with latency of 700 ms or greater and degraded gesture quality. [Source](https://github.com/Steelman-Labs/dexter)
- 2026-12-11: The release supports mouse operations only: move, hold, left and right click, double click, drag-and-drop and scrolling. It needs a client that streams frames and mouse states to a prediction server. [Source](https://github.com/Steelman-Labs/dexter)

### Subsequent developments

- 2026-12-10: The Dexter-1 0.8B weights were released publicly under Apache-2.0, based on Hcompany/Holo-3.1-0.8B. [Source](https://huggingface.co/SteelmanLabs/Dexter-1-0.8B)

### Limits and open questions

- No independent reproduction of the benchmarks was found. The HardBench and ComponentBench numbers are vendor-reported, from a harness that combines a planner with Dexter.
- The public documentation describes no keyboard typing in this release. Workflows that need text entry need another input mechanism.


<!-- Retained base: 5bc5ed3d3dd86883d5a60d2217c5b8f4874052f2; article blob: b3b6acd822ba5102956b3efe691da75e0dc89819 -->
