---
title: Unity CLI
category: projects
date: 2026-07-23
tags: [project, unity-cli, unity-cli-introduction, unity_cli]
aliases: ["Unity CLI"]
---

# Unity CLI

**Development line:** `project:unity-cli` · thread `unity-cli-introduction`  
**Last event:** 2026-07-23 · 1 dated since 2026-07-23 · **Researched:** 2026-09-05 · confidence: medium

## What it is

Unity CLI is a standalone `unity` binary for Unity 6.0 LTS+ and CI. — it installs the Editor and modules; — it opens and maintains projects, licenses and authorization; — with `com.unity.pipeline` it controls a locally running Editor or dev Player and runs commands and C# eval. Limitation: the CLI and Pipeline remain experimental; Pipeline is a separate package and by default works locally. Verdict: for new scripts and CI it replaces the Hub CLI, but the beta version must be pinned and checked against the release notes.

## Development line

- **2026-07-23 — Unity published an announcement about Unity CLI.** On 2026-07-23, Unity published a dated official blog entry concerning Unity CLI. The project-specific official link makes this a material introduction milestone in the Unity CLI history. The sealed evidence does not establish its capabilities, availability, or technical behavior.

## What changed

2026-04-04 — the first public beta provided a single binary for Windows, macOS and Linux, with Editor control, projects, auth and machine-readable output. 2026-04-23 — project creation, changelog viewing and updating to a chosen version appeared. 2026-05-06 — Unity Hub 3.18 began shipping a separate CLI, independent of the desktop Hub. 2026-05-07 — beta.4 added diagnostics, completion and the core Editor and project management commands. 2026-05-21 — service-account auth and `unity pipeline install` made unattended CI and connecting Pipeline standard workflows. 2026-06-04 — `unity eval` and `unity status` added C# eval and monitoring of a connected Editor. 2026-06-16 — licensing and cloning of projects from GitHub, GitLab and Unity Version Control were added. 2026-06-25 — `unity mcp` appeared for agent integrations. 2026-06-30 — the branch moved to 1.0 beta; OAuth and session ID leaks in logs and in JSON/NDJSON output were fixed. 2026-07-16 — a warm interactive `unity shell` appeared. 2026-07-23 — 1.0.0-beta.3 added history, completion, session context and framed NDJSON in the shell. 2026-08-12 — beta.4 added winget/Homebrew and raised the Linux minimum to glibc 2.34. 2026-08-13 — beta.5 stopped sending the name and email from `unity bug`. 2026-08-21 — beta.6 changed the CI-relevant exit codes of `unity bug` and `unity test`. 2026-09-02 — beta.8 replaced the withdrawn beta.7, added a Unity-aware VCS workflow and fixed an incompatibility with the unpublished Pipeline version.

## How to use this

As of 2026-07-23, practitioners should track Unity CLI as an official Unity development line and evaluate it for command-line automation only after confirming its documented capabilities.

1. Install the CLI from the current Unity instructions and check that it is available with `unity --version`.
  — <https://docs.unity.com/en-us/unity-cli/use-unity-cli>
2. Look at the commands with `unity --help`, install a specific Editor version with the needed modules, and check the available module IDs.
  — <https://unity.com/ru/blog/meet-the-unity-cli>
3. Run `unity auth login`, then `unity auth status`; for unattended CI, use the supported service-account authentication.
  — <https://docs.unity.com/ko-kr/unity-cli/unity-cli-reference>
4. Open a project with `unity open <path>`; for terminal-first CI, specify a concrete Editor version rather than an interactive selection.
  — <https://docs.unity.com/en-us/unity-cli/use-unity-cli>
5. To control a running Editor, install `com.unity.pipeline` with `unity pipeline install`, then call `unity command` to get the project's available command set.
  — <https://learn.unity.com/tutorial/6a7e194752fbca26e9ebccbe>
6. For CI, request JSON or NDJSON, process stdout separately from stderr, and check the exit code.
  — <https://unity.com/ru/blog/meet-the-unity-cli>

## Best practices

- Treat `unity --help` of the installed version as the source of truth for flags: the documentation may not contain a recently added command.
  — <https://docs.unity.com/ko-kr/unity-cli/unity-cli-reference>
