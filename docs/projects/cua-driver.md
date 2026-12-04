---
title: "Cua Driver: cua-driver-antigravity-mcp-integration — Cua Driver Antigravity Mcp Integration"
category: "projects"
date: 2026-12-03
tags: ["cua-driver", "cua-driver-antigravity-mcp-integration", "project"]
aliases: ["Cua Driver: cua-driver-antigravity-mcp-integration"]
---

# Cua Driver: cua-driver-antigravity-mcp-integration — Cua Driver Antigravity Mcp Integration

Cua Driver is a local computer-use tool for Antigravity users who need agents to operate macOS, Windows, or Linux applications.

**Development line:** project:cua-driver · thread cua-driver-antigravity-mcp-integration  
**Last event:** 2026-12-03 · 2 dated since 2026-12-03 · **Researched:** 2026-12-04 · confidence: medium

## What it is

Cua Driver exposes GUI control through an MCP server, reads the accessibility tree, and checks actions with screenshots. It works across macOS, Windows, and Linux. Gemini 4 Argon through Antigravity requires Google AI Ultra, while direct API use requires a paid Gemini API tier. Use it for supervised desktop automation with explicit permissions and narrow tool access.

## Development line

- **2026-12-03 — Cua Driver released as computer-use option for Antigravity via Google AI Studio guide.** A Google AI Studio guide prepared with partners presents Cua Driver, which lets AI agents control operating system GUIs in the background across macOS, Windows, and Linux. It connects to Antigravity as a local MCP server without writing code.
- **2026-12-03 — Cua Driver released as computer-use integration guide for Antigravity via MCP.** A Google AI Studio partner guide presents Cua Driver as a tool for controlling macOS, Windows, and Linux graphical interfaces in the background. It uses the accessibility tree and screenshots to verify actions. It connects to Antigravity as a local MCP server without writing code.
- **2026-12-03 — other reporting on this date.**
  - The integration guide identifies the Antigravity model as Gemini 4 Argon (\`gemini-4-argon\`), says Antigravity is limited to Google AI Ultra subscribers, and specifies Cua Driver 0.35.2 or later on macOS. (undated) — <https://cua.ai/docs/cua-driver/guides/gemini>
  - The documented Antigravity CLI setup writes the local MCP entry to \`~/.gemini/config/mcp\_config.json\`. The command \`agy mcp add cua-driver "$\(command -v cua-driver\)" mcp\` registers a stdio server. Print mode rejects tools outside the allow list. (undated) — <https://cua.ai/docs/cua-driver/guides/gemini>

## What changed

Cua Driver is documented as a local MCP tool layer for Antigravity and other agent harnesses. It keeps GUI access separate from the model and agent loop.

## How to use this

1. Install Cua Driver and grant the operating-system permissions required for computer use.
  — <https://cua.ai/docs/cua-driver/guides/gemini>
2. Register the local MCP server with Antigravity by running \`agy mcp add cua-driver "$\(command -v cua-driver\)" mcp\`, then confirm it with \`agy mcp list\`.
  — <https://cua.ai/docs/cua-driver/guides/gemini>
3. Start Antigravity, select Gemini 4 Argon, and give it a task that restricts the agent to Cua Driver tools and names the target application.
  — <https://cua.ai/docs/cua-driver/guides/gemini>
4. For a managed setup, run \`cua-driver mcp-config --client antigravity\`, apply its configuration, and restart the client.
  — <https://cua.ai/docs/cua-driver/guides/connect-your-agent>

## Best practices

- Prefer accessibility-element actions and take a fresh window-state snapshot after every change. Use pixel coordinates only when the accessibility tree lacks the needed control.
  — <https://cua.ai/docs/cua-driver/what-is-computer-use>
- Keep the MCP allow list narrow. In Antigravity print mode, tools outside the allow list are denied because interactive approval is unavailable.
  — <https://cua.ai/docs/cua-driver/guides/gemini>
- For unattended work, use a separate macOS account or VM. Exclude purchases, messages, deletions, and credentials from the task scope.
  — <https://cua.ai/docs/cua-driver/guides/gemini>
- Use \`--dry-run\` before connecting an existing agent. Avoid \`--replace\` unless intentionally switching away from another Cua Driver installation.
  — <https://cua.ai/docs/cua-driver/guides/connect-your-agent>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public documentation pages examined do not expose publication dates, so their additions cannot be independently tied to an exact vendor publication moment.
- The two reviewed records describe closely overlapping material from the same date. Public evidence supports treating them as two facets of one Antigravity integration announcement rather than separate releases.
- No qualified Simplified Chinese source about this integration was found in the executed search.

## Sources

| source | title | read |
|---|---|---|
| https://cua.ai/docs/cua-driver/guides/gemini | Computer use with Gemini | 2026-12-04 |
| https://cua.ai/docs/cua-driver/guides/connect-your-agent | Connect your agent | 2026-12-04 |
| https://cua.ai/docs/cua-driver/what-is-computer-use | What is computer use | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** project:cua-driver, thread cua-driver-antigravity-mcp-integration, 2 dated events 2026-12-03 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.