---
title: DeepSeek — DeepSeek product and AI-content governance
category: organizations
tags: [deepseek, deepseek-product-and-governance, organization]
aliases: ["DeepSeek"]
---

# DeepSeek — DeepSeek product and AI-content governance

**Development line:** `organization:deepseek` · thread `deepseek-product-and-governance`  
**Events:** 1 dated, 2025-09-03 → 2025-09-03 · **Researched:** 2026-09-03 · confidence: medium

## What it is

DeepSeek — an AI model provider for developers who want a GPT- or Claude-compatible backend rather than a separate client stack. - V4 Flash, V4 Pro, and experimental Flash Vision - Chat Completions, Responses API, Anthropic-compatible API, tool calls, and thinking controls - Web/app access, including V4 Pro Expert Mode 1M-token context and up to 384K output tokens; Flash Vision remains experimental. Verdict: a practical compatible integration target, but production selection still needs task-specific accuracy, quota, data-handling, and failure-mode tests.

## Development line

- **2025-09-03 — DeepSeek reported to introduce visible labels for AI-generated content.** On 2025-09-03, a linked report described DeepSeek as adopting a requirement to visibly identify AI-generated material. This was a governance-related development relevant to how DeepSeek outputs are distributed and assessed. The sealed record does not establish the policy's scope, effective date, or technical implementation.

## What changed

DeepSeek development line: 2025-09-03 — a secondary report said DeepSeek added visible AI labels and hidden traceability metadata under China’s content-marking rules. A current DeepSeek disclosure confirms prominent AI-generated and inaccuracy warnings, but not the report’s exact hidden-metadata rollout scope. 2025-09-22, 2025-09-29, and 2025-12-01 (found today) — the hosted `deepseek-chat` and `deepseek-reasoner` aliases moved through V3.1-Terminus, V3.2-Exp, and V3.2; the latter mapped them to non-thinking and thinking modes. 2026-04-24 (found today) — V4 Flash and V4 Pro entered the API; the legacy aliases received a scheduled discontinuation date. 2026-06-19 — `chat.deepseek.com` appears as an access reference, not a described product change; its current page returned 403 during this read. 2026-08-13 (found today) — V4 Pro reached general availability on web/app and API, adding Expert Mode, native Responses API support, configurable reasoning effort, and peak/off-peak pricing. 2026-08-21 (found today) — Flash Vision Experimental added image input and the Files API.

## How to use this

From 2025-09-03, practitioners distributing DeepSeek-generated material should verify whether visible AI-origin labeling applies before publication, using current primary documentation to confirm the policy's scope and implementation.

1. For interactive work, use the web or app and select Expert Mode to access V4 Pro.
  — <https://api-docs.deepseek.com/news/news260813/>
2. For an integration, obtain an API key, configure an OpenAI-compatible client for `https://api.deepseek.com` or an Anthropic-compatible client for `https://api.deepseek.com/anthropic`, then select a current V4 model name.
  — <https://api-docs.deepseek.com/>
3. Choose thinking deliberately: it is enabled by default; set `reasoning_effort` to `low`, `high`, or `max`, or disable thinking for a non-thinking request.
  — <https://api-docs.deepseek.com/guides/thinking_mode/>
4. For a tool-using agent, send tool schemas, execute each returned tool call in your application, append the assistant message plus tool result, and continue until no tool calls remain.
  — <https://api-docs.deepseek.com/guides/tool_calls/>
5. For image understanding, call `deepseek-v4-flash-vision-exp` with mixed text and image input via URL, base64, or the Files API; keep its experimental status in the release decision.
  — <https://api-docs.deepseek.com/news/news260821/>

## Best practices

- Match reasoning effort to work: low for simple tasks, high for routine agents, and max for highly complex tasks.
  — <https://api-docs.deepseek.com/news/news260813/>
- With thinking plus tools, preserve `reasoning_content` for every prior turn; omitting it produces a 400 error. Do not expect temperature, top_p, or penalty settings to affect thinking mode.
  — <https://api-docs.deepseek.com/guides/thinking_mode/>
- Use function-call `strict` mode only when its Beta endpoint is acceptable and your JSON Schema validates under the documented supported types.
  — <https://api-docs.deepseek.com/guides/tool_calls/>
- Use opaque, non-PII `user_id` values; design for account-level concurrency limits, HTTP 429, keep-alive events, and the ten-minute pre-inference connection limit.
  — <https://api-docs.deepseek.com/quick_start/rate_limit/>
- Recalculate costs from the live peak/off-peak table before budgeting or topping up, because DeepSeek says prices can change.
  — <https://api-docs.deepseek.com/quick_start/pricing/?push_animated=1&show_loading=0&theme=light&webview_progress_bar=1>
