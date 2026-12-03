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

Claude Code — агент для разработчика, который читает и изменяет кодовую базу, выполняет команды и помогает довести изменение до проверяемого результата. — исследует код, исправляет ошибки, пишет тесты и запускает проверки; — работает с Git: commits, ветки и pull requests; — подключает внешние данные и инструменты через MCP; — доступен в CLI, Desktop, VS Code, JetBrains и Web. Ограничение: нужен Pro, Max, Team, Enterprise, Console или поддерживаемый облачный провайдер; бесплатный Claude.ai доступа не даёт. Вердикт: используйте его как агента в репозитории с явными проверками, а не как замену ревью и CI.

## Development line

- **2026-02-22 — Claude Code gains desktop-oriented automation capabilities.** On 2026-02-22, a linked report indicated that Claude Code gained desktop-oriented functionality intended to automate a greater portion of development work. The dated link identifies this as a product-development event, but does not establish the exact feature set or release conditions.
- **2026-05-13 — Reports describe a Claude Code-related unexpected-charge incident.** On 2026-05-13, linked reports described an alleged Claude Code-related incident involving unexpected charges and an Anthropic API key in a project context. The available links do not establish the cause, scope, or remediation, so this is retained as a reported user-impact event pending research.

## What changed

Claude Code — линия развития расширила терминальный агент до нескольких рабочих поверхностей и сделала выбор способа аутентификации частью контроля расходов. — 2026-02-22: desktop-линия была заявлена с preview локального приложения, комментариями к diff, наблюдением за GitHub PR, исправлением CI и автоматическим merge после зелёных тестов. — 2026-05-13: важно разделять два механизма расходов: закрытый дефект v2.1.119 на macOS, где строка `HERMES.md` в недавнем commit message уводила Max-использование в extra usage, и документированный приоритет `ANTHROPIC_API_KEY` над OAuth-подпиской. — Найдено сегодня, первичный источник: 2026-08-17–21 в v2.1.234–v2.1.239 появились research-preview `/design`, карточки устройств для Remote Control и `ANTHROPIC_DEFAULT_MODEL`; текущая документация подтверждает CLI, Desktop, Web и IDE-поверхности. Ограничение: для `HERMES.md` не опубликован точный номер исправляющего релиза, а февральская desktop-хронология не подтверждена первичной заметкой. Вердикт: для текущего процесса опирайтесь на документацию по поверхностям, аутентификации и обновлениям, а исторические инциденты используйте как проверку рисков.

## How to use this

After the 2026-02-22 report, practitioners should evaluate desktop automation controls before relying on them in development workflows. The 2026-05-13 reports are not sufficient to prescribe a verified billing or API-key mitigation; research must establish the cause before operational guidance changes.

1. Установите Claude Code штатным способом для своей платформы и проверьте установку через `claude --version` или `claude doctor`.
  — <https://code.claude.com/docs/en/getting-started>
2. Откройте каталог репозитория, запустите `claude`, пройдите вход и дайте ограниченную задачу с ожидаемым результатом.
  — <https://code.claude.com/docs/en/overview>
3. В незнакомом проекте начните с обзора, затем запросите связи компонентов и трассировку нужного потока выполнения.
  — <https://code.claude.com/docs/en/common-workflows>
4. Для многозадачного или неясного изменения сначала используйте plan mode, проверьте план, затем поручите реализацию и запуск проверок.
  — <https://code.claude.com/docs/en/best-practices>
5. Перед unattended- или `-p`-запуском проверьте `/status`; если должна использоваться подписка, убедитесь, что в окружении нет `ANTHROPIC_API_KEY`.
  — <https://code.claude.com/docs/en/authentication>

## Best practices

- Дайте агенту выполняемую проверку: тест, build, lint или screenshot; требуйте фактический результат, а не заявление об успехе.
  — <https://code.claude.com/docs/en/best-practices>
- Для крупных изменений разделяйте explore, plan, implement и commit; для однострочного очевидного изменения план не нужен.
  — <https://code.claude.com/docs/en/best-practices>
- Держите `CLAUDE.md` коротким: команды, нестандартные правила, тесты и архитектурные решения; ситуативные инструкции переносите в skills.
  — <https://code.claude.com/docs/en/best-practices>
- Ограничивайте разрешения allowlist-правилами и sandbox, а чувствительные действия оставляйте в Manual mode.
  — <https://code.claude.com/docs/en/best-practices>
- Сверяйте активный способ входа: `ANTHROPIC_API_KEY` выше OAuth-подписки, а в неинтерактивном `-p` он применяется всегда, если задан.
  — <https://code.claude.com/docs/en/authentication>
- Для API-расходов используйте `/usage` как оценку, а Console Usage — как источник итогового биллинга.
  — <https://code.claude.com/docs/en/costs>

## Superseded by this

- До 2026-02-22: модель «Claude Code только в терминале» устарела; сегодня официально поддерживаются Desktop, IDE и Web наряду с CLI.
- 2026-04-25: описание `HERMES.md` как текущего обязательного workaround устарело — issue закрыт и затронутым пользователям была обещана компенсация; точную версию исправления всё равно нельзя утверждать.
- Найдено сегодня, 2026-09-04: предположение, что подписка всегда побеждает при наличии OAuth-входа, устарело — `ANTHROPIC_API_KEY` имеет более высокий приоритет, а `-p` использует его автоматически.

## Still unknown

- Материалы от 2026-05-13 описывают два разных механизма: `HERMES.md` в commit message и приоритет `ANTHROPIC_API_KEY`; источники не доказывают, что это один дефект.
- Точный релиз, в котором исправлен `HERMES.md`-дефект, не указан на странице закрытого issue.
- Не найдена первичная февральская release note, подтверждающая весь набор заявленных desktop-функций и их точную дату запуска.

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
