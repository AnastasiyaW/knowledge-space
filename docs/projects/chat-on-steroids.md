---
title: "Chat On Steroids: chatgpt-codex-workaround — Chatgpt Codex Workaround"
category: "projects"
date: 2026-11-29
tags: ["chat-on-steroids", "chatgpt-codex-workaround", "project"]
aliases: ["Chat On Steroids: chatgpt-codex-workaround"]
---

# Chat On Steroids: chatgpt-codex-workaround — Chatgpt Codex Workaround

Chat On Steroids is a desktop workspace for ChatGPT users who need local development tools.

It provides approved-file access, terminal commands, browser and desktop capabilities, MCP connectors, workers, and long-task controls. It uses a ChatGPT conversation rather than invoking Codex directly, so account model, usage, and context limits still apply. Use it as an independent local integration, not as a supported way to evade service limits.

**Development line:** project:chat-on-steroids · thread chatgpt-codex-workaround  
**Last event:** 2026-11-29 · 2 dated since 2026-11-28 · **Researched:** 2026-11-30 · confidence: high

## What it is

Chat On Steroids is a desktop workspace for ChatGPT users who need local development tools. It provides approved-file access, terminal commands, browser and desktop capabilities, MCP connectors, workers, and long-task controls. It uses a ChatGPT conversation rather than invoking Codex directly, and account model, usage, and context limits still apply. Use it as an independent local integration, not as a supported way to evade service limits.

## Development line

- **2026-11-28 — Release of chat-on-steroids to use ChatGPT as Codex.** A developer shared chat-on-steroids, an open-source project that turns ChatGPT into Codex to bypass Codex rate limits for Plus subscribers.
  - The same-day first-party release is v2.1.56. It is a maintenance release for stuck-turn handling, model-selection reliability, short-answer recovery, long-recording loading, files, Git commits, and workers. It is not documented as a new official Codex integration or a rate-limit expansion. (2026-11-28) — <https://github.com/totec448-spec/chat-on-steroids/releases>
  - Current first-party documentation says that the product uses a ChatGPT conversation rather than invoking Codex directly. ChatGPT Work and Codex share usage limits, while model availability, usage, and context limits still apply. (undated) — <https://github.com/totec448-spec/chat-on-steroids>
- **2026-11-29 — Chat On Steroids: chatgpt-codex-workaround update.** v2.1.57 added Linux window-reachability handling, safer macOS/Linux filename handling, an uploaded-file rename fix, signal-derived command exit statuses, and a browser identity field for the browser tool. (found in research)

## What changed

The reviewed release is v2.1.56, a maintenance release for turn recovery, model selection, long recording performance, files, Git commits, and workers. Its current documentation narrows the earlier framing: the app uses ChatGPT conversations, not direct Codex invocation, and is not intended to bypass usage limits, account restrictions, or safety controls.

## How to use this

1. Install the package for the operating system and CPU, then open Settings → Setup.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>
2. Load the companion browser extension, pair it, choose where ChatGPT runs, and sign in.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>
3. Select a project folder and explicitly choose the file and command permissions available to ChatGPT.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>
4. Create the documented tunnel and restricted OpenAI API key, connect them, then add the displayed Core MCP server in ChatGPT.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>
5. Choose a project and model, then start the task from the application.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>

## Best practices

- Read the responsible-use notice before connecting. Browser automation, local recording, and MCP access do not override provider terms, usage limits, safety decisions, or workspace rules.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>
- Keep project folders and capabilities narrowly approved. The documented Core connector separates approved files, patches, terminal work, plans, and workers from optional desktop and plugin connectors.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/tool-surface.md>
- Leave the local control API disabled unless a local monitoring workflow needs it. Processes that can read the user-data folder can read recorded chat material when the API is enabled.
  — <https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md>
- Use stable releases for normal work. The project describes Canary builds as unsupported and potentially broken.
  — <https://github.com/totec448-spec/chat-on-steroids/releases>

## What practitioners say

- One practitioner reported that an upstream ChatGPT conversation-history restriction paused automatic recovery. The report recommends waiting for the upstream retry window instead of repeatedly reloading. (2026-10-12)
  — <https://github.com/totec448-spec/chat-on-steroids/issues/1355>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The exact relationship between the reviewed intake wording and the v2.1.56 release is inferred from their shared date. The first-party release notes do not call v2.1.56 the project's initial release.