- Treat generated output as fallible reference material, not professional advice or an unverified basis for action.
  — <https://cdn.deepseek.com/policies/en-US/model-algorithm-disclosure.html>

## Superseded by this

- 2025-12-01 guidance to select `deepseek-chat` or `deepseek-reasoner` as V3.2 modes is obsolete: the V4 transition scheduled those legacy aliases for discontinuation on 2026-07-24, and current setup names V4 models directly.
- API cost estimates made before the 2026-08-16 V4 pricing change are obsolete; use the current peak/off-peak pricing table.

## Still unknown

- The 2026-06-19 chat URL has no accompanying feature description, and the current page was not readable because it returned 403.
- The 2025 marking event is supported by a secondary report. Current first-party material confirms prominent warnings, but not the claimed hidden metadata or the exact historical rollout scope.
- No independent, reproducible comparison of V4 against alternatives for a specific production workload was established here; run a scoped evaluation before treating it as a replacement.

## Sources

| source | title | read |
|---|---|---|
| https://api-docs.deepseek.com/ | Your First API Call | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/updates/ | Change Log | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/news/news260813/ | DeepSeek-V4-Pro GA Release | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/zh-cn/news/news260813/ | DeepSeek-V4-Pro 正式版上线 | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/news/news260821/ | DeepSeek-V4-Flash-Vision-Exp Release: Multimodal API Now Live | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/guides/thinking_mode/ | Thinking Mode | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/zh-cn/guides/thinking_mode/ | 思考模式 | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/guides/tool_calls/ | Tool Calls | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/quick_start/rate_limit/ | Rate Limit & Isolation | DeepSeek API Docs | 2026-09-04 |
| https://api-docs.deepseek.com/quick_start/pricing/?push_animated=1&show_loading=0&theme=light&webview_progress_bar=1 | Models & Pricing | DeepSeek API Docs | 2026-09-04 |
| https://cdn.deepseek.com/policies/en-US/model-algorithm-disclosure.html | Model Mechanism and Training Methods of DeepSeek | 2026-09-04 |
| https://www.cac.gov.cn/2025-03/14/c_1743654684782215.htm | 关于印发《人工智能生成合成内容标识办法》的通知 | 2026-09-04 |
| https://coincentral.com/deepseek-mandates-visible-tags-on-ai-generated-content/ | DeepSeek Mandates Visible Tags on AI-Generated Content - CoinCentral | 2026-09-04 |
| https://chat.deepseek.com/ | DeepSeek Chat — access endpoint returned 403 when read | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `organization:deepseek`, thread `deepseek-product-and-governance`, 1 dated events 2025-09-03 → 2025-09-03.
- **Practical note:** From 2025-09-03, practitioners distributing DeepSeek-generated material should verify whether visible AI-origin labeling applies before publication, using current primary documentation to confirm the policy's scope and implementation.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:d5f6e25dcc2866d67cbad5fc751aee84878deea99040c3620314db827151c4fc -->
## 2026-10-22 — DeepSeek secures $15 billion round at $100 billion valuation

DeepSeek reportedly closed a $15 billion financing round at an estimated $100 billion valuation. The money goes to compute expansion and next-generation model training, to rival US frontier labs.

## 2026-10-22 — DeepSeek raises $15 billion following US federal deployment restrictions

DeepSeek raised $15 billion shortly after US federal civilian agencies were ordered to stop using its models. The order cited national security.

### Usage and practices

