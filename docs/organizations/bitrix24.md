---
title: "Bitrix24"
category: "organizations"
date: 2026-12-02
tags: ["bitrix24", "bitrix24-commercial-proposals", "organization"]
aliases: ["Bitrix24"]
---

# Bitrix24

Bitrix24 commercial proposals are CRM records and sales documents for teams sending priced offers to customers.

**Development line:** organization:bitrix24 · thread bitrix24-commercial-proposals  
**Last event:** 2026-12-02 · 1 dated since 2026-12-02 · **Researched:** 2026-12-03 · confidence: medium

## What it is

Bitrix24 commercial proposals are CRM records and generated sales documents for teams that send priced offers to customers. They store client and product data, create documents from templates, send them, and track related CRM activity. They are not available on every plan. Generate the proposal from its CRM record so the terms, products and customer data stay connected to the deal.

## Development line

- **2026-12-02 — Bitrix24 releases 'Osnovanie' with AI digital agent and BitrixGPT 6.** Bitrix24 announced its 'Osnovanie' release with a 'Kovork/Kod' AI agent that reviews contracts, prepares presentations, creates tasks and answers questions from 1C data. The release also includes BitrixGPT 6, video meetings for 1000\+ participants, AI scenarios for CRM and HR, and a built-in mail service.
  - The official release notes describe a wider scope: Kovor/Kod, the BitrixGPT 6 family, a vibecode platform, collaboration changes, AI Projects, Business Processes 2.0 with AI, and HR AI. They describe Kovor/Kod as a per-employee subscription. That makes this a platform release with a wider CRM and AI scope, not a specific commercial-proposal feature update. (2026-11-25) — <https://helpdesk.bitrix24.ru/open/29463426/>

## What changed

The reviewed Osnovanie release adds an AI agent, the BitrixGPT 6 model family, a vibecode platform, collaboration updates, automation and HR AI to Bitrix24. The official release notes do not identify a change specific to commercial proposals.

## How to use this

1. Create a proposal in CRM \> Sales \> Proposals, or create it from a deal so linked products, contacts and companies carry over.
  — <https://helpdesk.bitrix24.ru/open/23285208/>
2. Enter the client and product data. In the proposal card, use the document action to choose a template and generate the client-facing file.
  — <https://helpdesk.bitrix24.ru/open/23285208/>
3. Review the file, then download, print or send it to the client. Keep the communication and document history in the proposal record.
  — <https://helpdesk.bitrix24.ru/open/23285208/>

## Best practices

- Give a small group responsibility for creating and updating templates. Sales representatives can then generate documents from the CRM records they can access.
  — <https://www.bitrix24.com/tools/crm/features/document-generation.php>
- Map each proposal template to the CRM fields it needs. Update the template when terms, branding or sections change instead of editing every generated file.
  — <https://www.bitrix24.com/tools/crm/features/document-generation.php>
- Keep custom document templates as DOCX files under 2 MB. Test them from the Document tab before using them operationally.
  — <https://helpdesk.bitrix24.com/open/18304486/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public official release notes reviewed do not establish that the Osnovanie release changed commercial-proposal generation specifically.
- Current plan availability depends on the account and region. The public Russian help article says proposals are not available on every plan, but it does not provide a universal current entitlement table.
- No qualified Simplified-Chinese source specific to Bitrix24 commercial proposals or the reviewed release was found.

## Sources

| source | title | read |
|---|---|---|
| https://helpdesk.bitrix24.ru/open/23285208/ | Коммерческое предложение: что это и как с ним работать | 2026-12-03 |
| https://helpdesk.bitrix24.ru/open/29463426/ | Битрикс24 Основание | 2026-12-03 |
| https://www.bitrix24.com/tools/crm/features/document-generation.php | Document Generation: Use document generation at key deal stages | 2026-12-03 |
| https://helpdesk.bitrix24.com/open/18304486/ | Create and upload your document template to CRM | 2026-12-03 |

## Agent brief {#agent-brief}

- **Subject:** organization:bitrix24, thread bitrix24-commercial-proposals, 1 dated events 2026-12-02 → 2026-12-02.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:652afd0141e2405c7e4502316ef556fee13e68f53b888aa2772d26295924031b -->
## 2026-12-10 — Bitrix24 Cowork/Code expands the workspace AI-agent line

Bitrix24 documents Cowork/Code as a personal agent for workspace tasks and app creation. Three related models come with it: BitrixGPT 6.0 Omni, 6.0 Agent and 6.5 Code.

