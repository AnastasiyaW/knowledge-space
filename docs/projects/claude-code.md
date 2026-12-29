---
title: Claude Code
category: projects
tags: [claude-code, claude-code-billing, project]
aliases: ["Claude Code"]
---

# Claude Code

**Development line:** `project:claude-code` · thread `claude-code`  
**Events:** 2 dated, 2026-02-22 → 2026-05-13 · **Researched:** 2026-09-04 · confidence: medium

## What it is

Claude Code is a developer agent that reads and changes a codebase, runs commands and helps take a change to a verifiable result. — it explores code, fixes bugs, writes tests and runs checks; — it works with Git: commits, branches and pull requests; — it connects external data and tools through MCP; — it is available in the CLI, Desktop, VS Code, JetBrains and Web. Limitation: it requires Pro, Max, Team, Enterprise, Console or a supported cloud provider; the free Claude.ai plan does not include access. Verdict: use it as an agent in a repository with explicit checks, not as a replacement for review and CI.

## Development line

- **2026-02-22 — Claude Code gains desktop-oriented automation capabilities.** On 2026-02-22, a linked report indicated that Claude Code gained desktop-oriented functionality intended to automate a greater portion of development work. The dated link identifies this as a product-development event, but does not establish the exact feature set or release conditions.
- **2026-05-13 — Reports describe a Claude Code-related unexpected-charge incident.** On 2026-05-13, linked reports described an alleged Claude Code-related incident involving unexpected charges and an Anthropic API key in a project context. The available links do not establish the cause, scope, or remediation, so this is retained as a reported user-impact event pending research.

## What changed

The Claude Code development line expanded the terminal agent to several work surfaces and made the choice of authentication method part of cost control. — 2026-02-22: the desktop line was announced with a preview of a local app, comments on diffs, monitoring of GitHub PRs, CI fixes and automatic merge after green tests. — 2026-05-13: it is important to separate two cost mechanisms: a closed defect in v2.1.119 on macOS, where a `HERMES.md` line in a recent commit message routed Max usage into extra usage, and the documented priority of `ANTHROPIC_API_KEY` over the OAuth subscription. — Found today, primary source: on 2026-08-17–21, v2.1.234–v2.1.239 added the research-preview `/design`, device cards for Remote Control and `ANTHROPIC_DEFAULT_MODEL`; the current documentation confirms the CLI, Desktop, Web and IDE surfaces. Limitation: no exact number of the fixing release for `HERMES.md` is published, and the February desktop chronology is not confirmed by a primary note. Verdict: for the current process, rely on the documentation for surfaces, authentication and updates, and use the historical incidents as a check on risks.

## How to use this

After the 2026-02-22 report, practitioners should evaluate desktop automation controls before relying on them in development workflows. The 2026-05-13 reports are not sufficient to prescribe a verified billing or API-key mitigation; research must establish the cause before operational guidance changes.

1. Install Claude Code by the standard method for your platform and check the installation with `claude --version` or `claude doctor`.
  — <https://code.claude.com/docs/en/getting-started>
2. Open the repository directory, run `claude`, sign in and give it a limited task with an expected result.
  — <https://code.claude.com/docs/en/overview>
3. In an unfamiliar project, start with an overview, then ask for the relationships between components and a trace of the execution flow you need.
  — <https://code.claude.com/docs/en/common-workflows>
4. For a multi-step or unclear change, first use plan mode, review the plan, then assign the implementation and the running of checks.
  — <https://code.claude.com/docs/en/best-practices>
5. Before an unattended or `-p` run, check `/status`; if the subscription should be used, make sure there is no `ANTHROPIC_API_KEY` in the environment.
  — <https://code.claude.com/docs/en/authentication>

## Best practices

- Give the agent a check it can run: a test, build, lint or screenshot; require an actual result, not a claim of success.
  — <https://code.claude.com/docs/en/best-practices>
- For large changes, separate explore, plan, implement and commit; for a one-line obvious change, no plan is needed.
  — <https://code.claude.com/docs/en/best-practices>
- Keep `CLAUDE.md` short: commands, non-standard rules, tests and architectural decisions; move situational instructions into skills.
  — <https://code.claude.com/docs/en/best-practices>
