---
title: "Openclaw"
category: "projects"
date: 2026-12-09
tags: ["openclaw", "openclaw-guide", "project"]
aliases: ["Openclaw"]
---

# Openclaw

OpenClaw is an open-source, self-hosted AI assistant with a model-agnostic Gateway for chat channels, tools and memory.

**Development line:** project:openclaw · thread openclaw-guide  
**Last event:** 2026-12-09 · 3 dated since 2026-03-23 · **Researched:** 2026-12-10 · confidence: medium

## What it is

OpenClaw is for people and teams that need a model-agnostic Gateway connected to chat channels, local workspaces, memory, tools and optional multi-agent routing. It supports Anthropic, OpenAI, OpenRouter, MiniMax and local models. One Gateway is one trust domain, so it should not be shared by users who are adversarial to each other. Use it when you can administer and isolate the host. It is not a consumer chat app.

## Development line

- **2026-03-23 — Openclaw update.** A public Chinese cybersecurity guidance document treated OpenClaw as a high-privilege agent deployment. It recommended isolation, local-only exposure, least privilege, trusted skills and timely patching.
- **2026-08-27 — Openclaw update.** GitHub documented OpenClaw's growth from a November 2025 weekend project to approximately 388,000 stars, 81,000 forks, and more than 80,000 commits as of August 26. It also described maintainer work on contribution trust and supply-chain security.
- **2026-12-09 — Proactive AI agents spread to mainstream products after OpenClaw.** An overview reports that Peter Steinberger introduced OpenClaw, a proactive AI assistant, in autumn 2025. Large companies then released similar agents, including Gemini Spark \(Google\), Grok Bot \(xAI\), Muse \(Meta\), Dots \(OpenAI\) and Claude Duet \(Anthropic\). The article says these easier-to-start agents reached a broad audience. It raises concerns about dependency, reduced autonomy and anthropomorphism.
  - The article is explicitly an opinion piece, so its list of mainstream counterparts is not evidence of vendor releases. (2026-12-09) — <https://habr.com/ru/articles/1117776/>
  - OpenClaw v2026.12.6 was released at 05:44. Its release page reports 5,134 commits, 3,422 pull requests and 217 contributors. (2026-12-09) — <https://github.com/openclaw/openclaw/releases/>

## What changed

OpenClaw started as a personal assistant experiment. It is now a Foundation-stewarded, model-agnostic local control plane with an always-on Gateway, channel integrations, automation and a current release stream.

## How to use this

1. Install OpenClaw with the platform installer or `npx openclaw@latest`. Run guided onboarding and choose a verified model connection.
  — <https://docs.openclaw.ai/getting-started>
2. If onboarding did not keep the Gateway running, install and start the Gateway service. Confirm health with `openclaw gateway status`.
  — <https://docs.openclaw.ai/getting-started>
3. Open the dashboard and send a first message. Then add only the messaging channels, schedules, skills and agents the workflow needs.
  — <https://docs.openclaw.ai/zh-CN>

## Best practices

- Treat each Gateway as one trust domain. Use separate Gateways for users who do not trust one another.
  — <https://docs.openclaw.ai/help/faq/what-is-openclaw>
- Keep the Gateway bound to loopback and keep authentication on. For remote access, use an authenticated proxy or Tailscale Serve, not an unauthenticated service.
  — <https://docs.openclaw.ai/web>
- Run it on a dedicated device, VM, container or cloud host. Avoid administrator privileges, limit accessible paths and network access, and install only trusted skills.
  — <https://ncc.hust.edu.cn/info/1443/6689.htm>

## What practitioners say

- One practitioner reports that OpenClaw's tools and connectivity remain strong. Proactive behavior needs continuous scheduled jobs and careful filtering, and it can raise model costs. (2026-11)
  — <https://www.reddit.com/r/openclaw/comments/1xqpmh0/how_can_openclaw_be_more_proactive/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The display name includes "openclaw-guide", but the public material reviewed identifies OpenClaw itself. It did not establish a separate project with that name.
- The opinion article's list of mainstream proactive-agent products was not independently verified as a set of releases.

## Sources

| source | title | read |
|---|---|---|
| https://habr.com/ru/articles/1117776/ | Я хочу быть с тобой 24 на 7: как ИИ-агенты захватывают наш разум / Хабр | 2026-12-10 |
| https://github.com/openclaw/openclaw?preview=true1 | GitHub - openclaw/openclaw: The AI that really does things. Any OS. Any Platform. The lobster way. | 2026-12-10 |
| https://docs.openclaw.ai/help/faq/what-is-openclaw | What is OpenClaw? - OpenClaw | 2026-12-10 |
| https://docs.openclaw.ai/getting-started | Getting started - OpenClaw | 2026-12-10 |
| https://docs.openclaw.ai/zh-CN | OpenClaw Docs | 2026-12-10 |
| https://docs.openclaw.ai/web | Web - OpenClaw | 2026-12-10 |
| https://github.com/openclaw/openclaw/releases/ | Releases · openclaw/openclaw · GitHub | 2026-12-10 |
| https://blog.github.com/open-source/maintainers/openclaw-went-viral-meet-the-maintainers-building-and-securing-it/ | OpenClaw went viral. Meet the maintainers building and securing it. - The GitHub Blog | 2026-12-10 |
| https://ncc.hust.edu.cn/info/1443/6689.htm | OpenClaw安全使用实践指南 | 2026-12-10 |
| https://www.reddit.com/r/openclaw/comments/1xqpmh0/how_can_openclaw_be_more_proactive/ | How can OpenClaw be more proactive… : r/openclaw | 2026-12-10 |

## Agent brief {#agent-brief}

- **Subject:** project:openclaw, thread openclaw-guide, 3 dated events 2026-03-23 → 2026-12-09.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
