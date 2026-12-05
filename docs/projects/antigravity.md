---
title: "Antigravity: antigravity-pro-subscriber-access — Antigravity Pro Subscriber Access"
category: "projects"
date: 2026-11-29
tags: ["antigravity", "antigravity-pro-subscriber-access", "project"]
aliases: ["Antigravity: antigravity-pro-subscriber-access"]
---

# Antigravity: antigravity-pro-subscriber-access — Antigravity Pro Subscriber Access

## What it is

Antigravity is Google's platform for developers who want agents to handle work in an editor, terminal, or browser.

- IDE for development.
- Parallel-agent manager for running several agents.
- Background tasks for work that continues outside the active session.
- CLI for terminal use.
- Custom skills and integrations.

Personal sign-in supports the Free, Pro, and Ultra plans. Third-party software that accesses Antigravity with its credentials is prohibited by the terms.

Use the official client. Treat an Antigravity service restriction and a full Google-account block as separate things.

**Development line:** project:antigravity · thread antigravity-pro-subscriber-access  
**Last event:** 2026-11-29 · 3 dated since 2025-11-20 · **Researched:** 2026-11-29 · confidence: medium

## Development line

- **2025-11-20 — Antigravity: antigravity-pro-subscriber-access update.** Google introduced Antigravity in public preview as an agent platform with an editor and a separate surface for launching and watching several asynchronous agents. It was free for individuals when announced.
- **2026-11-29 — Users report Google account suspensions after using Antigravity.** The linked report says that developers using Antigravity claim their entire Google accounts, including email, photos, and files, were suspended after identity-verification requests. Google cites a service-rules violation. Some users report four rejected appeals. The post also says that some Russian users moved to Antigravity after Claude bans.
- **2026-11-29 — Google restores one developer's account after an Antigravity-linked antifraud block.** A developer said Google restored an account that had been blocked by an antifraud system rather than for using Antigravity. Other users on Google's developer forum still report whole-account bans and rejected appeals. The situation remains unresolved.
- **2026-11-29 — Other reporting on this date.**
  - A forum post gives more detail on one case. The user changed the account region, installed Antigravity on two personal computers, and lost access to the entire account about two days later. The notice cited suspected bots or multiple accounts. Four appeals received the same rejection about 12 hours later. (2026-11-06) — <https://discuss.ai.google.dev/t/entire-google-account-disabled-after-using-antigravity-4-appeals-rejected/198524>
  - A Chinese analysis linking to the original public reports says that one restored account was sent to an antifraud review after long inactivity and activation of trial access, rather than because of Antigravity use. This is a separate case, not proof of the cause of the other reports. (2026-11-29) — <https://aicoder.com/zh/news/news-20261129-x-discussion-google-account-disabled-after-antigravity-id-verification-logan-kilpatrick-will-fix-5k-likes>

## What changed

Public material separates two states: an Antigravity access restriction for breaking its terms and a separate antifraud block on a Google account. In one widely discussed case, the original claim that Antigravity caused the full account block was publicly rejected after the account was restored.

## How to use this

1. Download and install the application for your operating system, then start it.
  — <https://antigravity.google/docs/cli/getting-started?app=antigravity>
2. Select sign-in in the application and complete browser-based OAuth with a personal Google account on the Free, Pro, or Ultra plan.
  — <https://antigravity.google/docs/install/>
3. On the first launch, choose a work type or skip the choice for the standard Software Engineering configuration. Then accept the terms and configure the data settings.
  — <https://antigravity.google/docs/install/>
4. Create a task in the editor or Manager Surface, review the agent's artifacts, and confirm its result.
  — <https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/>

## Best practices

- For a personal subscription, use the official Antigravity client. Do not give its OAuth access to third-party tools, services, or agent wrappers.
  — <https://antigravity.google/docs/faq?authuser=5>
- To appeal an Antigravity service restriction, send one official appeal. Do not rely on duplicate submissions or a forum post as a review mechanism.
  — <https://discuss.ai.google.dev/t/account-disabled-in-error-requesting-review/202230>
- If the entire Google account is disabled, first check whether the notice refers to the account or to a 403 in Antigravity. These are different states with different appeal channels.
  — <https://xabcnews.com/articles/a72257be-57ce-4c25-89a6-1fc5b22bbe5a>

## What practitioners say