- The Chinese implementation source is a downstream fork based on upstream v2.0.9, so it is not evidence for current upstream feature parity.
- Whether a particular ChatGPT account or workspace can use custom MCP applications depends on its provider configuration and rules.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/totec448-spec/chat-on-steroids | totec448-spec/chat-on-steroids | 2026-11-30 |
| https://github.com/totec448-spec/chat-on-steroids/releases | Releases · totec448-spec/chat-on-steroids | 2026-11-30 |
| https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/setup.md | Setup and reference | 2026-11-30 |
| https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/tool-surface.md | Model-facing tool surface | 2026-11-30 |
| https://github.com/totec448-spec/chat-on-steroids/issues/1355 | ChatGPT conversation-history limit pauses CoS automatic recovery | 2026-11-30 |
| https://github.com/yangxijia111/chat-on-steroids/blob/main/README.md | yangxijia111/chat-on-steroids README | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:chat-on-steroids, thread chatgpt-codex-workaround, 2 dated events 2026-11-28 → 2026-11-29.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:6cb4aaf01086f03e89477fff8ec214e3a7d311333349a6396f3d9e58406273d3 -->
# Chat On Steroids makes ChatGPT a local MCP coding workspace

Chat On Steroids is a desktop and browser companion for ChatGPT users who need local files, terminal tools, persistent workers and long-task controls.

### Usage and practices

- Install the desktop app for the supported platform and open its setup flow. [Source](https://github.com/totec448-spec/chat-on-steroids)
- Choose the project folder and access level before exposing local tools to a chat. [Source](https://github.com/totec448-spec/chat-on-steroids)
- Create the tunnel and custom MCP app in ChatGPT, then connect the local Core service. [Source](https://github.com/totec448-spec/chat-on-steroids)
- Start a ChatGPT conversation, select the available model and send the task. Use workers only for independent work. [Source](https://github.com/totec448-spec/chat-on-steroids)
- After a tool-surface upgrade, refresh or recreate the MCP app when needed. Start a new conversation so it receives the current schema. [Source](https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/tool-surface.md)
- Grant access only to the folders and capabilities required for the task. The Core connector separates approved-file access from other tool boundaries. [Source](https://github.com/totec448-spec/chat-on-steroids/blob/main/docs/tool-surface.md)
- Treat it as an independent beta. Check provider and workspace rules before connecting a real project. It provides no extra model access and does not bypass usage limits. [Source](https://github.com/totec448-spec/chat-on-steroids)
- Keep Core and Plugins on different OpenAI Secure Tunnel IDs. If tools disappear after setup, reconnect, refresh the ChatGPT apps and test in a new chat. Older chats can retain an old tool list. [Source](https://github.com/totec448-spec/chat-on-steroids/issues/1401)

### What practitioners say

- A Chinese practitioner’s review finds the ChatGPT subscription route useful for local agent work but more brittle than direct API tools because it depends on maintaining a Chrome session. It recommends weighing the account-policy risk before using automation on an important account. (2026-09-24) [Source](https://blog.mushroom.cv/blog/chat-on-steroids-chatgpt-local-mcp-multi-agent/)

### Additional evidence

- 2026-11-30: The nearest stable build was v2.1.57, released on 2026-11-29. It fixed Linux window reachability, invalid or backslash-containing filenames, uploaded-file rename handling and reporting commands killed by a signal. It was not a new Codex integration or a quota bypass. [Source](https://github.com/totec448-spec/chat-on-steroids/releases)

### Subsequent developments

- 2026-12-01: A canary build based on commit 6488f3d was published after v2.1.57. The project calls it a test build, says it is not a release and does not offer it as an automatic update. [Source](https://github.com/totec448-spec/chat-on-steroids/releases)

### Limits and open questions

- The repository does not establish the project’s current provider-policy compliance. Custom MCP-app availability and account restrictions vary by ChatGPT plan and workspace.
- No first-party source dated exactly 2026-11-30 described a versioned product release. The closest stable build is v2.1.57 from 2026-11-29.
- Public sources do not independently verify the account-blocking risk described in the reviewed event label.

<!-- Retained base: 6b07645ab3138ca006667bb301ec514e06dc28b7; article blob: ecf85a6d4117551eafd8d04dbc38d88abcc31192 -->