- Limit permissions with allowlist rules and a sandbox, and keep sensitive actions in Manual mode.
  — <https://code.claude.com/docs/en/best-practices>
- Check the active sign-in method: `ANTHROPIC_API_KEY` takes precedence over the OAuth subscription, and in non-interactive `-p` it is always applied if set.
  — <https://code.claude.com/docs/en/authentication>
- For API spending, use `/usage` as an estimate, and Console Usage as the source of final billing.
  — <https://code.claude.com/docs/en/costs>

## Superseded by this

- Before 2026-02-22: the model "Claude Code is terminal-only" is outdated; today Desktop, IDE and Web are officially supported alongside the CLI.
- 2026-04-25: the description of `HERMES.md` as the current mandatory workaround is outdated — the issue was closed and affected users were promised compensation; the exact fixed version still cannot be stated.
- Found today, 2026-09-04: the assumption that a subscription always wins when OAuth sign-in is present is outdated — `ANTHROPIC_API_KEY` has higher priority, and `-p` uses it automatically.

## Still unknown

- The materials of 2026-05-13 describe two different mechanisms: `HERMES.md` in a commit message and the priority of `ANTHROPIC_API_KEY`; the sources do not prove that this is one defect.
- The exact release that fixed the `HERMES.md` defect is not stated on the closed issue page.
- No primary February release note was found confirming the full set of announced desktop features and their exact launch date.

## Sources

| source | title | read |
|---|---|---|
| https://code.claude.com/docs/en/overview | Overview — Claude Code Docs | 2026-09-04 |
| https://code.claude.com/docs/en/getting-started | Advanced setup — Claude Code Docs | 2026-09-04 |
| https://code.claude.com/docs/en/common-workflows | Common workflows — Claude Code Docs | 2026-09-04 |
| https://code.claude.com/docs/en/best-practices | Best practices for Claude Code — Claude Code Docs | 2026-09-04 |
| https://code.claude.com/docs/en/authentication | Authentication — Claude Code Docs | 2026-09-04 |
| https://code.claude.com/docs/en/costs | Manage costs effectively — Claude Code Docs | 2026-09-04 |
| https://code.claude.com/docs/en/whats-new | What's new — Claude Code Docs | 2026-09-04 |
| https://github.com/anthropics/claude-code/issues/53262 | HERMES.md in git commit messages causes requests to route to extra usage billing instead of plan quota — Issue #53262 | 2026-09-04 |
| https://the-decoder.com/anthropic-updates-claude-code-with-desktop-features-that-automate-more-of-the-dev-workflow/ | Anthropic updates Claude Code with desktop features that automate more of the dev workflow | 2026-09-04 |
| https://vc.ru/ai/2897200-bag-v-claude-code-privel-k-spisaniyu-sredstv-iz-za-hermes-md | Anthropic списала $200 сверх тарифа Max 20x из-за HERMES.md в коммите | 2026-09-04 |
| https://www.reddit.com/r/ClaudeAI/comments/1tbaq2d/psa_if_your_project_has_an_anthropic_api_key_in/ | PSA: If your project has an ANTHROPIC_API_KEY in any .env file, Claude Code will silently bill your API account instead of your Max plan | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `project:claude-code`, thread `claude-code`, 2 dated events 2026-02-22 → 2026-05-13.
- **Practical note:** After the 2026-02-22 report, practitioners should evaluate desktop automation controls before relying on them in development workflows. The 2026-05-13 reports are not sufficient to prescribe a verified billing or API-key mitigation; research must establish the cause before operational guidance changes.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:6a771e30c88f0dd8e066689d7b641666c1ec212b8f1608f429289000f1f47033 -->
# Claude Code guide describes a LiteLLM route to ChatGPT subscription models

Claude Code is the client in a LiteLLM route for people using ChatGPT subscription models.

A third-party configuration sends Claude Code requests through a local LiteLLM proxy. It maps Claude model aliases to ChatGPT-backed models. The setup needs proxy configuration and has model-compatibility limits.

### Usage and practices

