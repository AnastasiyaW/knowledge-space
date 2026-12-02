---
title: Grok Build
category: projects
date: 2026-07-16
tags: [grok-build, project]
aliases: ["Grok Build"]
---

# Grok Build

**Development line:** `project:grok-build` · thread `grok-build`  
**Last event:** 2026-07-16 · 1 dated since 2026-07-16 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Grok Build is a terminal AI coding agent for software work.

- Codebase editing: reads and edits project files.
- Shell execution: runs shell commands.
- Web search: searches the web for technical information.
- Task management: handles long tasks through a full-screen TUI, headless CLI, or ACP.

Documentation names grok-4.6 as the powering model and permits custom-model configuration.
The released binary is the practical entry point; the Apache-2.0 source is open for inspection and local builds, but xAI accepts no external contributions.

## Development line

- **2026-07-16 — Grok Build public repository reference.** On 2026-07-16, the Grok Build thread referenced xAI’s public Grok Build GitHub repository. This creates a dated public source reference for the project, though we have not researched the repository contents or the message’s exact context.

## What changed

- **2026-05-25** — Grok Build entered early beta as a terminal coding agent with plan review, hooks, skills, MCP support, subagents, headless mode, and ACP.
- **2026-06-11** — Grok Build added a built-in plugin marketplace with commit-pinned remote plugin installs.
- **2026-07-15** — Grok Build’s Rust CLI/TUI and agent runtime were published as open source, with local-first custom inference documented.
- **2026-07-16** — Grok Build v0.2.102 added per-session minimal/fullscreen flags, `/jump`, a timeline sidebar, remote permission configuration, and improved login/session behavior.
- **2026-07-23** — Grok Build added generated, reusable workflows for background multi-agent orchestration.
- **2026-08-19** — Grok Build expanded a separate web/mobile app-building surface to every plan, with publishing, sharing, GitHub export, secrets, and connectors.

## How to use this

From 2026-07-16, treat the linked xAI GitHub repository as the starting public reference for Grok Build. Verify its contents before relying on any implementation details.

1. Install the released binary for your platform, then run `grok --version`.
  — <https://github.com/xai-org/grok-build>
2. Enter the target repository and run `grok`. Authenticate in the browser or supply an API key in a non-browser environment.
  — <https://docs.x.ai/build/overview>
3. Start complex work in Plan mode. Review or edit the plan, approve execution, and inspect the resulting diffs.
  — <https://x.ai/news/grok-build-cli>
4. Automate a bounded prompt with `grok -p`. Use streaming JSON when another program consumes the result.
  — <https://docs.x.ai/build/overview>
5. Configure model, project permissions, plugins, and MCP sources deliberately. Run `grok inspect` to verify the configuration actually loaded.
  — <https://docs.x.ai/build/settings>

## Best practices

- Keep Ask as the initial permission mode and use Plan mode for reviewable changes. Do not confuse Auto or Always-approve with a replacement for plan review.
  — <https://docs.x.ai/build/features/permissions>
- Run untrusted repositories with a strict sandbox and narrow permission rules. Add explicit denies for `.env`, private keys, and other credential paths because built-in profiles do not permanently protect them.
  — <https://docs.x.ai/build/features/sandbox>
- Use `grok inspect` after changing configuration so active instruction, skill, plugin, hook, MCP, and model sources stay visible.
  — <https://docs.x.ai/build/settings>
- Treat third-party plugins as executable code and install only sources you have reviewed. Marketplace pinning verifies a selected revision, but it does not make third-party code endorsed or safe.
  — <https://github.com/xai-org/plugin-marketplace>

## Superseded by this

- 2026-07-15 — Guidance that the Grok Build harness was unavailable for source inspection or local compilation is obsolete; xAI published the CLI/TUI and agent-runtime source.
- 2026-08-19 — The Early Beta access restriction for the web/mobile app-building surface is obsolete; xAI states that surface is available on every plan. This does not establish identical access terms for the terminal CLI.

## Still unknown

