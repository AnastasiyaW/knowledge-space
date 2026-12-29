---
title: "Freehand"
category: "projects"
date: 2026-12-07
tags: ["freehand", "freehand-agent-harness-release", "project"]
aliases: ["Freehand"]
---

# Freehand

Freehand is a local agent harness for developers, built on a roughly 200-word prompt and one Bash interface.

**Development line:** project:freehand · thread freehand-agent-harness-release  
**Last event:** 2026-12-07 · 3 dated since 2026-12-01 · **Researched:** 2026-12-08 · confidence: medium

## What it is

Freehand gives the model a roughly 200-word runtime prompt, one Bash interface, editable context, and token, cost, and time metering. It is alpha software. It has no sandbox and no approval prompt, so commands run with the user's permissions. It suits isolated evaluation with frontier models. It does not suit running untrusted work without containment.

## Development line

- **2026-12-01 — Freehand update.** The Freehand preprint was submitted to arXiv. It describes the minimal harness design and its evaluation protocol.
- **2026-12-07 — Microsoft publishes Freehand, a minimal-rule agent harness.** The linked report dated 2026-12-07 says Microsoft authors introduced Freehand. The harness gives the model only a bash shell, its own memory, and a cost counter, with a roughly 200-word system prompt. The post claims higher quality and lower cost than vendor harnesses across 11 configurations. It says the code is released under the MIT license. The accompanying paper is titled 'The Bitter Lesson Comes to Agent Harnesses'.
- **2026-12-07 — Microsoft Research presents Freehand minimal harness for AI agents.** Microsoft Research researchers introduced Freehand, a minimalist harness that lets models choose tools and strategy with few predefined rules. In their tests it outperformed vendor harnesses \(Codex, Claude Code, Gemini CLI\) across 11 configurations.
- **2026-12-07 — other reporting on this date.**
  - The paper specifies the comparison: five domains, three frontier model families, and 11 settings. Its authors report a 5.1-point average score increase, 49% lower cost, and 17–62% longer runtimes for the compared first-party harnesses in a controlled rerun. (2026-12-01) — <https://arxiv.org/abs/2612.02442>
  - The paper narrows the broad performance claim. On all three lower-tier models, the first-party harnesses led Freehand by 5.1 to 6.7 points. (2026-12) — <https://microsoft.github.io/FreeHand/>
  - The paper says Freehand outscores Codex, Claude Code, and Gemini CLI in all 11 settings. First-party harnesses win again with lower-tier models. (2026-12-01) — <https://arxiv.org/abs/2612.02442>

## What changed

2026-12-01 — the authors submitted the Freehand preprint. It defines the harness as a shell, model-managed memory, and a resource meter.

The public release put the implementation under the MIT license and documented terminal, web, and desktop interfaces. The reported advantage holds only in the evaluated frontier-model settings. First-party harnesses did better with lower-tier models.

## How to use this

1. On macOS or Linux, or Linux under WSL2, install Freehand with the installer or the freehand-ai Python package.
  — <https://github.com/microsoft/FreeHand/blob/main/README.zh-CN.md>
2. Authenticate with the selected provider, change into the target project directory, and start an interactive session with freehand.
  — <https://github.com/microsoft/FreeHand>
3. Use freehand -c to resume a local session, freehand -p for a headless prompt, or freehand web for the browser interface.
  — <https://github.com/microsoft/FreeHand>

## Best practices

- Run untrusted code in a container or virtual machine with scoped credentials, because Freehand has no sandbox or approval prompt.
  — <https://github.com/microsoft/FreeHand/blob/main/README.zh-CN.md>
- Use a frontier model for the documented minimal-harness workflow. With a lower-tier model, evaluate a first-party harness instead.
  — <https://arxiv.org/abs/2612.02442>
- Load repository instructions and project skills only from folders you trust.
  — <https://github.com/microsoft/FreeHand/blob/main/README.zh-CN.md>

## What practitioners say

- A community discussion raises a production concern. Editable history and unrestricted shell access can weaken auditability and security boundaries, unless external isolation and tamper-proof logging supply those controls. (2026-12-08)
  — <https://www.reddit.com/r/artificial/comments/1ye5icg/microsoft_paper_finds_that_frontier_agents_score/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The performance figures come from the authors' preprint, not an independent replication.