- Regulatory check: review regional rules and federal compliance directives before putting the DeepSeek API or model weights into institutional workflows. [Source](https://techcrunch.com/2026/10/22/deepseek-reportedly-raises-15b-days-after-us-restrictions/)
- Independent infrastructure: run commercial API access or private compute clusters on independent infrastructure, so operations continue. [Source](https://www.bloomberg.com/news/articles/2026-10-22/deepseek-raises-15-billion-in-challenge-to-leading-us-labs)
- Isolated pipelines: keep deployment pipelines of Chinese-headquartered model providers apart from federal and regulated Western data environments, to comply with public procurement restrictions. [Source](https://techcrunch.com/2026/10/22/deepseek-reportedly-raises-15b-days-after-us-restrictions/)

### Additional evidence

- 2026-10-22: TechCrunch reports that the $15 billion arrived right after US federal directives ordered civilian agencies to remove DeepSeek models from government networks over national security concerns. The report sets capital consolidation at home against growing compliance barriers abroad. [Source](https://techcrunch.com/2026/10/22/deepseek-reportedly-raises-15b-days-after-us-restrictions/)
- 2026-10-22: Bloomberg reports that the round values DeepSeek at about $100 billion. Founder Liang Wenfeng says the money goes to training frontier models and expanding compute, to compete directly with leading US AI labs. [Source](https://www.bloomberg.com/news/articles/2026-10-22/deepseek-raises-15-billion-in-challenge-to-leading-us-labs)

### Superseded guidance (retained for history)

- 2026-10-22: DeepSeek models and services could be deployed in US public sector environments without federal civilian agency restriction. [Source](https://techcrunch.com/2026/10/22/deepseek-reportedly-raises-15b-days-after-us-restrictions/)

### Limits and open questions

- The page title, 'DeepSeek product and AI-content governance', covers two different areas. One is product and content moderation governance. The other is corporate equity financing and international regulatory sanctions. The events here are a funding round ($15B) and a federal procurement ban, not product-level content governance releases or moderation tool updates.
- We could not verify canonical Chinese press URLs for domestic reports on Liang Wenfeng's limited partnership voting structure and the 100-billion-yuan funding details. Search engine redirects hid the direct article paths. These claims have no qualified first-party Chinese link.
- Official terms of service and first-party moderation documentation were not among the reviewed events. The research did not return stable paths for them either.


<!-- Retained base: dfb3de9ab54eb4b0ebd0dce739bcda6b6bd59c78; article blob: 6e499cb91695b68997ab4c13f56183e07ab1c604 -->

<!-- live-update:ae74954790863cbee331442decb9b36bb414ae5035d00931677b2b7fbcde7ab2 -->
## 2026-12-04 — DeepSeek separates hosted access from open-weight release

DeepSeek's systemic-risk policy assesses the hosted web/API service and the downloadable model weights separately. Approval of a hosted service does not approve a weight release.

## 2026-12-04 — DeepSeek sets safety conditions for frontier open-weight releases

DeepSeek says it assesses open-weight candidates without service safeguards. A frontier-tier release also needs a documented safety margin.

### Usage and practices

- Public-facing API app: enable DeepSeek safety checks before users reach the service. [Source](https://api-docs.deepseek.com/guides/safety/)
- Handle safety refusals in the client. Remove answer text already displayed, where applicable, and show a refusal message. [Source](https://api-docs.deepseek.com/guides/safety/)
- Do your own content moderation, applicable registration work and AI-generated-content labelling. DeepSeek's API safety check does not move those duties to DeepSeek. [Source](https://api-docs.deepseek.com/news/news261113/)
- Before choosing local weights or hosted access, read the model's release material. The web/API decision and the open-weight decision are separate. [Source](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)
- A hosted web/API launch is not evidence that the weights are approved for release. Evaluate the two delivery paths independently. [Source](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)
- Keep a client-side refusal path in a public API product, because the provider cannot withdraw streamed text once it has been sent. [Source](https://api-docs.deepseek.com/guides/safety/)
- When assessing an open-weight deployment, assess the model without hosted-service guardrails, because those controls do not come with downloaded weights. [Source](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)

### What practitioners say

- One LocalLLaMA discussion cautions that the policy is not a blanket ban on open weights. Commenters separate the frontier-tier safety-margin rule from the lower tier, where release can still go ahead with mitigations and approval. (2026-12-03) [Source](https://www.reddit.com/r/LocalLLaMA/comments/1ybrgp1/deepseek_releases_ai_systemic_risk_management/)

### Additional evidence

- 2026-12-04: The policy defines two channels, assessed separately: downloadable open weights under an open license, currently MIT, and the DeepSeek-hosted web/API service. The Channel B service decision comes first. It is not approval for Channel A weight release. [Source](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)
- 2026-12-04: For every open-weight candidate, DeepSeek says it repeats capability and propensity evaluations with service-layer content-safety detection and filtering disabled. The areas are cyber-offense, chemical and biological risk, harmful manipulation, and loss of control. A frontier-tier model also needs an internally documented safety margin before open-weight release. [Source](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)

### Subsequent developments

- 2026-11-13: DeepSeek made app capabilities available through its API and said public-facing applications must enable safety checks. Developers remain responsible for content moderation, applicable model registration and AI-generated-content labelling. [Source](https://api-docs.deepseek.com/news/news261113/)

### Limits and open questions

- The policy PDF is dated December 2026, not a specific publication day.
- The public material reviewed does not name a DeepSeek model whose weights were withheld under this policy.
- The two 2026-12-04 entries describe the same policy publication and may be duplicates rather than separate developments.


<!-- Retained base: 1d1ea3f37ceb7dc4b9f396f299685fafa438e866; article blob: 24d56eabb428d89ab40ed6408eb63d80c2442656 -->