- The requested event_findings and new_events fields are not available in the supplied response schema. The dated event’s additions are represented in what_changed: the July 15 open-source announcement and the July 16 v0.2.102 changelog entry.
- Grok Build names two connected but operationally different surfaces: the GitHub repository covers the terminal coding agent, while the August announcement describes a web/mobile app builder that can export projects to GitHub and continue in the terminal. xAI does not document their exact shared implementation lineage.
- The August announcement describes the web/mobile Early Beta as limited to SuperGrok Heavy, whereas the May terminal-CLI launch described early-beta access for SuperGrok and X Premium Plus. We should not treat the access policies as one historical entitlement.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/xai-org/grok-build | xai-org/grok-build | 2026-09-05 |
| https://x.ai/news/grok-build-cli | Introducing Grok Build | 2026-09-05 |
| https://x.ai/news/grok-plugin-marketplace | Grok Build Plugin Marketplace | 2026-09-05 |
| https://x.ai/news/grok-build-open-source | Grok Build is Now Open Source | 2026-09-05 |
| https://x.ai/build/changelog | Grok Build Changelog | 2026-09-05 |
| https://x.ai/news/workflows | Workflows in Grok Build | 2026-09-05 |
| https://x.ai/news/grok-build-for-everyone | Grok Build on web and mobile | 2026-09-05 |
| https://docs.x.ai/build/overview | Grok Build: SpaceXAI's Coding Agent | 2026-09-05 |
| https://docs.x.ai/build/settings | Grok Build Settings | 2026-09-05 |
| https://docs.x.ai/build/features/permissions | Grok Build Permissions | 2026-09-05 |
| https://docs.x.ai/build/features/sandbox | Grok Build Sandbox | 2026-09-05 |
| https://github.com/xai-org/plugin-marketplace | xai-org/plugin-marketplace | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:grok-build`, thread `grok-build`, 1 dated events 2026-07-16 → 2026-07-16.
- **Practical note:** From 2026-07-16, practitioners should treat the linked xAI GitHub repository as the starting public reference for Grok Build and verify its contents before relying on any implementation details.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:7c5b7cd6da769053cbeec480a1b5a091a71b677e387f6cf11ef23c45fd4c77fe -->
## 2026-12-01 — Grok Build combines Cursor desktop and terminal coding tools

Grok Build combines Cursor’s desktop coding app with a terminal UI built on Cursor’s agent harness. Existing IDE, agent-session and third-party-model workflows remain available.

## 2026-12-01 — Grok Build opens rebuilt Agents Window beta

Grok Build introduces a rebuilt Agents Window in open beta. The vendor says it uses less memory and is 3x more responsive. Broader rollout is planned for coming weeks.

## 2026-12-01 — Grok Build keeps third-party models in its terminal UI

Grok Build’s terminal UI supports Anthropic, Google and open models. It also adds workflows, memory, agent messaging and session migration commands. Public sources reviewed do not confirm the reported pricing details.

## 2026-12-01 — Grok Build retains existing Cursor workflows

Grok Build keeps the former Cursor IDE, agent sessions and third-party-model experience while adding a companion terminal UI. Public sources reviewed do not confirm the reported pricing details.

### Usage and practices