- The public material does not show how Freehand performs under a production compliance, approval, or auditability regime.
- Native Windows support is described as forthcoming. Check the supported platforms before deployment.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/microsoft/FreeHand | GitHub - microsoft/FreeHand | 2026-12-08 |
| https://github.com/microsoft/FreeHand/blob/main/README.zh-CN.md | FreeHand/README.zh-CN.md at main · microsoft/FreeHand · GitHub | 2026-12-08 |
| https://microsoft.github.io/FreeHand/ | Freehand: The Bitter Lesson Comes to Agent Harnesses | 2026-12-08 |
| https://arxiv.org/abs/2612.02442 | Freehand: The Bitter Lesson Comes to Agent Harnesses | 2026-12-08 |
| https://www.reddit.com/r/artificial/comments/1ye5icg/microsoft_paper_finds_that_frontier_agents_score/ | Microsoft paper finds that frontier agents score higher at lower cost when the harness gives them only a shell and stops deciding for them. | 2026-12-08 |

## Agent brief {#agent-brief}

- **Subject:** project:freehand, thread freehand-agent-harness-release, 3 dated events 2026-12-01 → 2026-12-07.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:76ff80bafb322c59329f69e2cd067efebfb01a86d4b73924283f31807d4f7de6 -->
## 2026-12-09 — Microsoft releases FreeHand, a minimal open-source agent harness

FreeHand is an MIT-licensed agent harness with one Bash tool. The model manages its own context. It runs in a terminal, a browser or a desktop app, and it has no built-in sandbox.

## 2026-12-09 — FreeHand provides a minimal harness for frontier models

FreeHand uses a short runtime description, one Bash interface and editable session context. Its documentation says conventional harnesses can suit weaker models better.

## 2026-12-09 — FreeHand documents isolated execution for agent commands

FreeHand runs commands with the user's permissions and has no built-in sandbox. The project advises containers or virtual machines for untrusted code.

### Usage and practices

