---
title: "Llmmini: llmmini-local-ai-agent-mac-app — Llmmini Local Ai Agent Mac App"
category: "projects"
date: 2026-12-03
tags: ["llmmini", "llmmini-local-ai-agent-mac-app", "project"]
aliases: ["Llmmini: llmmini-local-ai-agent-mac-app"]
---

# Llmmini: llmmini-local-ai-agent-mac-app — Llmmini Local Ai Agent Mac App

LLMmini is a local AI coding agent for people who want chat, project-folder work, computer use, document questions, model comparison, and MCP tools on a Mac.

**Development line:** project:llmmini · thread llmmini-local-ai-agent-mac-app  
**Last event:** 2026-12-03 · 3 dated since 2026-12-02 · **Researched:** 2026-12-04 · confidence: medium

## What it is

LLMmini is a native Apple Silicon macOS app. It runs MLX and GGUF models inside the app through MLX and llama.cpp, so it does not need a separate local server.

It offers these functions:

- Chat.
- Project-folder agent work.
- Computer use.
- Document questions.
- Model comparison.
- MCP tools.

Its published model table covers 41 packages on one Mac mini M4 with 32 GB memory. The app is newly released and includes explicit permissions. Its model results are worth checking, but the calculator case shows that agent completion and self-tests need independent review.

## Development line

- **2026-12-02 — Llmmini: llmmini-local-ai-agent-mac-app update.** A LLMmini 1.0.0 calculator run reached a commit after 31 minutes, then stopped at 104 minutes. The report says 23 of 24 external checks passed, while the calculator still evaluated 2 \+ 3 × 4 as 12 and showed no digits in its committed window. (found in research)
- **2026-12-03 — LLMmini local AI agent app for Mac tested on calculator task.** The author describes LLMmini as a free open-source Mac app that runs a neural network locally without internet or subscriptions. In a November 19 test, the agent took about five hours to build a calculator, with errors in both the model and the app. The app is also reported as already available on GitHub.
- **2026-12-03 — LLMmini author reports five-hour calculator test with on-device AI agent.** A Mac developer describes LLMmini as a free open-source app that runs a neural network locally. On November 19, an agent given a calculator task spent about five hours on failed self-written checks across several attempts. The author attributes errors to both the model and the app. The app is said to support many tasks and to be available on GitHub.
- **2026-12-03 — other reporting on this date.**
  - The reported first calculator attempt used Qwen3.6-35B in Agent mode with Full access on a Mac mini M4 with 32 GB memory. It took 152 minutes. The agent produced the code, interface, and 28 tests in ten minutes, then spent 126 minutes repairing its self-written tests. (2026-12-03) — <https://habr.com/ru/articles/1115460/>
  - The reported total was 316 minutes across three attempts on the same day: 152 minutes, about 50 minutes for a stopped Qwen3.8-27B attempt, and 114 minutes for a second Qwen3.6-35B attempt. The account says this was one day of runs, not a benchmark. (2026-12-03) — <https://habr.com/ru/articles/1115460/>

## What changed

No independently verified dated development milestone was found beyond the reviewed calculator-test report. The public repository identifies the current distributed application as LLMmini 1.0.0.

## How to use this

1. Download LLMmini 1.0.0, copy it to Applications, and verify the published SHA-256 before opening it.
  — <https://github.com/abgitdev/LLMmini>
2. On first launch, use macOS Privacy & Security to explicitly allow the ad-hoc-signed app. Managed Macs may prohibit this exception.
  — <https://github.com/abgitdev/LLMmini>
3. Download MLX model folders or GGUF files yourself, then add their containing folder in Settings \> Models.
  — <https://github.com/abgitdev/LLMmini>
4. For coding work, select Agent mode, choose a project folder, describe the task, and choose Ask, project-limited access, or Full access according to the changes you permit.
  — <https://github.com/abgitdev/LLMmini>

## Best practices

- Verify the downloaded DMG against the published SHA-256 before installation.
  — <https://github.com/abgitdev/LLMmini>
- Start an agent run with Ask or project-limited access. Full access can run commands and change files anywhere under the user account.
  — <https://github.com/abgitdev/LLMmini>
- Treat an agent's own tests and completion report as evidence to inspect, not final proof. The documented calculator run passed self-written checks, while later external checks found remaining defects.
  — <https://habr.com/ru/articles/1115460/>
- Match model size to memory. The project documents a 12B GGUF option for 16 GB Macs and a Qwen3.6-35B-A3B 4-bit MLX option for Macs with 32 GB or more.
  — <https://github.com/abgitdev/LLMmini>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent public community discussion, GitHub issue report, or discussion thread about LLMmini was verified.
- The public repository page identifies a 1.0.0 DMG but did not expose a release timestamp through the available reader.
- The reported calculator results are a first-party case study on one Mac and are not a general performance benchmark.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/abgitdev/LLMmini | abgitdev/LLMmini: Run local language models on an Apple Silicon Mac | 2026-12-04 |
| https://habr.com/ru/articles/1115460/ | Мой ИИ-агент 5 часов писал калькулятор. История одного бесплатного приложения | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:llmmini, thread llmmini-local-ai-agent-mac-app, 3 dated events 2026-12-02 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