- Install or open Grok Build. Use the desktop app for the existing IDE and agent-session workflow, or launch the grok terminal UI for terminal work. [Source](https://grok.com/news/cursor-is-now-grok-build)
- For terminal migration, run /import-claude to import Claude Code settings. Use /resume-claude or /resume-codex to continue prior sessions. [Source](https://grok.com/news/cursor-is-now-grok-build)
- Open Settings → Usage to inspect the weekly shared allowance, product-level consumption and reset time. [Source](https://docs.grok.com/grok/faq)
- For collaborative work, create a shared Project so team members and their agents use shared context. Use the open-beta Agents Window only after confirming that it suits the team workflow. [Source](https://grok.com/news/cursor-is-now-grok-build)
- Change Slack, GitHub, Linear, Jira and similar integration mentions from @Cursor to @Build by 2026-12-07. Existing command-line and API automation that calls agent remains unchanged. [Source](https://grok.com/news/cursor-is-now-grok-build)
- Check Settings → Usage before buying extra capacity. The allowance is shared across Grok products, and the documentation recommends a higher plan instead of repeated top-ups for recurring overage. [Source](https://docs.grok.com/grok/faq)
- Review privacy settings after the rename update. One user reported that a legacy privacy setting changed to a training-enabled option, while another responder did not reproduce it. This is a user report, not confirmed vendor-wide behavior. [Source](https://www.reddit.com/r/cursor/comments/1yavrcg/cursor_update_to_grok_build_auto_changed_privacy/)

### What practitioners say

- One user reported that updating from Cursor to Grok Build changed a legacy privacy setting to a training-enabled option. A reply said the change did not occur for them, so the report is unconfirmed and warrants a settings check. (2026-12-02) [Source](https://www.reddit.com/r/cursor/comments/1yavrcg/cursor_update_to_grok_build_auto_changed_privacy/)

### Additional evidence

- 2026-12-01: The public announcement dates the formal consolidation to 2026-11-30. It says the desktop app’s core IDE, agent sessions and third-party models remain unchanged, and that the terminal product now uses Cursor’s agent harness. It also confirms that external @Cursor mentions change to @Build on 2026-12-07, while command-line and API automation using agent remains unchanged. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The supported responsiveness figure is 3x, not 3.3x. The vendor describes the Agents Window as open beta, says it was rearchitected with worker threads and no longer rests on VS Code internals, and says broader rollout will take place in coming weeks. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The formal announcement supports third-party Anthropic, Google and open-model access in the terminal. It does not state the reported free-tier limits, $8 entry price, $30 Premium threshold or separate-request fees. Those commercial details remain unverified from the public sources reviewed. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The formal announcement supports third-party Anthropic, Google and open-model access in the terminal. It does not state the reported free-tier limits, $8 entry price, $30 Premium threshold or separate-request fees. Those commercial details remain unverified from the public sources reviewed. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The announcement says the rewritten Agents Window is in open beta, uses less memory, is 3x more responsive and will roll out more broadly in coming weeks. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The announcement states terminal support for Anthropic, Google and open models, plus workflows, dynamic memory, agent-to-agent messaging, and /import-claude, /resume-claude and /resume-codex. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The announcement says the new Agents Window uses less memory and is 3x more responsive. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-12-01: The announcement lists workflows, dynamic memory, agent-to-agent messaging, and the /import-claude, /resume-claude and /resume-codex migration commands. [Source](https://grok.com/news/cursor-is-now-grok-build)

### Subsequent developments

- 2026-11-30: Grok Build formally brought Cursor’s desktop app and the existing Grok Build TUI under one coding-product brand. The desktop Agents Window entered open beta. [Source](https://grok.com/news/cursor-is-now-grok-build)

### Superseded guidance (retained for history)

- 2026-12-07: Using @Cursor to invoke the coding agent in supported collaboration integrations is obsolete from 2026-12-07. @Build replaces it, while existing agent command-line and API automations remain valid. [Source](https://grok.com/news/cursor-is-now-grok-build)
- 2026-06-01: Separate daily limits by Grok product were replaced by a shared weekly paid-usage pool during the June 2026 rollout. [Source](https://docs.grok.com/grok/faq)

### Limits and open questions

- The reviewed public sources do not confirm the reported $8 and $30 pricing, free-tier request limits or separate request fees.
- The reviewed event date is 2026-12-01, while the formal public announcement is dated 2026-11-30. The public documentation does not establish a distinct 2026-12-01 product release.
- The precise scope and cause of any privacy-setting migration remain unconfirmed. The available evidence is a single user report with a non-reproducing reply.

<!-- Retained base: 97de04404b58553fdbbf0ef16637c39724ebff21; article blob: 15d81e2496c38d9ce337c65082ebd9748270705b -->
