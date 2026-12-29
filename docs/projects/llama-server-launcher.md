---
title: LlamaServerLauncher
category: projects
date: 2026-06-17
tags: [llama-server-launcher, llama-server-launcher-development, llama_server_launcher, project]
aliases: ["LlamaServerLauncher"]
---

# LlamaServerLauncher

**Development line:** `project:llama-server-launcher` · thread `llama-server-launcher-development`  
**Last event:** 2026-06-17 · 1 dated since 2026-06-17 · **Researched:** 2026-09-05 · confidence: high

## What it is

LlamaServerLauncher: a cross-platform .NET 8/Avalonia app for llama.cpp users who need profiles, running several servers and configuring GGUF models through an interface. - selects `llama-server`, a local GGUF or a Hugging Face repo; - configures context, GPU layers, sampling and network access; - monitors `/health`, `/slots`, logs and inference speed; - can download and switch llama.cpp builds. Limitation: a compatible `llama-server` binary is required; the app does not replace the engine itself or the model. Verdict: this is a practical alternative to hand-written llama.cpp command lines when repeatable profiles and observability are needed.

## Development line

- **2026-06-17 — LlamaServerLauncherAvalonia repository was referenced.** On 2026-06-17, the LlamaServerLauncher development line referenced the GitHub repository LlamaServerLauncherAvalonia. The available evidence establishes the repository association but does not establish a release, code change, feature, or usage instruction.

## What changed

2026-06-17 — LlamaServerLauncher was presented as a GUI for launching llama.cpp and local inference instead of manual command-line setup.

## How to use this

As of 2026-06-17, practitioners should consult the LlamaServerLauncherAvalonia repository as the identified source for this development line, while treating its version, capabilities, and setup requirements as unverified until the repository is researched.

1. Download the current binary for your platform from the releases page and run the app.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia#installation>
2. Specify `llama-server` or download llama.cpp from within the app, then choose a GGUF model or a Hugging Face repo/file.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia>
3. Create a profile: set the context, number of GPU layers, port, an API key if needed, and generation parameters; start the server.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia>
4. Wait for the ready state, then copy the OpenAI-compatible base URL `/v1` or a ready-made `curl` command for the client.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia>

## Best practices

- Check the binary through the GitHub provenance attestation and SHA-256: releases are not signed with a code signature.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia#verifying-releases>
- Keep the server on `127.0.0.1` if LAN access is not needed; for network access, set an API key.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia>
- Before launching, check flag support against the chosen llama.cpp build: the app reads `llama-server --help` and marks unsupported options.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia>
- For MCP, note that child servers start with the launcher's rights; enabling MCP restricts localhost CORS unless it is configured explicitly.
  — <https://github.com/pytraveler/LlamaServerLauncherAvalonia/releases>

## Superseded by this

- 2026-08-23 — on Windows, the earlier expectation that child MCP processes may stay alive after the server stops is no longer the default behavior: the server and its descendants are held by a Windows Job Object; an exception is available in the behavior settings.

## Still unknown

- The primary repository confirms the current purpose and later releases, but contains no separate dated release note for 2026-06-17; therefore the details of the initial state are limited to the contemporaneous mention of a GUI for llama.cpp.
- The current README lists capabilities that may have appeared after the last published release, v1.9 of 2026-08-23; the version boundary of each feature was not checked separately.
- 2026-06-17 — An independent mention from the same day clarifies the practical meaning of the original step: it is a GUI for llama.cpp intended for local LLM inference; the source does not state a specific version number ([source](https://2ch.org/ai/res/1633496.html)).
- 2026-06-20 — v1.2 added automatic selection of `-t`, batch/ubatch size, `-ngl`, Flash Attention, tensor overrides and CPU MoE through a series of benchmarks; the implementation was ported to C#/.NET with no Python dependency ([source](https://github.com/pytraveler/LlamaServerLauncherAvalonia/releases)).
- 2026-06-25 — v1.3 added an OpenAI-compatible proxy that loads a profile by the `model` field, supports streaming and unloads the model after an idle timeout; only one model is held in VRAM at a time ([source](https://github.com/pytraveler/LlamaServerLauncherAvalonia/releases)).
- 2026-07-22 — v1.5 added saved benchmarks, a CPU/RAM/GPU/VRAM monitor, reading of GGUF metadata, a readiness check via `/health`, and live metrics via `/slots` and the server log ([source](https://github.com/pytraveler/LlamaServerLauncherAvalonia/releases)).
- 2026-08-23 — v1.9 added profile-based MCP servers via `--mcp-servers-config`, a check of discovered tools before the model is loaded, a Windows Job Object for the child process tree, and prompt runs in benchmarks ([source](https://github.com/pytraveler/LlamaServerLauncherAvalonia/releases)).

## Sources

| source | title | read |
|---|---|---|
| https://github.com/pytraveler/LlamaServerLauncherAvalonia | GitHub - pytraveler/LlamaServerLauncherAvalonia | 2026-09-05 |
| https://github.com/pytraveler/LlamaServerLauncherAvalonia#installation | LlamaServerLauncher installation instructions | 2026-09-05 |
| https://github.com/pytraveler/LlamaServerLauncherAvalonia#verifying-releases | LlamaServerLauncher release verification instructions | 2026-09-05 |
| https://github.com/pytraveler/LlamaServerLauncherAvalonia/releases | LlamaServerLauncher releases | 2026-09-05 |
| https://2ch.org/ai/res/1633496.html | Локальные языковые модели (LLM): Gemma, Qwen, GLM и прочие №242 | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:llama-server-launcher`, thread `llama-server-launcher-development`, 1 dated events 2026-06-17 → 2026-06-17.
- **Practical note:** As of 2026-06-17, practitioners should consult the LlamaServerLauncherAvalonia repository as the identified source for this development line, while treating its version, capabilities, and setup requirements as unverified until the repository is researched.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