- Install Claude Code with the native installer or package manager, then run `claude --version` to confirm it. [Source](https://code.claude.com/docs/en/overview)
- Open a project directory and run `claude`. Sign in or use the approved account or provider setup for that surface. [Source](https://code.claude.com/docs/en/overview)
- Describe the outcome, relevant path, symptom, and completion check. Claude Code can inspect files, edit them, and run the check. [Source](https://code.claude.com/docs/en/how-claude-code-works)
- Put persistent repository instructions in `CLAUDE.md`. Add MCP servers, skills, or hooks only when the repository needs those capabilities or workflows. [Source](https://code.claude.com/docs/en/overview)
- Make prompts specific. Name the relevant files, describe the observed symptom, and state what a correct result looks like. [Source](https://code.claude.com/docs/en/best-practices)
- Keep `CLAUDE.md` short. Limit it to information Claude cannot reliably infer from the repository, such as exact validation commands and non-obvious constraints. [Source](https://code.claude.com/docs/en/best-practices)
- Use deterministic hooks, deny rules, sandboxing, and CI for requirements that must always hold. Do not rely only on natural-language instructions. [Source](https://code.claude.com/docs/en/best-practices)
- Keep the LiteLLM proxy bound to localhost. Protect its proxy key and OAuth material because proxy logs can contain session fragments. [Source](https://habr.com/ru/articles/1114168/)

### Subsequent developments

- 2026-08-19: A Claude Code feature request said that third-party LiteLLM endpoints still needed an externally configured `ANTHROPIC_BASE_URL` and authentication environment variables. They did not use the normal `/login` flow. [Source](https://github.com/anthropics/claude-code/issues/87867)

### Additional evidence

- 2026-11-30: The published configuration maps both `claude-sonnet-4-5` and `claude-opus-4-5` aliases to `gpt-6.1-terra`. It maps `claude-haiku-4-5` to `gpt-6-luna`. Available models depend on the ChatGPT plan and LiteLLM version. The setup also needs a local proxy and a system-message conversion patch because Claude Code sends typed system-content blocks. [Source](https://habr.com/ru/articles/1114168/)

### Limits and open questions

- The third-party ChatGPT-subscription route is documented by its author. It was not verified against an official Anthropic support statement or a public repository runtime test.
- Official documentation confirms third-party-provider support on selected surfaces. It does not establish support for this specific ChatGPT-subscription configuration.

<!-- Retained base: 6b07645ab3138ca006667bb301ec514e06dc28b7; article blob: 770f0e4f1a5f51cb30343c7a9945d7a22e193e91 -->

<!-- live-update:a24e494b143df53223abcac21c43e781bea2cb76ae3740443b8a64f078ad9187 -->
# 2026-12-02 — Claude Code was named in an LLVM forum topic as top weekly contributor

Claude Code is a coding tool for project work, named in an LLVM forum topic as top weekly contributor; the index gives no count or attribution method.

### Usage and practices

- Choose a supported surface, install or open Claude Code, authenticate with an eligible Claude subscription or Anthropic Console account, and work in the target project. [Source](https://docs.anthropic.com/en/docs/claude-code/overview)
- Give it the task context and a runnable check. Review the changes and verification output before calling the work complete. [Source](https://docs.anthropic.com/en/docs/claude-code/best-practices)
- Keep project information concise in CLAUDE.md. Give Claude a concrete check, and use hooks, deny rules, or sandboxing for rules without exceptions. [Source](https://docs.anthropic.com/en/docs/claude-code/best-practices)
- Plan complex work before implementation. Use isolated Git worktrees for parallel sessions, and make verification part of the workflow. [Source](https://support.claude.com/zh-CN/articles/14554000-claude-code-%E9%AB%98%E7%BA%A7%E7%94%A8%E6%88%B7%E6%8A%80%E5%B7%A7)

### Additional evidence

- 2026-12-02: LLVM’s public forum index confirms a topic titled “Claude Code is LLVM top weekly contributor.” By the following day, the thread showed 31 replies and 933 views. The accessible public index gives no contribution count or method for attributing commits. [Source](https://discourse.llvm.org/latest)

### Limits and open questions

- The accessible LLVM forum index confirms the topic title, but not the weekly contribution count, ranking methodology, or degree of human review behind individual contributions.
- The dynamic GitHub contributor graph did not yield a dated historical weekly snapshot for this event.

<!-- Retained base: fda589b47ce686e8315e23f314acb0f94335b2f6; article blob: fb1f1a4d49df44adbc9851fd20c0dc739a2c6097 -->
