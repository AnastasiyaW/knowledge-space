---
title: "Prusa Research: prusa-research-prusa-mcp-launch — Prusa Research Prusa Mcp Launch"
category: "organizations"
date: 2026-12-04
tags: ["organization", "prusa-research", "prusa-research-prusa-mcp-launch"]
aliases: ["Prusa Research: prusa-research-prusa-mcp-launch"]
---

# Prusa Research: prusa-research-prusa-mcp-launch — Prusa Research Prusa Mcp Launch

Prusa Research’s Prusa MCP is a free beta MCP server that links Claude or ChatGPT to Prusa Connect printers.

**Development line:** organization:prusa-research · thread prusa-research-prusa-mcp-launch  
**Last event:** 2026-12-04 · 4 dated since 2026-11-01 · **Researched:** 2026-12-05 · confidence: high

## What it is

Prusa MCP is Prusa Research’s free beta MCP server for owners of printers in Prusa Connect. It works with Claude, ChatGPT, Claude Code, Antigravity and other streamable-HTTP MCP clients.

It can:

- search Printables
- slice through EasyPrint
- manage print jobs
- read printer status

Slicing uses the account’s daily EasyPrint allowance. Some actions vary by printer model and firmware. It suits supervised prompt-to-print work, not autonomous or geometry-editing workflows.

## Development line

- **2026-11-01 — Prusa Research: prusa-research-prusa-mcp-launch update.** Prusa MCP Terms version 1.0 took effect. They define the service as an MCP server that can read from and act on Prusa Connect, Printables, help content, the e-shop catalogue and, where enabled, printer-ready G-code preparation, on the user’s behalf.
- **2026-11-22 — Prusa Research: prusa-research-prusa-mcp-launch update.** Public coverage described Prusa MCP as a free beta that connects Printables, EasyPrint and Prusa Connect to chat-based model search, slicing, printing and monitoring.
- **2026-12-04 — Prusa Research launches Prusa MCP for LLM-controlled 3D printing.** Prusa Research launched Prusa MCP. It lets ChatGPT, Claude and other LLM chatbots handle 3D printing tasks: model search on Printables, print preparation in EasyPrint, and printer control via Prusa Connect.
- **2026-12-04 — Prusa Research launches Prusa MCP for LLM control of 3D printing.** Prusa Research launched Prusa MCP. It lets ChatGPT, Claude and other LLM chatbots manage 3D printing tasks, combining model search on Printables, print preparation in EasyPrint and printer management in Prusa Connect.
- **2026-12-04 — other reporting on this date.**
  - The release includes a remote streamable-HTTP endpoint at https://mcp.prusa3d.com/mcp. Any printer added to Prusa Connect is supported, but individual actions depend on model and firmware. (undated) — <https://www.prusa3d.com/p/prusa-mcp/>
  - The service prepares models in EasyPrint but does not edit model geometry. Each slice uses the account’s daily EasyPrint slicing allowance. (2026-12-04) — <https://habr.com/ru/articles/1115762/>

## What changed

2026-11-01 — Prusa MCP’s version 1.0 terms took effect. They define the service as an MCP server acting on a user’s Prusa services and connected printers.

Prusa MCP is now presented as a beta remote connector across Printables, EasyPrint and Prusa Connect. Its action set is deliberately limited, not the full Prusa API.

## How to use this

1. Add the remote server URL https://mcp.prusa3d.com/mcp as a connector in an MCP-capable client, using streamable HTTP.
  — <https://www.prusa3d.com/p/prusa-mcp/>
2. Sign in with a Prusa account in the browser. Printer, slicing and filament actions need Prusa Connect.
  — <https://www.prusa3d.com/p/prusa-mcp/>
3. Ask the assistant to find a Printables model, pick the connected printer and material, then review the EasyPrint preparation before printing.
  — <https://www.prusa3d.com/p/prusa-mcp/>
4. Approve the print action. After that, ask the assistant for progress, queue and printer status.
  — <https://www.prusa3d.com/p/prusa-mcp/>

## Best practices

- Keep confirmation prompts on for any action that starts or changes a print. Check that the printer and build surface are clear before approving.
  — <https://www.prusa3d.com/p/prusa-mcp/>
- Supervise the assistant. The service exposes selected actions, not the full Prusa API, and printer-specific capabilities depend on model and firmware.
  — <https://www.prusa3d.com/p/prusa-mcp/>
- Count your EasyPrint slices. Each slice made through Prusa MCP counts toward the daily allowance.
  — <https://www.prusa3d.com/p/prusa-mcp/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Prusa’s public product page gives no beta end date. It also has no complete per-model, per-firmware action matrix.

## Sources

| source | title | read |
|---|---|---|
| https://www.prusa3d.com/p/prusa-mcp/ | Prusa MCP \| Connect Claude or ChatGPT to your Prusa printer | 2026-12-05 |
| https://www.prusa3d.com/p/prusa-mcp/prusa-mcp-terms-and-conditions-2026-11-01/ | Prusa MCP Terms and Conditions | 2026-12-05 |
| https://3druck.com/en/programs/prusa-mcp-with-claude-and-chatgpt-control-prusa-3d-printers-in-chat-25166121/ | Prusa MCP: Control Prusa 3D printers in chat with Claude and ChatGPT | 2026-12-05 |
| https://habr.com/ru/articles/1115762/ | Prusa выпустила MCP для управления 3D-принтерами с помощью LLM | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** organization:prusa-research, thread prusa-research-prusa-mcp-launch, 4 dated events 2026-11-01 → 2026-12-04.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