## 2026-12-10 — Bitrix24 documents Cowork/Code scheduling controls

Bitrix24 documents scheduled jobs for Cowork/Code, kept per user. Results can go to a selected chat. In the Russian domain a user can have at most five incomplete jobs.

### Usage and practices

- Install the desktop app from Bitrix24 Vibecode or the Bitrix24 profile menu. Connect it through the organization workspace and authorize the Bitrix24 account you want. [Source](https://helpdesk.bitrix24.ru/open/28844790/)
- In Cowork mode, start a new session and describe the workspace task precisely. The agent reports the result in chat. [Source](https://helpdesk.bitrix24.ru/open/28844790/)
- For a recurring report or reminder, create an automatic job. State the action, schedule, time zone and destination chat, then confirm. [Source](https://helpdesk.bitrix24.ru/open/29228552/)
- In Code mode, describe the application and answer the clarification questions. Review the prepared app. Confirm publication when the publication setting asks for it. [Source](https://helpdesk.bitrix24.ru/open/28844790/)
- To use 1C data, issue and save the Cowork key. Install or update the 1C integration module, create the Vibecode connection in 1C, and grant access to the users who need it. [Source](https://helpdesk.bitrix24.ru/open/29322880/)
- Name the exact record and the target values in a request. If a workspace change could have consequences, ask to see the proposed changes first and tell the agent not to execute until you reply. [Source](https://helpdesk.bitrix24.ru/open/28844790/)
- Run a new scheduled job manually and check the last-run status, so you do not rely on scheduled delivery before it works. [Source](https://helpdesk.bitrix24.ru/open/29228552/)
- Give API automation a narrowly scoped Cowork key. Creation and manual runs need a write-enabled key. A read-only key can inspect tasks and results. [Source](https://vibecode.bitrix24.com/docs/changelog/2026-09-28)

### What practitioners say

- One practitioner tested a request classifier built with Cowork/Code. The first version could not connect an AI model until the API-key settings were adjusted. Rule-based classification also misrouted short messages and messages with several topics. (2026-12-04) [Source](https://habr.com/en/companies/bitrix/articles/1114434/)

### Additional evidence

- 2026-12-10: The public release documentation names the related models. BitrixGPT 6.0 Omni handles routine multimodal requests. BitrixGPT 6.0 Agent analyzes documents, CRM, tasks and video calls. BitrixGPT 6.5 Code covers development and calculations. [Source](https://helpdesk.bitrix24.ru/open/29463426/)
- 2026-12-10: Scheduled jobs are per user. In the Russian domain a user can keep no more than five incomplete jobs, and paused jobs count. Results can be delivered to a selected chat. [Source](https://helpdesk.bitrix24.ru/open/29228552/)

### Subsequent developments

- 2026-09-28: The Cowork desktop-client API added confirmed one-time and recurring task management, run inspection, pause/resume and manual runs. It also added scoped keys and SSE/replay events. [Source](https://vibecode.bitrix24.com/docs/changelog/2026-09-28)
- 2026-11-25: The autumn Bitrix24 release presented Cowork/Code, BitrixGPT 6 and Vibecode together. Cowork/Code was described as a per-employee subscription for workspace tasks, app creation and scheduled jobs. [Source](https://helpdesk.bitrix24.ru/open/29463426/)
- 2026-12-04: The Cowork/Code agent replaced the BitrixGPT agent in Bitrix24 chat. The documentation says it takes the current section, conversation history and access rights as context. [Source](https://helpdesk.bitrix24.ru/open/27538222/)
- 2026-12-09: The documentation for the desktop Cowork/Code app described the Cowork and Code modes. It covers installation on Windows, macOS and Linux. [Source](https://helpdesk.bitrix24.ru/open/28844790/)

### Superseded guidance (retained for history)

- 2026-12-04: Use the BitrixGPT agent as the current personal assistant in Bitrix24 chat. [Source](https://helpdesk.bitrix24.ru/open/27538222/)

### Limits and open questions

- The two 2026-12-10 entries describe the same announced Cowork/Code development, not two separate product changes. The public documentation we found is dated before 2026-12-10. It does not show a distinct change for each entry.
- The Chinese-language searches found no relevant Simplified-Chinese public documentation.
- The task labels mention checking 1C payments against deals and voice instructions. The public sources only support general 1C access and creating presentations by voice prompt, not those exact examples.


<!-- Retained base: 9d48565c4fb926a101a1e0d613df553ac524b958; article blob: 4d33019bc608bb1c29ee29c799eda34f2b237c10 -->
