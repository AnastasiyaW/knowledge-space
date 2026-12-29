---
title: "OpenAI Skydive"
category: "projects"
date: 2026-12-17
tags: ["openai-skydive", "project"]
aliases: ["OpenAI Skydive"]
---

# OpenAI Skydive

OpenAI Skydive is a voice- and text-controlled computer-use agent in the ChatGPT macOS app for higher-tier paid subscribers.

**Development line:** project:openai-skydive · thread openai-skydive  
**Last event:** 2026-12-17 · 2 dated since 2026-12-17 · **Researched:** 2026-12-18 · confidence: medium

## What it is

OpenAI Skydive is a real-time, voice- and text-controlled computer-use agent. It lives in the ChatGPT macOS desktop app. It is for subscribers who want screen-aware desktop automation without writing scripts. Six open-source GitHub alternatives exist: Freefall, Opensky, Altitude, Localdive, Opendive, and OpenSkydive.

- Watches the active desktop screen and turns spoken or typed instructions into clicks, typing, and cross-application workflows.
- Runs inside the macOS ChatGPT desktop app. In the official Skydive release, it streams continuous video and audio to OpenAI cloud models.
- Accepts your own cloud API keys (OpenAI, Anthropic Claude, Google Gemini, OpenRouter). It also runs local models through Ollama and LM Studio. The open-source shells Freefall, Opensky, Localdive, Opendive, and OpenSkydive support this.
- Adds safety controls in several open-source wrappers: dry-run previews, confirmation prompts before clicks or sensitive operations, and instant keyboard abort.

Skydive runs only on macOS, and it needs a higher-tier paid ChatGPT subscription. The open-source alternatives give up continuous native video streaming. They use turn-based screenshot loops or speech-to-text pipelines instead. In return, they support Windows, Linux, and local models.

Pick OpenAI Skydive if you already have a qualifying macOS ChatGPT subscription and need low-latency cloud control. Pick an open-source wrapper such as Freefall, Opensky, or Localdive if you need Windows or Linux support, offline local models, or explicit approval before every click.

## Development line

- **2026-12-17 — OpenAI Skydive launch followed by open-source computer-use agent alternatives on GitHub.** Around 2026-12-17, reports said OpenAI's Skydive had launched a couple of days earlier. Several free, open-source alternatives (Freefall, Opensky, Altitude, Localdive, Opendive, OpenSkydive) were already on GitHub. These agents control a computer by text or voice. Their platform support, local-model use, and approval-before-click behavior differ.
- **2026-12-17 — Open-source alternatives to OpenAI Skydive appear on GitHub.** Shortly after OpenAI released Skydive, a computer-use agent that controls a PC by text or voice, several free and open-source alternatives appeared on GitHub. The list has six: Freefall, Opensky, Altitude, Localdive, Opendive, and OpenSkydive. They differ in model support (cloud, local, or offline use), platform (macOS, Windows, Linux), and behavior (overlay hints, or asking approval before clicking).
- **2026-12-17 — other reporting on this date.**
  - MIT-licensed macOS and Windows desktop agent wrapper for visual screen-reading and mouse/keyboard automation. It supports your own keys for OpenAI, Anthropic Claude, Google Gemini, and OpenRouter, and local models via Ollama or LM Studio. It has dry-run pre-click confirmation and double-Esc abort. (2026-12-17) — <https://github.com/walidboulanouar/freefall>
  - Cross-platform desktop agent for Windows, macOS, and Linux. It pairs low-latency local speech recognition with vision models through Ollama or cloud endpoints such as Gemini Live. (2026-12-17) — <https://github.com/saadkamal/opensky>
  - Offline-first, local-execution desktop agent shell. It keeps screen-control workflows private by running local vision-language models such as Qwen-VL via Ollama. (2026-12-17) — <https://github.com/EschatiaLabs/localdive>
  - Cross-platform (Windows and macOS) open-source Skydive alternative. It takes OpenAI or OpenRouter API keys and has built-in confirmation prompts before sensitive actions such as deletion or payments. (2026-12-17) — <https://github.com/BOT-HARI-01/opendive>
  - Experimental Rust and Python toolset. It bridges live screen feeds and audio input to Gemini Live or OpenAI Realtime endpoints, with Model Context Protocol (MCP) integration and local OCR and shortcut triggers. (2026-12-17) — <https://github.com/nafisfaysal/OpenSkydive>
  - Community-built desktop automation interface. It was in the first wave of open-source Skydive alternatives on GitHub. (2026-12-17) — <https://github.com/carbongotfound/altitude>

