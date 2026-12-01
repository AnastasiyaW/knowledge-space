---
title: "Daybreak: daybreak-government-access — Daybreak Government Access"
category: "projects"
date: 2026-11-30
tags: ["daybreak", "daybreak-government-access", "project"]
aliases: ["Daybreak: daybreak-government-access"]
---

# Daybreak: daybreak-government-access — Daybreak Government Access

Daybreak is OpenAI’s cybersecurity suite for engineering and security teams using Codex.

**Development line:** project:daybreak · thread daybreak-government-access  
**Last event:** 2026-11-30 · 2 dated since 2026-06-22 · **Researched:** 2026-12-01 · confidence: high

## What it is

Daybreak covers repository scanning, threat modeling, finding validation, proposed patches, and authorized defense testing. Daybreak Blue and Red are separate access tiers. Standard plugin scans do not require either tier. Use the plugin for security workflows, but keep people responsible for validating findings and approving code changes.

## Development line

- **2026-06-22 — Daybreak: daybreak-government-access update.** OpenAI announced an update to the Codex Security plugin for defensive workflows. It added deep scans, recent-change review, threat models, validation evidence, attack-path tracing, and codebase-specific patches for review. (found in research)
- **2026-11-30 — Daybreak becomes available as a Codex plugin.** The recorded link says Daybreak is now available as a Codex plugin. Vulnerability scanning in Codex therefore no longer requires Daybreak Blue or Red. The post cites OpenAI’s updated Daybreak page, which says the Daybreak and Defense Factory plugins work out of the box with standard repository vulnerability scanning.
  - The public page defines the scope. The Daybreak plugin runs in Codex. Defense Factory is a feature inside that plugin for scanning repositories. Standard scans do not require Daybreak Blue or Red. This rules out reading Defense Factory as a separate plugin or assuming that the plugin requires those access tiers. (undated) — <https://openai.com/ru-RU/daybreak/>

## What changed

Daybreak now presents the Codex plugin as the starting point for security workflows. Defense Factory handles repository scanning inside the plugin. Standard scans do not require Daybreak Blue or Red access.

## How to use this

1. Install the Daybreak plugin in Codex, select a project folder, start the prepared scan prompt, and review the findings and proposed changes.
  — <https://openai.com/ru-RU/daybreak/>
2. For connected GitHub repositories, enable the repositories for Codex Security. Wait for its initial threat-model and history scan, then review findings, validation details, and proposed patches.
  — <https://help.openai.com/en/articles/20001107-codex-security>
3. For approved Daybreak access in interactive Codex CLI, run \`/daybreak\`. For a headless run, add \`-c daybreak=true\` to the specific command.
  — <https://help.openai.com/en/articles/20001607-using-daybreak-in-codex-cli>

## Best practices

- Start with a small repository set and a dedicated reviewer group before widening rollout.
  — <https://help.openai.com/en/articles/20001107-codex-security>
- Inspect and refine the editable threat model as the deployment context becomes clearer.
  — <https://help.openai.com/en/articles/20001107-codex-security>
- Review generated patch pull requests through the normal review process. Use Codex Code Review to reduce regression risk.
  — <https://help.openai.com/en/articles/20001107-codex-security>
- For automation, verify that \`daybreak=true\` reaches the actual Codex process and is not overridden by another command-line setting.
  — <https://help.openai.com/en/articles/20001607-using-daybreak-in-codex-cli>

## What practitioners say

- One practitioner reported a temporary Daybreak Blue availability failure in Codex CLI. Disabling Daybreak restored ordinary CLI use until access was restored later that day. (2026-11-07)
  — <https://community.openai.com/t/daybreak-blue-access-unavailable-without-notice-blocking-codex-cli/1413757>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The reviewed Daybreak page is undated. It supports the reported 2026-11-30 state, but does not prove when the plugin first became available.
- Availability, model eligibility, and billing depend on the account, workspace, API project, and access tier.

## Sources

| source | title | read |
|---|---|---|
| https://openai.com/ru-RU/daybreak/ | Daybreak \| OpenAI для кибербезопасности | 2026-12-01 |
| https://help.openai.com/en/articles/20001107-codex-security | Codex Security \| OpenAI Help Center | 2026-12-01 |
| https://help.openai.com/en/articles/20001607-using-daybreak-in-codex-cli | Using Daybreak in Codex CLI \| OpenAI Help Center | 2026-12-01 |
| https://openai.com/index/daybreak-securing-the-world/ | Daybreak: Tools for securing every organization in the world \| OpenAI | 2026-12-01 |
| https://help-lb.openai.com/zh-hans-cn/articles/20001107-codex-security | Codex 安全 \| OpenAI Help Center | 2026-12-01 |
| https://community.openai.com/t/daybreak-blue-access-unavailable-without-notice-blocking-codex-cli/1413757 | Daybreak Blue access unavailable without notice, blocking Codex CLI | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:daybreak, thread daybreak-government-access, 2 dated events 2026-06-22 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.