---
title: "TRACE Act"
category: "projects"
date: 2026-12-11
tags: ["project", "trace-act", "trace-act-ai-model-platform-kyc"]
aliases: ["TRACE Act"]
---

# TRACE Act

TRACE Act is a proposed U.S. House bill that would make AI model platforms verify users who download specified foreign AI models.

**Development line:** project:trace-act · thread trace-act-ai-model-platform-kyc  
**Last event:** 2026-12-11 · 3 dated since 2026-12-11 · **Researched:** 2026-12-12 · confidence: high

## What it is

The bill would require covered platforms to verify users. They would also keep upload and download records for specified foreign AI models, agents, and tools. It is not enacted, and the Secretary of Commerce would set key thresholds later. Platforms should watch the proposal, but it is not a current federal KYC mandate.

## Development line

- **2026-12-11 — US TRACE Act introduced in Congress with KYC requirements for AI model platforms.** On 9 December 2026, a bill called the TRACE Act was introduced in the US Congress. It would require platforms that distribute certain AI models to identify their users. It explicitly names Hugging Face and GitHub.
- **2026-12-11 — US TRACE Act proposes identity verification for AI model platforms.** On 9 December 2026, a TRACE Act bill was introduced in the US Congress. It would require mandatory user identification on platforms that distribute certain AI models. Hugging Face and GitHub are explicitly named among them.
- **2026-12-11 — TRACE Act introduced in US House to require registration for downloads of certain foreign AI models.** A bipartisan bill called the TRACE Act was introduced in the US House of Representatives. If enacted, platforms such as Hugging Face and GitHub would have to verify users before they download specified AI models from China and other countries the US deems adversarial. Verification covers name, country, confirmed email and phone, and any organization \(name, country, confirmed email and phone, and any organization\). Each download would be logged with time and IP address. False information would carry a $10,000 penalty. One report also repeats an unverified claim that the bill's sponsors received donations from Anthropic.
- **2026-12-11 — other reporting on this date.**
  - The draft treats downloaders and uploaders differently. Downloaders give name, country, affiliation, verified email and phone, and payment information if applicable. Individual uploaders give government ID. Organizational uploaders give formation documents, an EIN if applicable, and beneficial-owner identity verification. (2026-12-07) — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>
  - The bill text defines a covered platform as an online service that hosts or distributes covered models for public or account-holder download. It must be U.S.-based or serve U.S. users. Download includes website, command-line, and API transfers. (2026-12-07) — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>
  - A user who knowingly provides false information faces up to $10,000. A covered platform that violates the bill faces up to $50,000 per violation. The draft defines records to include date, time, IP address, and the identity of the covered model. (2026-12-07) — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>

## What changed

The proposal covers U.S.-based services, and services with U.S. users, that host or distribute covered models for download. Covered models are a subset, not all models. Derived models such as fine-tunes and quantizations are included. If the bill is enacted, parameter thresholds are left to later regulation.

## How to use this

1. Read the coverage test before changing access flows. The proposal applies to models, agents, and tools tied to a foreign entity of concern, with extra criteria for foundation models.
  — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>
2. If we run a U.S.-connected model distribution service, map every web, command-line, and API download route. The draft definition of download covers all three.
  — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>
3. Do not deploy TRACE-specific mandatory KYC as if it were current law. The draft has the Secretary set thresholds and rules after enactment.
  — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>

## Best practices

- If a team pulls public weights dynamically, inventory those pulls and pin verified revisions. Use internal artifact management where licensing permits. That way a future access-control change upstream does not break deployment.
  — <https://xabcnews.com/articles/07561ee5-c625-451f-be0a-640bd3ae1ca2>

## What practitioners say

- One open-model community discussion argues that identity checks on U.S. platforms would not stop access through overseas mirrors or torrents. In its view they would mainly build a user registry. (2026-12-11)
  — <https://www.reddit.com/r/hermesagent/comments/1yha993/discussion_bipartisan_trace_act_mandates_id/>
- One practitioner analysis says a platform download record shows a delivery route. It cannot show who later runs a copied model locally. It recommends reviewing automated weight pulls and pinned revisions. (2026-12-11)
  — <https://xabcnews.com/articles/07561ee5-c625-451f-be0a-640bd3ae1ca2>

## Superseded by this

- The claim that the proposal would require registration for every model download on Hugging Face or GitHub is too broad. The draft limits registration to covered models, agents, or tools.
  — <https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf>

## Still unknown

- The draft does not set the exact parameter threshold, any future Commerce designations, or implementation standards.
- Congress.gov was inaccessible during research, so the current congressional status is not independently verified.
- The first two entries for 2026-12-11 appear to describe the same introduction, not separate developments.

## Sources

| source | title | read |
|---|---|---|
| https://d12t4t5x3vyizu.cloudfront.net/gottheimer.house.gov/uploads/2026/12/TRACE_Act_xml.pdf | TRACE Act | 2026-12-12 |
| https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools | RELEASE: Gottheimer, Moolenaar Introduce Bipartisan Legislation to Stop Cybercriminals from Using Open Source AI Hacking Tools | 2026-12-12 |
| https://www.voachinese.com/amp/bipartisan-congressmen-want-to-trace-ai-model-use-20261210/8233337.html | 美国众议院两党议员提出新法案，要求开源平台对使用中国开发人工智能工具用户进行登记注册 | 2026-12-12 |
| https://xabcnews.com/articles/07561ee5-c625-451f-be0a-640bd3ae1ca2 | TRACE Act 拟核验模型下载者身份，离生效还有多远？ | 2026-12-12 |
| https://www.reddit.com/r/hermesagent/comments/1yha993/discussion_bipartisan_trace_act_mandates_id/ | \[DISCUSSION\] Bipartisan TRACE Act Mandates ID Checks for Powerful AI Models | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:trace-act, thread trace-act-ai-model-platform-kyc, 3 dated events 2026-12-11 → 2026-12-11.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
