---
title: "Juice 1: juice-1-launch — Juice 1 Launch"
category: "projects"
date: 2026-12-04
tags: ["juice-1", "juice-1-launch", "project"]
aliases: ["Juice 1: juice-1-launch"]
---

# Juice 1: juice-1-launch — Juice 1 Launch

Juice-1 is a design model for web pages and app screens, with an API and MCP integration for coding agents.

**Development line:** project:juice-1 · thread juice-1-launch  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: medium

## What it is

Juice-1 is for teams that build web pages and application screens. It comes with a playground, an API that generates HTML, and an MCP/skill integration for coding agents. One request returns up to four design directions. It accepts images and earlier generations as references. Use it to get a design direction, then check and implement the UI in the product codebase.

## Development line

- **2026-12-04 — Juice-1 AI site and app generator launched.** Juice-1 is a neural network that generates websites and applications, built by a former Anthropic developer's team. The announcement claims 92% of its pages pass an internal anti-'slop' design test, against 67% for the nearest competitor. It says the product is now available to all users.
  - The launch includes a research-preview app where users can copy generated code and use community designs as references. The vendor positions the model as a design skill that other models call. (undated) — <https://tryjuice.ai/manifesto>
  - The coding-agent integration is a Streamable HTTP MCP server with OAuth 2.1. It exposes tools for generation, retrieval, sharing, cancellation, deletion, model listing and accounts. (undated) — <https://tryjuice.ai/platform/docs/agents>
  - The 92% and 67% figures are the vendor's own evaluation result. A secondary Chinese report says the 92% is the share judged free of slop by the team's own judge model. It is not a share of designer votes, and it is not an independently reproducible comparison. (2026-12-05) — <https://xabcnews.com/articles/33ff7d2d-bd1f-467f-9b02-dfb5358dc741>

## What changed

Juice-1 launched with a research-preview app, an API and an MCP/skill integration for coding agents. It is positioned as a design component inside an existing agent workflow, not as a replacement for the agent.

## How to use this

1. Try a prompt in the Playground. You see the output without writing code or configuring an API key.
  — <https://tryjuice.ai/platform/docs/quick-start>
2. For application use, create an API key in the dashboard and keep it on the server. Then submit a generation request and retrieve the completed HTML.
  — <https://tryjuice.ai/platform/docs/quick-start>
3. For an agent workflow, connect the Juice MCP endpoint and complete the browser OAuth. Then ask the coding agent to get a Juice design before it builds the implementation.
  — <https://tryjuice.ai/platform/docs/agents>

## Best practices

- Give the model concrete product facts, required content and audience constraints, not a generic request for a page.
  — <https://tryjuice.ai/platform/docs/agents>
- Attach logos, screenshots or other image references and state the role of each in the prompt. Use finished generation IDs to keep the visual direction of a flow.
  — <https://tryjuice.ai/platform/docs/generations>
- Use an Idempotency-Key when retrying creation requests. Retry only transient failures: network errors, 500, 503, or a 429 after Retry-After.
  — <https://tryjuice.ai/platform/docs/errors-and-limits>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The vendor documentation we read is undated. The December 4 launch date comes from the launch event itself, not from a timestamp on the vendor pages.
- No independent, reproducible evaluation method and no public weights download were found in the sources used.
- No direct practitioner discussion suitable for a community view was found.

## Sources

| source | title | read |
|---|---|---|
| https://tryjuice.ai/ | Juice | 2026-12-05 |
| https://tryjuice.ai/manifesto | Manifesto · Juice | 2026-12-05 |
| https://tryjuice.ai/platform/docs/agents | Build with your agent · Docs · Juice Platform | 2026-12-05 |
| https://tryjuice.ai/platform/docs/quick-start | Quick start · Docs · Juice Platform | 2026-12-05 |
| https://tryjuice.ai/platform/docs/generations | Generations · Docs · Juice Platform | 2026-12-05 |
| https://tryjuice.ai/platform/docs/errors-and-limits | Errors & limits · Docs · Juice Platform | 2026-12-05 |
| https://xabcnews.com/articles/33ff7d2d-bd1f-467f-9b02-dfb5358dc741 | Juice-1 做网页：自家评测称 92% 没有 AI 味 | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:juice-1, thread juice-1-launch, 1 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
