---
title: "Dexter 1"
category: "projects"
date: 2026-12-11
tags: ["dexter-1", "dexter-1-release", "project"]
aliases: ["Dexter 1"]
---

# Dexter 1

Dexter 1 is a 0.8B vision-language-action model that gives computer-use agents mouse control, for developers who pair it with an LLM planner.

**Development line:** project:dexter-1 · thread dexter-1-release  
**Last event:** 2026-12-11 · 3 dated since 2026-12-10 · **Researched:** 2026-12-11 · confidence: medium

## What it is

Dexter-1 is a 0.8B vision-language-action model for developers building computer-use agents. It takes a short instruction plus screen and cursor history and turns them into mouse moves, clicks, drags and scrolling. It ships with a server, a client and MCP integration.

The documented public release covers the mouse only. Local Apple-silicon inference has a round-trip latency of 700 ms or higher. So it is an actuator for an LLM planner, not a complete autonomous agent.

## Development line

- **2026-12-10 — Dexter 1 update.** Dexter-1 0.8B was released as the public model artifact. Its card records the release date, model size, base model, Apache-2.0 license and the linked implementation repository.
- **2026-12-11 — Steelman Labs releases Dexter-1 GUI-action model for agents.** A Steelman Labs post dated 2026-12-11 presents Dexter-1, a model that agents such as Claude can call to perform mouse actions. It uses a planner harness via MCP that executes multi-step action plans. The post links to the GitHub repository, a blog post, and the Hugging Face model page for the 0.8B version.
- **2026-12-11 — Steelman Labs promotes Dexter-1 computer-use model release.** A Steelman Labs post on 2026-12-11 promotes Dexter-1, which lets AI agents such as Claude perform mouse actions through an MCP-based planning harness. It links to the GitHub repository, a blog post about Dexter-1 0.8B, and the Hugging Face model page.
- **2026-12-11 — other reporting on this date.**
  - The public model card names the released artifact as Dexter-1 0.8B. It has 0.8B parameters, is based on Hcompany/Holo-3.1-0.8B, is licensed Apache-2.0, and comes with server, client and MCP code. (2026-12-11) — <https://huggingface.co/SteelmanLabs/Dexter-1-0.8B>
  - The repository documents the release scope: mouse move, left and right click, double click, drag-and-drop and scroll. It also has installable integrations for Claude Code, Codex and Pi. (2026-12-11) — <https://github.com/Steelman-Labs/dexter>

## What changed

Dexter-1 now publicly provides Apache-2.0 model weights, inference components, and MCP and client integrations for computer-use agents.

## How to use this

1. Pick a supported host, install the repository dependencies with uv, and start dexter-server on the chosen device.
  — <https://github.com/Steelman-Labs/dexter>
2. For GPU serving, run the server on a 4090-class GPU and expose its TCP WebSocket endpoint. Connect the client to ws://\<host\>:\<port\>/ws.
  — <https://github.com/Steelman-Labs/dexter>
3. Install the Dexter plugin or MCP integration in the agent environment, such as Codex, Claude Code or Pi.
  — <https://github.com/Steelman-Labs/dexter>
4. Give the planner a short GUI action instruction. Dexter receives screen frames and mouse-state history and produces the next mouse action.
  — <https://huggingface.co/SteelmanLabs/Dexter-1-0.8B>

## Best practices

- Let a planner model handle task decomposition and recovery, so Dexter only runs the visual mouse-control loop.
  — <https://huggingface.co/SteelmanLabs/Dexter-1-0.8B>
- Use a 4090-class GPU for dependable use. Treat Apple-silicon MLX serving as an evaluation path, because the documented latency can degrade quality and gesture reliability.
  — <https://github.com/Steelman-Labs/dexter>
- Expose the server as TCP WebSocket, not ordinary HTTP, when hosting it remotely.
  — <https://github.com/Steelman-Labs/dexter>

## What practitioners say

- One community discussion questions calling a mouse-only release full computer use. The maintainer replied that keyboard input did not work reliably in the initial model and is planned for a later release. (2026-12-10)
  — <https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/>
- A Chinese practitioner-oriented post calls the planner-plus-mouse split useful for GUI automation where DOM or accessibility-tree access is unavailable. (2026-12-11)
  — <https://aitop.news/item/71884>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The release-post URL was inaccessible, so its exact publication timestamp and wording could not be checked.
- The public documentation does not establish production reliability outside the reported benchmark harnesses.
- No dated public roadmap for keyboard input was found beyond the maintainer reply.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/Steelman-Labs/dexter | GitHub - Steelman-Labs/dexter: Steelman Labs Dexter-1: a visual-language-action model for computer use · GitHub | 2026-12-12 |
| https://huggingface.co/SteelmanLabs/Dexter-1-0.8B | SteelmanLabs/Dexter-1-0.8B · Hugging Face | 2026-12-12 |
| https://www.reddit.com/r/LocalLLaMA/comments/1yhs3vv/dexter1_08b_open_source_vla_model_for_faster/ | Dexter-1 0.8B open source VLA model for faster computer and browser use : r/LocalLLaMA | 2026-12-12 |
| https://aitop.news/item/71884 | Dexter-1: 0.8B Pixel-Based Mouse Control Model for Coding Agents | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:dexter-1, thread dexter-1-release, 3 dated events 2026-12-10 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
