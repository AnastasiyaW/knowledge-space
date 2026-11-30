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