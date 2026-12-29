---
title: Cursor — Product development
category: organizations
tags: [cursor, organization, product-development]
aliases: ["Cursor"]
---

# Cursor — Product development

**Development line:** `organization:cursor` · thread `product-development`  
**Events:** 2 dated, 2025-05-07 → 2025-12-06 · **Researched:** 2026-09-03 · confidence: medium

## What it is

Cursor is an agent-based development environment for developers who need an assistant inside the repository, not a separate chat. - Agent searches code and the web, reads and edits files, runs commands, and can control a browser. - Instructions are set through Project Rules, User Rules, Team Rules or AGENTS.md; the model can be switched in the current chat. Limit: Agent has no limit on the number of tool calls per task, and the rule recommendation is to keep a rule under 500 lines. Verdict: suitable for managed tasks in code, but the diff and project checks remain the final gate.

## Development line

- **2025-05-07 — Cursor published a student-focused access page.** On 2025-05-07, Cursor published a page at its students URL, indicating a student-focused access or program surface. The dated link alone does not establish the offer’s terms, eligibility, or whether it marked a new launch, so this records the student-access development conservatively.
- **2025-12-06 — Cursor published a Codex model-harness article.** On 2025-12-06, Cursor linked to a blog URL naming a Codex model harness, an X status post, and Cursor’s download page. Taken together, the dated links indicate a product-facing communication about a Codex-related model harness. They do not establish the exact model, capability, release version, or rollout conditions.

## What changed

Cursor: this line shows separate tracks of access and agent runtime. 2025-05-07 — the link led to a student page. The historical terms of that page cannot be recovered; the version found today promises a free start for everyone and points to promotions at campus and online events for wider access. 2025-12-06 — the set of links included a note from 2025-12-04 on refining Agent for GPT-5.1-Codex-Max: tool names were brought closer to shell equivalents, a direct instruction to read lint after substantial edits was added, reasoning traces were kept, and system instructions that conflicted with the user's request were removed. Found today, 2026-09-04 — the current documentation describes a broader platform: Agent, Rules, Skills, MCP, CLI, integrations, review and cloud agents. Verdict: student access and Codex integration are different development branches and must not be treated as one release.

## How to use this

As of 2025-12-06, practitioners should consult Cursor’s current download and model-harness documentation before adopting a Codex-related workflow; the dated links do not establish feature availability or configuration.

1. Download Cursor, sign in to your account and open the working folder; for the first run, pick a small task.
  — <https://cursor.com/docs/get-started/quickstart>
2. Open Agent with Ctrl+I or Cmd+I and first ask it to show the entry points, key modules and the reading order of the repository.
  — <https://cursor.com/docs/get-started/quickstart>
3. If you know which files you need, attach them with @; if you are not sure, do not add random context — Agent will search by itself.
  — <https://cursor.com/docs/agent/prompting>
4. For a change across several files, for research, or for a task that needs agreement, switch to Plan Mode with Shift+Tab and approve the plan before any edits.
  — <https://cursor.com/docs/get-started/quickstart>
5. After the work, review the diff and ask it to run the project's existing checks: tests, typecheck, lint or a local build.
  — <https://cursor.com/docs/get-started/quickstart>
6. Write repeatable repository rules as version-controlled Project Rules in .cursor/rules or as AGENTS.md.
  — <https://cursor.com/docs/rules>

## Best practices

- Give Agent only relevant context: specific files, terminal output, a diff or the browser; extra context blurs the task.
  — <https://cursor.com/docs/agent/prompting>
- Start with a low-risk change, and for multi-module or agreement-dependent work use Plan Mode.
  — <https://cursor.com/docs/get-started/quickstart>
- Do not accept edits unchecked: review the diff and run the real project checks.
  — <https://cursor.com/docs/get-started/quickstart>
- Keep Rules focused, applicable and scoped: up to 500 lines, with examples or links to canonical files; add them after a repeated mistake and commit them to Git.
  — <https://cursor.com/docs/rules>
- Choose Quick review for a small diff, and Deep review for complex logic, security and large refactorings.
  — <https://cursor.com/docs/agent/agent-review>

## Superseded by this

- 2025-05-07: any fixed terms or student discount inferred from the then-current /students link are obsolete for today's decision; the current page guarantees only a free start and points to promotions for expanded access.
- 2025-12-04, quoted by the 2025-12-06 event: the assumption that one neutral prompt/tool set suits all models was replaced by a model-specific Agent setup for Codex. This does not prove that GPT-5.1-Codex-Max is available today.

## Still unknown

- The exact price, eligibility and term of the student offer as of 2025-05-07 are not confirmed by the current page: it is not an archive.
- The X link from the 2025-12-06 event returned no readable text, so it is not used as evidence and may have contained additional context.
- The two events concern the same company, Cursor, but do not form a direct product chain: one is about access for students, the other about an internal Codex integration.
- Check the current availability of GPT-5.1-Codex-Max, and the plan it is available on, before using it or buying.

## Sources

| source | title | read |
|---|---|---|
| https://www.cursor.com/students | Cursor · Students | 2026-09-04 |
| https://cursor.com/blog/codex-model-harness | Improving Cursor’s agent for OpenAI Codex models · Cursor | 2026-09-04 |
| https://cursor.com/download | Cursor · Download | 2026-09-04 |
| https://cursor.com/docs/get-started/quickstart | Quickstart | Cursor Docs | 2026-09-04 |
| https://cursor.com/docs/agent/overview | Overview | Cursor Docs | 2026-09-04 |
| https://cursor.com/docs/agent/prompting | Prompting agents | Cursor Docs | 2026-09-04 |
| https://cursor.com/docs/rules | Rules | Cursor Docs | 2026-09-04 |
| https://cursor.com/docs/agent/agent-review | Agent Review | Cursor Docs | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `organization:cursor`, thread `product-development`, 2 dated events 2025-05-07 → 2025-12-06.
- **Practical note:** As of 2025-12-06, practitioners should consult Cursor’s current download and model-harness documentation before adopting a Codex-related workflow; the dated links do not establish feature availability or configuration.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
