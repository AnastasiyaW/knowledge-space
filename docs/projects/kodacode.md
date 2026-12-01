---
title: "Kodacode: kodacode-releases — Kodacode Releases"
category: "projects"
date: 2026-11-30
tags: ["kodacode", "kodacode-releases", "project"]
aliases: ["Kodacode: kodacode-releases"]
---

# Kodacode: kodacode-releases — Kodacode Releases

Kodacode is an AI coding agent for developers using VS Code, JetBrains, Desktop, or a terminal.

**Development line:** project:kodacode · thread kodacode-releases  
**Last event:** 2026-11-30 · 2 dated since 2026-11-30 · **Researched:** 2026-12-01 · confidence: high

## What it is

Kodacode loads project instructions, tools, MCP servers, extensions, and skills. The CLI marketplace catalog is limited to KodaSkills. It is a local-project agent, but check the marketplace scope before treating it as a general extension registry.

## Development line

- **2026-11-30 — Kodacode 2.0 released with new interface, plugins and skills marketplace.** Koda announced Kodacode 2.0 with a new Desktop interface, a plugin system, and a skills marketplace in the CLI.
- **2026-11-30 — Kodacode 2.0 released with new Desktop interface, plugins, and CLI skills marketplace.** Koda published an announcement saying that Kodacode 2.0 adds a new Desktop interface, a plugin system, and a skills marketplace in the CLI.
- **2026-11-30 — other reporting on this date.**
  - The release's skills marketplace is more specific than a generic catalog. In the CLI, open it with `/skills add`. It uses the public KodaSkills repository, installs to the current workspace or user scope, verifies every downloaded file against catalog checksums, and shares installed skills with IDE plugins and Desktop. (undated; marked v2.0.0) — <https://docs.kodacode.ru/cli/features/marketplace.html>
  - The plugin system keeps chat, projects, subagents, and settings in the Desktop core. Built-in Tasks, Flows, Git, and Browser plugins can be disabled. Third-party plugins can come from the marketplace, a `.kodaplugin` file, or a development folder. (undated; marked v2.0.0) — <https://docs.kodacode.ru/desktop/extending/plugins/index.html>

## What changed

Kodacode 2.0 documents a modular Desktop design. Optional features can be supplied as plugins. The CLI can install catalogued KodaSkills skills to project or user scope and show them to other Koda clients.

## How to use this

1. Open a project in the desired Koda client and sign in. Then make a concrete first request; selected code can provide context in the IDE.
   — <https://docs.kodacode.ru/plugin/first-steps.html>
2. For terminal work, run `koda` from the project directory. It loads project instructions, available tools, MCP servers, extensions, and skills.
   — <https://docs.kodacode.ru/cli/usage/index.html>
3. Install a catalogued skill with `/skills add`. Choose Workspace for the current project or Userspace for all projects, then confirm it with `/skills list`.
   — <https://docs.kodacode.ru/cli/features/marketplace.html>

## Best practices

- Use planning mode before code changes when you want the agent to inspect the project read-only and publish an approach first.
  — <https://docs.kodacode.ru/cli/usage/index.html>
- Keep automatic application of edits disabled when safety matters. Require confirmation for file edits and terminal commands.
  — <https://docs.kodacode.ru/plugin/settings/settings.html>
- Treat a missing workspace skill as a trust or discovery issue first. Use a trusted workspace, check `skills.disabled`, then run `/skills reload`.
  — <https://docs.kodacode.ru/cli/troubleshooting.html>

## Superseded by this

- Guidance to place new marketplace skills in the legacy `.kodacli/skills` directory is obsolete. v2.0.0 installs new skills in `.koda/skills` for project or user scope, while the old directory remains readable for compatibility.
  — <https://docs.kodacode.ru/cli/features/marketplace.html>

## Still unknown

- The official pages consulted label the functionality as v2.0.0 but do not publish an independent calendar release date. 2026-11-30 is retained only as the reviewed event date.
- No qualifying practitioner discussion with a page date was found in the searches performed.
- A similarly named English-language product at kodacode.dev appeared in search results but has conflicting product details and was excluded as a likely different subject.

## Sources

| source | title | read |
|---|---|---|
| https://docs.kodacode.ru/cli/features/marketplace.html | Маркетплейс — Документация KodaCode | 2026-12-01 |
| https://docs.kodacode.ru/desktop/extending/plugins/index.html | Плагины — Документация KodaCode | 2026-12-01 |
| https://docs.kodacode.ru/plugin/first-steps.html | Первые шаги — Документация KodaCode | 2026-12-01 |
| https://docs.kodacode.ru/cli/usage/index.html | Использование CLI — Документация KodaCode | 2026-12-01 |
| https://docs.kodacode.ru/plugin/settings/settings.html | Пользовательские настройки — Документация KodaCode | 2026-12-01 |
| https://docs.kodacode.ru/cli/troubleshooting.html | Решение проблем — Документация KodaCode | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:kodacode, thread kodacode-releases, 2 dated events 2026-11-30 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.