- In CI, always set the Editor version explicitly: without it, a non-interactive `unity install` fails.
  — <https://docs.unity.com/ko-kr/unity-cli/unity-cli-reference>
- Do not update the Linux runner to beta.4+ without glibc 2.34; for Ubuntu 20.04 and older, Debian 11, RHEL/CentOS 8 and Amazon Linux 2, stay on beta.3.
  — <https://docs.unity.com/ja-jp/unity-cli/release-notes>
- Keep Pipeline on localhost until authentication and network access for remote use have been designed.
  — <https://learn.unity.com/tutorial/6a7e194752fbca26e9ebccbe>
- Update a briefly installed beta.7 to beta.8: beta.7 was withdrawn because of incompatibility with the Pipeline package that was not yet published.
  — <https://discussions.unity.com/t/unity-cli-1-0-0-beta-8-is-rolling-out/1735542>
- Save your changes before `unity close`: neither the regular call nor `--force` saves the work.
  — <https://discussions.unity.com/t/unity-cli-1-0-0-beta-8-is-rolling-out/1735542>

## Superseded by this

- 2026-05-06 — for new scripts, do not choose Hub CLI with `-- --headless` as the main path: the separate Unity CLI is meant for new automation and CI scenarios; Hub CLI is deprecated and minimally supported. https://docs.unity.com/hub/cli-overview
- 2026-09-02 — 1.0.0-beta.7 is not a valid version to update to: the release was withdrawn and replaced by beta.8 because of incompatibility with the required Pipeline package. https://discussions.unity.com/t/unity-cli-1-0-0-beta-8-is-rolling-out/1735542

## Still unknown

- The official documentation still marks Unity CLI as experimental; the GA date and long-term support have not been announced.
- The CLI and `com.unity.pipeline` are different components: without Pipeline, the CLI does not get the control surface for a running Editor or Player.
- The official material linked to the event is dated 2026-07-20, although the event is dated 2026-07-23; beta.3 in the release notes was indeed released on 2026-07-23.
- The official Chinese documentation was checked, but no independent Chinese operational report was found or used for the recommendations.

## Sources

| source | title | read |
|---|---|---|
| https://unity.com/ru/blog/meet-the-unity-cli | Meet the Unity CLI: управлять Unity с терминала | 2026-09-05 |
| https://unity.com/blog/meet-the-unity-cli | Meet the Unity CLI: manage Unity from your terminal | 2026-09-05 |
| https://docs.unity.com/en-us/unity-cli | Unity command-line interface (CLI) | 2026-09-05 |
| https://docs.unity.com/en-us/unity-cli/use-unity-cli | Use the Unity command-line interface (CLI) | 2026-09-05 |
| https://docs.unity.com/zh-cn/unity-cli/use-unity-cli | Use the Unity command-line interface (CLI) | 2026-09-05 |
| https://docs.unity.com/ko-kr/unity-cli/unity-cli-reference | Unity command-line interface (CLI) reference | 2026-09-05 |
| https://docs.unity.com/ja-jp/unity-cli/release-notes | Unity command-line interface (CLI) release notes | 2026-09-05 |
| https://unity.com/unity-hub/release-notes | Unity Hub Release Notes | 2026-09-05 |
| https://docs.unity.com/hub/cli-overview | Command line interface overview | 2026-09-05 |
| https://learn.unity.com/tutorial/6a7e194752fbca26e9ebccbe | Introduction to Unity CLI | 2026-09-05 |
| https://discussions.unity.com/t/unity-cli-1-0-0-beta-6-is-rolling-out/1734486 | Unity CLI 1.0.0-beta.6 is rolling out | 2026-09-05 |
| https://discussions.unity.com/t/unity-cli-1-0-0-beta-8-is-rolling-out/1735542 | Unity CLI 1.0.0-beta.8 is rolling out | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:unity-cli`, thread `unity-cli-introduction`, 1 dated events 2026-07-23 → 2026-07-23.
- **Practical note:** As of 2026-07-23, practitioners should track Unity CLI as an official Unity development line and evaluate it for command-line automation only after confirming its documented capabilities.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
