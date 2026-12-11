---
title: "Codex CLI"
category: "projects"
date: 2026-12-10
tags: ["codex-cli", "codex-cli-config-toml", "project"]
aliases: ["Codex CLI"]
---

# Codex CLI

**Development line:** project:codex-cli · thread codex-cli-config-toml  
**Last event:** 2026-12-10 · 1 dated since 2026-12-10 · **Researched:** 2026-12-11 · confidence: high

## What it is

Codex CLI is OpenAI's terminal coding agent for developers. It runs coding tasks and manages sessions and feature flags. It now also has an interface for ChatGPT Dots, still under development.

The Dot interface covers:

- agent selection
- conversation history
- text and image messages
- replies and reactions
- saved drafts

The `tui_dots` flag is off by default and needs a ChatGPT login. Treat the Dot interface as experimental, source-available functionality until OpenAI documents a supported release.

## Development line

- **2026-12-10 — OpenAI adds Dots support to Codex CLI alpha.** OpenAI added Dots support to the Codex CLI alpha source code. Users reach their personal Dot agent with the /dot command in the terminal, and the source also covers shared Dots. It sits behind the experimental tui_dots feature flag and needs a ChatGPT account sign-in. Supported features: viewing agents, searching and reading message history, sending images, threaded replies, emoji reactions, and keeping drafts across conversations.
  - The commit changes 120 files, with 16,079 additions and 15 deletions. It registers `tui_dots` as an under-development feature, disabled by default, not a stable CLI capability. (2026-12-10) — <https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff>
  - The activation path is explicit: enable `features.tui_dots` in a local Codex session logged in with ChatGPT, then use `/dot` for the primary Dot. The commit supports browsing personal and shared Dots, searching history, image attachments, threaded replies, emoji reactions, keeping the coding thread, and restoring room drafts. (2026-12-10) — <https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff>

## What changed

Codex CLI added an under-development `tui_dots` interface. `/dot` opens a primary Dot, and the agent command center lists personal and shared Dot conversations.

## How to use this

1. Log in to the CLI with ChatGPT, because the Dot implementation is specified for a local Codex session with a ChatGPT login.
  — <https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff>
2. Run `codex features list` and confirm `tui_dots` is available. Codex stores feature-flag changes in `$CODEX_HOME/config.toml`.
  — <https://learn.chatgpt.com/docs/cli/reference>
3. Enable `tui_dots` with the `codex features enable <feature>` workflow, then start an interactive Codex session.
  — <https://learn.chatgpt.com/docs/cli/reference>
4. Enter `/dot` to open the primary Dot, or browse personal and shared Dots from the agent command center. The Dot view handles messages, history, image attachments, replies, reactions and draft recovery.
  — <https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff>

## Best practices

- Run `codex features list` before enabling the integration, and check its maturity stage first. `tui_dots` is still under development and disabled by default in the current source.
  — <https://learn.chatgpt.com/docs/cli/reference>
- Keep the coding thread for code changes and use Dot conversations for coordination or follow-up. The implementation preserves the coding thread when you switch views.
  — <https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff>

## What practitioners say

- Before the integration landed, a practitioner asked for a supported terminal path to send follow-ups to an existing Dot without copying text between interfaces. It shows that continuity between CLI and Dot conversations was a real unmet need. (2026-10-17)
  — <https://github.com/openai/codex/issues/54864>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public source confirms an under-development flag in the current code. No first-party release note or versioned documentation was located that says when a packaged Codex CLI release makes `/dot` available.
- The source says personal and shared Dots. It does not establish the account-plan or business-account entitlement.
- No qualified Simplified Chinese coverage of the Codex CLI Dot integration was found.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/openai/codex/commit/2233acc357b9f60c7076f6873042c5c41d3846ff | Add Dot conversations to the Codex TUI (#66228) · openai/codex@2233acc · GitHub | 2026-12-11 |
| https://github.com/openai/codex/blob/main/codex-rs/features/src/lib.rs | codex/codex-rs/features/src/lib.rs at main · openai/codex · GitHub | 2026-12-11 |
| https://learn.chatgpt.com/docs/cli/reference | Command line options – Codex CLI \| ChatGPT Learn | 2026-12-11 |
| https://github.com/openai/codex/issues/54864 | Support bidirectional communication with an existing ChatGPT dot from Codex CLI · Issue #54864 · openai/codex · GitHub | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:codex-cli, thread codex-cli-config-toml, 1 dated events 2026-12-10 → 2026-12-10.
- **Practical note:** To try the Dot interface, follow the steps in "How to use this". It is under development and off by default.
- **Confidence:** high. The Superseded section currently lists nothing as obsolete.