- One user said they changed the account region and installed Antigravity on two personal computers, then received an account block and four rejected appeals. They could not confirm causation. (2026-11-06)
  — <https://discuss.ai.google.dev/t/entire-google-account-disabled-after-using-antigravity-4-appeals-rejected/198524>
- Another user linked the account shutdown to starting Antigravity in a virtual machine. That remains a user hypothesis against a notice about suspected bots or multiple accounts. (2026-11-25)
  — <https://discuss.ai.google.dev/t/entire-google-account-disabled-after-antigravity-use-in-vm-false-bot-flag-requesting-manual-review/205121>

## Superseded by this

- The original assumption in one publicly discussed case that Antigravity verification itself caused the full Google-account block.
  — <https://aicoder.com/zh/news/news-20261129-x-discussion-google-account-disabled-after-antigravity-id-verification-logan-kilpatrick-will-fix-5k-likes>

## Still unknown

- Two forum reports are dated 6 and 25 November, while the input events are dated 29 November. They confirm user complaints but do not establish which case was retold in each input event.
- The report about the restoration and the antifraud cause relies on a secondary Chinese analysis that links to public reports, not on an independent official Google notice.
- The thread groups at least two different subjects under the name Antigravity: an Antigravity service restriction under its terms and a full Google-account shutdown by an antifraud system.

## Sources

| source | title | read |
|---|---|---|
| https://antigravity.google/product/antigravity-2/ | Google Antigravity — Antigravity App | 2026-11-30 |
| https://developers.googleblog.com/build-with-google-antigravity-our-new-agentic-development-platform/ | Build with Google Antigravity, our new agentic development platform | 2026-11-30 |
| https://antigravity.google/docs/cli/getting-started?app=antigravity | Get started \| Google Antigravity Docs | 2026-11-30 |
| https://antigravity.google/docs/install/ | Authenticate \| Google Antigravity Docs | 2026-11-30 |
| https://antigravity.google/docs/faq?authuser=5 | FAQ \| Google Antigravity Docs | 2026-11-30 |
| https://discuss.ai.google.dev/t/entire-google-account-disabled-after-using-antigravity-4-appeals-rejected/198524 | Entire Google Account Disabled After Using Antigravity – 4 Appeals Rejected | 2026-11-30 |
| https://discuss.ai.google.dev/t/entire-google-account-disabled-after-antigravity-use-in-vm-false-bot-flag-requesting-manual-review/205121 | Entire Google Account disabled after Antigravity use in VM \(false bot flag\) — requesting manual review | 2026-11-30 |
| https://discuss.ai.google.dev/t/account-disabled-in-error-requesting-review/202230 | Account Disabled in Error – Requesting Review | 2026-11-30 |
| https://xabcnews.com/articles/a72257be-57ce-4c25-89a6-1fc5b22bbe5a | Antigravity：身份验证还没提交，Google 整号被停用 | 2026-11-30 |
| https://aicoder.com/zh/news/news-20261129-x-discussion-google-account-disabled-after-antigravity-id-verification-logan-kilpatrick-will-fix-5k-likes | X 热议：开发者 Noah 的 Google 账号被停用引发 Antigravity 封号恐慌，Google 的 Varun Mohan 澄清系账号长期闲置加激活试用触发风控、与 Antigravity 无关，账号已恢复 | 2026-11-30 |

## Agent brief {#agent-brief}

- **Subject:** project:antigravity, thread antigravity-pro-subscriber-access, 3 dated events 2025-11-20 → 2026-11-29.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:6ee7bd427a8e9dd3be894744c5b13d3eff911c7f308e551ea8eae418c6e3d1cf -->
## 2026-12-01 — Antigravity terms distinguish supported delegation from credential reuse

Current Google terms allow the unmodified Antigravity harness to run through supported interfaces, including as a tool or subagent. They prohibit external credential use, runtime bypasses, raw-proxy use, and pooled or resold entitlements.

## 2026-12-01 — Google details Antigravity orchestration, swarms, and Remote Agents

Google says Orchestrator switches between Gemini 4 Carbon and Hydrogen. `/swarm` coordinates isolated workers and verifier agents. Remote Agents run in cloud environments. Google reports 19% faster Terminal-Bench 4.0 completion with 24% less quota.

### Usage and practices