## What changed

OpenAI introduced Skydive inside the ChatGPT macOS desktop app. It is a real-time, voice- and video-driven computer-use agent tied to paid ChatGPT subscriptions. Almost right after, independent developers published six open-source alternatives on GitHub: Freefall, Opensky, Altitude, Localdive, Opendive, and OpenSkydive. They add Windows and Linux support, bring-your-own cloud API keys, local Ollama and LM Studio model execution, and explicit pre-click confirmation or abort safeguards.

## How to use this

1. Install Freefall on macOS or Windows. Attach an OpenAI, Claude, Gemini, OpenRouter, Ollama, or LM Studio backend. Start in dry-run mode to check proposed actions before clicking.
  — <https://github.com/walidboulanouar/freefall>
2. Deploy Opensky on Windows, macOS, or Linux. Connect its local speech-recognition loop to a cloud vision endpoint or a local Ollama vision model.
  — <https://github.com/saadkamal/opensky>
3. Run Localdive with a local Ollama vision-language model such as Qwen-VL when you need offline desktop automation with no external API traffic.
  — <https://github.com/EschatiaLabs/localdive>
4. Configure Opendive on Windows or macOS with an OpenAI or OpenRouter key. Confirm action prompts before any click or sensitive operation.
  — <https://github.com/BOT-HARI-01/opendive>
5. Use OpenSkydive to connect live screen and audio feeds to Gemini Live or OpenAI Realtime. Add Model Context Protocol (MCP) tools and local shortcuts.
  — <https://github.com/nafisfaysal/OpenSkydive>

## Best practices

- Turn on dry-run or pre-click confirmation when you test a desktop workflow in Freefall. If the agent misreads a target, press double-Esc. That releases mouse and keyboard control at once.
  — <https://github.com/walidboulanouar/freefall>
- Gate destructive or financial operations, such as file deletion and payments, behind approval prompts. Do this with Opendive or similar screenshot-loop agents.
  — <https://github.com/BOT-HARI-01/opendive>
- Send sensitive desktop tasks to local Ollama vision-language models such as Qwen-VL in Localdive. That keeps screen contents off external APIs and removes per-token charges.
  — <https://github.com/EschatiaLabs/localdive>
- Use local OCR and light system shortcuts where supported, as explored in OpenSkydive. They handle file or application actions more predictably than a full vision-language loop, which is overkill for trivial commands.
  — <https://github.com/nafisfaysal/OpenSkydive>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- OpenAI's primary announcement URL on openai.com, the exact launch timestamp, and the exact subscription tier pricing could not be cited. Web search returned only grounding redirect links without exact page paths, and direct page reading was not allowed.
- Exact repository creation dates, commit logs, release tags, and per-project install commands for all six GitHub repositories are unknown. So are the detailed capabilities of carbongotfound/altitude. Checking them needs the repository pages.
- This subject groups OpenAI's proprietary macOS Skydive agent with six open-source GitHub alternatives. Separate maintainers built those. They are not one unified codebase.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/walidboulanouar/freefall | walidboulanouar/freefall | 2026-12-18 |
| https://github.com/saadkamal/opensky | saadkamal/opensky | 2026-12-18 |
| https://github.com/carbongotfound/altitude | carbongotfound/altitude | 2026-12-18 |
| https://github.com/EschatiaLabs/localdive | EschatiaLabs/localdive | 2026-12-18 |
| https://github.com/BOT-HARI-01/opendive | BOT-HARI-01/opendive | 2026-12-18 |
| https://github.com/nafisfaysal/OpenSkydive | nafisfaysal/OpenSkydive | 2026-12-18 |

## Agent brief {#agent-brief}

- **Subject:** project:openai-skydive, thread openai-skydive. 2 dated events, from 2026-12-17 to 2026-12-17.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.