- Install FreeHand on macOS or Linux, or use its CLI and web interface under WSL2. Sign in with ChatGPT, OpenAI, Anthropic or a compatible provider. [Source](https://github.com/microsoft/FreeHand)
- Change into the project directory, then run `freehand` for an interactive terminal session, `freehand -c` to continue, `freehand -p` for headless work, or `freehand web` for the browser interface. [Source](https://github.com/microsoft/FreeHand)
- Use the desktop preview only if its unsigned preview-build limits and platform support are acceptable. It shares sessions and settings with the terminal client. [Source](https://github.com/microsoft/FreeHand)
- Use a frontier model. The project's own results say conventional harnesses can do better with weaker models. [Source](https://github.com/microsoft/FreeHand)
- Run untrusted code in a container or virtual machine. FreeHand has no sandbox and no confirmation prompt, and its commands inherit your permissions. [Source](https://github.com/microsoft/FreeHand)
- Treat repository instructions and skills as untrusted input, unless the working directory is trusted. [Source](https://github.com/microsoft/FreeHand)

### What practitioners say

- One practitioner building FreeHand mode for Pi found that transcript edits can disrupt prompt caching. Their extension leaves that feature out and uses Pi context-management plugins instead. (2026-12-06) [Source](https://www.reddit.com/r/PiCodingAgent/comments/1ydnipt/pifreehand_a_pi_extension_implementing_microsofts/)
- Practitioners report that a Bash-only loop can work well for capable models. They recommend external isolation such as bubblewrap, because minimal tool exposure is not a security boundary. (2026-12-07) [Source](https://www.reddit.com/r/LocalLLaMA/comments/1ydlsv6/freehand_an_interesting_agent_harness_from/)

### Additional evidence

- 2026-12-09: The revised paper puts numbers on the comparison. Across 11 settings it reports a 5.1-point average lead over each model family's first-party harness, at 45% lower cost. It also reports that first-party harnesses win again with lower-tier models. [Source](https://arxiv.org/abs/2612.02442)
- 2026-12-09: The project documentation names the three tested frontier model families as GPT-6-astra, Claude Opus 5.5 and Gemini 4 Carbon. It lists five benchmark domains. [Source](https://github.com/microsoft/FreeHand)
- 2026-12-09: The v0.1.4 preview release fixes a web-interface token exposure caused by host-wide cookies. It recommends that web and desktop users upgrade. [Source](https://github.com/microsoft/FreeHand/releases/)

### Subsequent developments

- 2026-12-03: FreeHand v0.1.0 Preview was the first public release. It shipped the minimal runtime, ChatGPT, OpenAI and Anthropic-compatible providers, terminal and browser interfaces, and an unsigned desktop preview. [Source](https://github.com/microsoft/FreeHand/releases/)

### Superseded guidance (retained for history)

- 2026-12-09: The web interface stored its access token in a cookie shared across ports on the host. [Source](https://github.com/microsoft/FreeHand/releases/)

### Limits and open questions

- The vendor's benchmark and cost claims have not been independently reproduced here.
- The current desktop application is still preview software. Native Windows desktop support is not documented as available.

<!-- Retained base: a454e6cc7ef504a4d0272a9e244d8289a0efea7b; article blob: 2e9b6c752078ca1b4cbe35474d3e8c68de3abec8 -->

<!-- live-update:5742c684a577841c22bc6cc789dc10ca601f3127d47437af15537236581ebf19 -->
## 2026-12-12 — Freehand open-source minimal agent harness for frontier models

Freehand is an open-source minimal agent harness for frontier models. It comes from Microsoft Research, Xi'an Jiaotong University, Zhejiang University, and Fudan University. The paper is "Freehand: The Bitter Lesson Comes to Agent Harnesses."

What it gives the model:

- A system prompt of roughly 200 words, with no behavioral workflow.
- A single bash tool.
- Context the model manages itself, with no automated compaction.
- A per-turn meter for context size, tokens, cost, and elapsed time.

The benchmark covers 11 comparison settings in 5 domains and 3 frontier model families. Freehand was compared with Codex, Claude Code, Gemini CLI, OpenCode, Pi, and DeepSeek Harness. Runtime was 17% to 62% shorter. Cost was 49% lower.

## 2026-12-12 — Freehand minimal bash-only harness benchmarked against baseline harnesses

Microsoft Research, Xi'an Jiaotong University, Zhejiang University, and Fudan University published Freehand. The paper is "Freehand: The Bitter Lesson Comes to Agent Harnesses."

Freehand gives frontier models a prompt of roughly 200 words, a single bash tool, self-managed context, and per-turn telemetry for context size, tokens, cost, and elapsed time.

The evaluation covers 5 domains and 3 frontier model families. Freehand was tested against OpenCode, Pi, and DeepSeek Harness, as well as native harnesses. Execution was 17% to 62% faster. Cost dropped 49%.

### Usage and practices

- Use Freehand with frontier models, not weaker ones. Weaker models lean on the structured workflows, specialized tools, and memory-compaction guardrails of native harnesses. [Source](https://arxiv.org/abs/2612.02442)
- Give capable models a minimal setup: a prompt of about 200 words, one general-purpose bash tool, self-managed context, and per-turn telemetry (context size, tokens, cost, elapsed time). Skip hardcoded workflows, fixed timeouts, and automatic context truncation. [Source](https://github.com/microsoft/FreeHand)

### Additional evidence

- 2026-12-12: The paper title is "Freehand: The Bitter Lesson Comes to Agent Harnesses." The institutions are Microsoft Research, Xi'an Jiaotong University, Zhejiang University, and Fudan University. The harness has a roughly 200-word system prompt with no behavioral workflow, a single bash tool, model-managed context without automated compaction, and a per-turn meter for context size, tokens, cost, and elapsed time. [Source](https://github.com/microsoft/FreeHand)
- 2026-12-12: The benchmark covers 5 domains and 3 frontier model families. OpenCode, Pi, and DeepSeek Harness join Codex, Claude Code, and Gemini CLI as baselines. Runtime is 17% to 62% shorter and cost is 49% lower. Initial summaries said ~45%. [Source](https://arxiv.org/abs/2612.02442)
- 2026-12-12: Same paper title. The three Chinese universities are named alongside Microsoft Research. The interface is a prompt of about 200 words, a single bash tool, self-managed memory, and per-turn metering of context size, tokens, cost, and elapsed time. [Source](https://github.com/microsoft/FreeHand)
- 2026-12-12: The evaluation spans 5 domains and 3 frontier model families. It includes OpenCode, Pi, and DeepSeek Harness alongside native harnesses. It reports 17% to 62% faster execution and 49% cost reduction, against ~45% in initial summaries. [Source](https://arxiv.org/abs/2612.02442)

### Limits and open questions

Installation steps, CLI flags, supported model APIs, and README instructions are not verified. Direct page fetching was not allowed, and the search summaries did not show command syntax.

Per-domain task lists and individual model scores could not be checked against the full arXiv paper. Neither could the reason for the gap between the ~45% cost-reduction figure in initial summaries and the 49% figure in the Chinese-language search summary.

Some page URLs on dair.ai, huggingface.co, microsoft.com, github.io, and youtube.com were hidden behind grounding redirects, so they are not verified. No verifiable Simplified Chinese primary source was found. No independent community discussion (GitHub issues, forums, Reddit, Hacker News, or blogs) was found either.

<!-- Retained base: 03ad2f4000f7cfdef985192b9b2d3229356e7fe0; article blob: 1e7704fd7964c94ee8df3ae97f5ae7fb6c24cbee -->
