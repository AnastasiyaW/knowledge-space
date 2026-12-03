---
title: "OpenAI Daybreak: daybreak-civilian-defense — Daybreak Civilian Defense"
category: "projects"
date: 2026-12-02
tags: ["daybreak-civilian-defense", "openai-daybreak", "project"]
aliases: ["OpenAI Daybreak: daybreak-civilian-defense"]
---

# OpenAI Daybreak: daybreak-civilian-defense — Daybreak Civilian Defense

OpenAI Daybreak is a cybersecurity suite for approved defenders using Codex tools or approved models.

**Development line:** project:openai-daybreak · thread daybreak-civilian-defense  
**Last event:** 2026-12-02 · 3 dated since 2026-08-10 · **Researched:** 2026-12-03 · confidence: high

## What it is

Daybreak helps approved defenders investigate vulnerabilities, validate exposure, and prepare patches. It includes Defense Factory, Red Team, Blue access for common defensive work, and Red access for specialist cyber models. Access is limited to authorized internal work, and teams remain responsible for reviewing and deploying fixes. Use it as a governed layer alongside existing scanners and security controls, not as an autonomous remediation system.

## Development line

- **2026-08-10 — OpenAI Daybreak: daybreak-civilian-defense update.** OpenAI expanded Daybreak into Blue for common authorized defensive workflows and Red for advanced authorized research. It also made GPT-5.6-Cyber available through Red. OpenAI reported a 95.0% completion rate on its internal advanced-cybersecurity evaluation for GPT-5.6-Cyber, compared with 57.3% for GPT-5.5-Cyber.
- **2026-09-03 — OpenAI Daybreak: daybreak-civilian-defense update.** OpenAI introduced Daybreak for Frontline Defenders and committed $1 billion to subsidized access, training, technical support, and partnerships. It said thousands of defenders across 2,000 approved organizations and workspaces already used Daybreak.
- **2026-12-02 — GoDaddy uses OpenAI Daybreak for security work.** GoDaddy reports using OpenAI Daybreak to speed up code review and vulnerability triage, strengthen red teaming, and add security testing to product development.
  - GoDaddy uses an AI-assisted penetration-testing platform that automatically tests every new product or major enhancement. It uses Blue for developer code review and vulnerability triage, and Red for attacker-perspective testing. Teams decide where automation may act and which decisions require human judgment. (2026-12-02) — <https://openai.com/business/customer-stories/godaddy/>

## What changed

2026-08-10 — OpenAI introduced the Blue and Red trusted-access tiers and GPT-5.6-Cyber for approved advanced security research. 2026-09-03 — Daybreak for Frontline Defenders added a $1 billion commitment for subsidized access, training, technical support, and partnerships for essential-service defenders.

## How to use this

1. Confirm that the systems, data, and accounts are yours to operate, or that you have explicit authorization. Choose Blue for most defensive workflows and request Red only for specialist, closely governed work.
  — <https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access>
2. In Codex, start with the Daybreak plugin. Use Defense Factory to scan a repository, investigate findings, and review proposed fixes. Standard scans do not require Blue or Red approval.
  — <https://openai.com/daybreak/>
3. For API workflows, have the approved organization owner enable Daybreak on a named non-default project. Use that project’s API key and set the compatible \`access\_programs.cyber\` value in Responses API requests.
  — <https://developers.openai.com/api/docs/guides/daybreak>
4. Keep existing scanners and controls in the workflow. Validate findings and patches, then let your team decide what to deploy.
  — <https://openai.com/daybreak/>

## Best practices

- Start with Daybreak Blue for ordinary defensive work. Move to Red only when Blue cannot support the authorized workflow and the organization receives separate approval.
  — <https://openai.com/daybreak/>
- Enable access only for internal API projects and internal ChatGPT or Codex users. Do not use Daybreak for customer-facing, downstream, or third-party workflows.
  — <https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access>
- Treat model output as evidence for review. Test proposed patches, optionally validate that an authorized exploit path is blocked, and keep human approval for deployment.
  — <https://openai.com/daybreak/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The 95.0% and 57.3% completion figures come from OpenAI internal-evaluation results, not an independent benchmark.
- No dated community discussion with enough evidence to characterize practitioner views was found in the research performed.

## Sources

| source | title | read |
|---|---|---|
| https://openai.com/business/customer-stories/godaddy/ | How GoDaddy brings OpenAI Daybreak into everyday security work | 2026-12-03 |
| https://openai.com/daybreak/ | Daybreak: Frontier Intelligence for Cyber Defense | 2026-12-03 |
| https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access | OpenAI Daybreak - Trusted Access | 2026-12-03 |
| https://developers.openai.com/api/docs/guides/daybreak | Use Daybreak in the Responses API | 2026-12-03 |
| https://openai.com/index/expanding-daybreak-as-the-cyber-defense-window-narrows/ | Expanding Daybreak as the Cyber Defense Window Narrows | 2026-12-03 |
| https://openai.com/index/daybreak-for-frontline-defenders/ | Daybreak for Frontline Defenders: $1B to protect essential services | 2026-12-03 |
| https://help.openai.com/zh-hans-cn/articles/20001258-openai-daybreak-trusted-access | OpenAI Daybreak：可信访问 | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** project:openai-daybreak, thread daybreak-civilian-defense, 3 dated events 2026-08-10 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.