- For persistent remote work, sign in with an eligible personal Google AI Pro or Ultra account. Open antigravity.google.com, create a remote project, attach a repository or files, and start a conversation. [Source](https://antigravity.google/docs/remote-agents)
- From the CLI, start a cloud session with `agy --remote-agent`. Attach repositories or files to the remote project because the agent cannot read the local directory automatically. [Source](https://antigravity.google/docs/remote-agents)
- When work splits cleanly by files, packages, or questions, run `/swarm <task>`. Follow the workers and verifier on the board, then review the changes. [Source](https://antigravity.google/docs/swarm)
- If another harness invokes Antigravity, leave the official harness unmodified. Use supported interfaces or headless mode instead of passing Antigravity credentials into third-party software. [Source](https://antigravity.google/terms?authuser=1)
- Set remote-agent permissions before assigning work. The documentation says the default remote preset is `always-proceed (turbo)`. Stricter presets request review for sensitive actions or every command. [Source](https://antigravity.google/docs/remote-agents)
- Use `/swarm` only for independently divisible work and budget quota for it. Each worker is a separate agent, and the feature remains preview. [Source](https://antigravity.google/docs/swarm)
- Before delegating broad changes, make repositories easy to verify with fast deterministic tests, clean compiler and lint signals, isolated test environments, reusable skills, and living specifications. [Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
- Keep entitlements and OAuth credentials inside the official runtime. Use a Gemini API or enterprise path when a third-party coding agent needs direct model access. [Source](https://antigravity.google/docs/faq?authuser=1)

### What practitioners say

- In a Chinese GitHub discussion, users reported account restrictions involving multiple accounts and unusually high request volume. These are unverified anecdotes, and some reported behavior conflicts with the current terms. (2026-10-22) [Source](https://github.com/lbjlaq/Antigravity-Manager/issues/3724)

### Terms and product updates

- 2026-12-01: The current terms distinguish permitted delegation from prohibited access. The unmodified harness may be wrapped through supported interfaces, called as a tool or subagent, or run headlessly. Direct use of Antigravity credentials in third-party software, runtime bypasses, raw-proxy use, and sharing, pooling, or reselling entitlements are prohibited. A violation may suspend Antigravity access, with an appeal path, without affecting the broader Google account. [Source](https://antigravity.google/terms?authuser=1)
- 2026-12-01: Google names Gemini 4 Carbon as the planner and verification model and Gemini 4 Hydrogen as the execution model in Orchestrator. Google reports near-Carbon Terminal-Bench 4.0 success rates while finishing tasks 19% faster and using 24% less quota. `/swarm` uses isolated workspaces and verifier agents, and Remote Agents run independently in cloud virtual machines. [Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)

### Earlier product update

- 2026-11-10: Antigravity CLI 1.5.5 introduced the preview `/swarm` workflow and `/swarm board`. Parallel workers coordinate through a shared message board. [Source](https://antigravity.google/docs/changelog?ide=eclipse&tab=extensions)

### Earlier guidance

- undated; observed 2026-12-02: The blanket guidance that every third-party UI or upstream harness invocation is forbidden is obsolete. Current terms permit use of the unmodified harness through supported interfaces. The terms page does not state an effective date. [Source](https://antigravity.google/terms?authuser=1)

### Limits and open questions

- The terms page does not state when the current delegation and account-sharing language took effect. The claimed timing and causal connection to account bans therefore cannot be independently established.
- Subscriber eligibility, rate limits, model availability, and Remote Agents rollout vary by account type, plan, region, and gradual rollout state.


<!-- Retained base: 335f4674ca4089c2c956d338df171f093d8192bb; article blob: 508d5fa6d07a1f7e7a27b96bc817204caef83d24 -->

<!-- live-update:b0a54093d338f61616d39c42ef74124f8470f62054d07d396aeb88297bae3618 -->
## 2026-12-04 — Antigravity users report lower weekly allowance

Users reported a lower effective weekly allowance after a reset. The figure is their own estimate, not a documented Google quota policy.

## 2026-12-04 — Antigravity users report possible weekly quota changes

Forum participants reported that the weekly allowance ran down faster after a reset. No public Google confirmation of a plan-wide reduction was found.

## 2026-12-04 — Third-party tool documents Google QR verification workaround

A third-party repository describes a QR-to-SMS verification workaround and mentions Antigravity authorization routes. It does not show a broad Antigravity verification rollout.

## 2026-12-04 — Antigravity adds an optional context and quota indicator

Antigravity App v2.38.0 adds a context and quota indicator to the message box on personal plans. Users turn it on in Appearance and Advanced Settings.

### Usage and practices

- App: open Settings, then Appearance and Advanced Settings, and enable the context and quota indicator if the account has it. [Source](https://antigravity.google/docs/changelog/)
- CLI: run `/context` to open the context-usage panel for the active conversation and see its token breakdown. [Source](https://antigravity.google/docs/cli/commands/context/)
- Long thread: run `/compact` after exploration, so older turns are checkpointed before implementation continues. [Source](https://antigravity.google/docs/learn/context-and-tokens/)
- Long sessions: compact after exploration, use targeted tests, and remove unused MCP servers, so logs and tool schemas do not eat context for nothing. [Source](https://antigravity.google/docs/learn/context-and-tokens/)
- Abnormal allowance use: record the client surface, version, model, credit-overage setting, UTC timestamps and error IDs, then submit feedback. One local estimate does not show a plan-policy change. [Source](https://discuss.ai.google.dev/t/bug-report-quota-drain-google-ai-pro-5-tb-5h-limit-hit-0-and-29-50-of-weekly-quota-drained-in-just-2-3-prompts-after-dec-1-reset-claude-ui-bug/207965)

### What practitioners say

- One Google AI Pro subscriber reported that a new conversation with a planning model and an implementation model used about 6% of the weekly allowance and 13% of the five-hour allowance. They found the limits less competitive than alternatives. (2026-12-03) [Source](https://discuss.ai.google.dev/t/did-antigravity-pro-weekly-quota-shrink-40-after-the-dec-1-reset/209085)

### Additional evidence

- 2026-12-04: A second participant reported that a fresh chat, with Orchestrator Neon High for planning and Hydrogen for implementation, used about 6% of the weekly quota and 13% of the five-hour quota. This is a user report, not a confirmed quota rule. [Source](https://discuss.ai.google.dev/t/did-antigravity-pro-weekly-quota-shrink-40-after-the-dec-1-reset/209085)
- 2026-12-04: The same discussion has reports from higher-tier subscribers. It asks outright whether the burn is a policy change or a calculation problem, and it gives no Google confirmation of a 40% reduction. [Source](https://discuss.ai.google.dev/t/did-antigravity-pro-weekly-quota-shrink-40-after-the-dec-1-reset/209085)
- 2026-12-04: The repository describes a third-party Chrome extension that aims to alter Google's QR-to-SMS verification flow. It warns that direct third-party-client authorization routes can loop back to QR verification. It does not show that Antigravity users broadly received a new Google verification requirement. [Source](https://github.com/havenicec/google-qr-sms-helper)
- 2026-12-04: Google's changelog names the release Antigravity App v2.38.0, released December 3. The toggle is under Settings > Appearance > Advanced Settings, works on personal plans, and stays off until enabled. [Source](https://antigravity.google/docs/changelog/)

### Subsequent developments

- 2026-12-01: Users began reporting fast use of the five-hour and weekly allowances after a reset. Forum guidance says Google AI Pro refreshes every five hours until the weekly limit is reached, and that use scales with total agent work, not prompt count. This is forum guidance, not a published quota schedule. [Source](https://discuss.ai.google.dev/t/bug-report-quota-drain-google-ai-pro-5-tb-5h-limit-hit-0-and-29-50-of-weekly-quota-drained-in-just-2-3-prompts-after-dec-1-reset-claude-ui-bug/207965)
- 2026-12-03: Antigravity App v2.38.0 introduced the optional context-and-quota indicator on personal plans. The same release continues automations and adds a screen-sharing privacy toggle, browser tab muting and per-site cookie controls. [Source](https://antigravity.google/docs/changelog/)

### Limits and open questions

- Two separate concerns sit side by side here: reports about subscription quota and access, and a client UI feature. Nothing shows a common cause.
- No first-party source found confirms a 40% Google AI Pro weekly-quota reduction, its scope or its duration.
- No first-party source found gives the scope or rollout date of an Antigravity-specific identity-verification requirement.
- The third-party verification repository is not evidence of a Google account-policy change. Do not treat it as endorsed guidance.


<!-- Retained base: f3786b194f0b61371635e3871e3c8d007df806d1; article blob: f87e39ebc050ab02d29a299c2de377892345ab05 -->
