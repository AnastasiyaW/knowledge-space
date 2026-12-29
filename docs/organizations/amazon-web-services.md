---
title: "Amazon"
category: "organizations"
date: 2026-11-21
tags: ["amazon-generative-ai-platform-and-models", "amazon-nova", "amazon-web-services", "amazon_bedrock_codewhisperer", "organization"]
aliases: ["Amazon"]
---

# Amazon

Amazon runs AWS Quick, an agentic AI workspace for research and workflows, competing with Google Workspace AI and Microsoft Copilot Studio.

**Development line:** organization:amazon-web-services · thread amazon-generative-ai-platform-and-models  
**Last event:** 2026-11-21 · 3 dated since 2023-04-13 · **Researched:** 2026-11-22 · confidence: medium

## What it is

AWS Quick is an agentic AI workspace for individual practitioners and enterprise teams. It is built for automated research and multi-step operational workflows, and it competes with Google Workspace AI and Microsoft Copilot Studio.

Abilities:

- Quick Research runs multi-step research
- Quick Flows orchestrates autonomous workflows
- Quick Automate runs automated validation
- Fast, Balanced and Smart modes set the reasoning speed

Usage is metered in active agentic hours. Individual tiers include free access, and paid tiers add pooled background runtime allowances. It is a managed workflow orchestrator, not a developer interface for raw foundation model API access.

## Development line

- **2023-04-13 — Amazon introduces Bedrock and expands its generative AI offering.** On 2023-04-13, Amazon introduced Amazon Bedrock as its entry into the generative AI platform market. The linked materials also place Amazon CodeWhisperer in this developer-facing AI expansion. That makes the post a material step in Amazon's generative AI development.
- **2024-12-04 — Amazon announces Amazon Nova models for Bedrock.** On 2024-12-04, Amazon announced the Amazon Nova family of AI models for use through Amazon Bedrock. It was a material step: Amazon's generative AI line moved from a platform for model access toward named first-party models.
- **2026-11-21 — AWS Quick offers free tier and Claude model access.** AWS Quick reportedly has a permanent Free plan at $0 and a 30-day Plus trial for new users. Plus costs $25/month, or $20/month billed annually. Fast, Balanced and Smart reportedly map to Claude Haiku 5.5, Sonnet 5.5 and Opus 5.5, but that mapping was not independently verified. Usage limits are measured in agentic hours. This is not free Claude API access.
  - First-party pricing documentation confirms individual Plus at $25/month ($20/month billed annually) and a Max tier at $100-$125/month. Organization plans are Essentials ($3/user/month), Professional ($20/user/month) and Enterprise ($40/user/month). They carry a flat $250/account/month infrastructure fee, and overage hours cost $3 per agent hour. (2026-11-21) — <https://aws.amazon.com/quick/pricing/>
  - A community review says Fast, Balanced and Smart reportedly correlate to Claude Haiku 5.5, Sonnet 5.5 and Opus 5.5 reasoning levels. AWS has not confirmed the mapping, and the service does not grant raw model API token access. (2026-11-21) — <https://x.com/interjc/status/2124164577743261840>

## What changed

The service grew out of earlier internal suite prototypes into a standalone agentic productivity product. It now has self-serve consumer access and governed organization plans. Individual sign-ups get a permanent Free plan and trial access to paid Plus features. Consumption is no longer counted in prompt-response tokens but in active agentic runtime hours, with tiered reasoning modes.

## How to use this

1. Go to quick.aws.com and create an individual account. That gives the permanent Free plan or a 30-day Plus trial, with no AWS account linked.
  — <https://quick.aws.com/sn>
2. Pick Fast, Balanced or Smart for each background agent task, depending on how complex the reasoning is.
  — <https://quick.aws.com/sn>
3. For teams, link an AWS account to get the governed tiers. Then track consumed agentic hours against the monthly pool allowances.
  — <https://aws.amazon.com/quick/pricing/>

## Best practices

- Use Fast or Balanced for standard summarization and multi-step search, so the agentic runtime hours last. Keep Smart for deep multi-document reasoning.
  — <https://quick.aws.com/sn>
- Set spending and usage alerts on organization accounts, so long background workflows do not run into the $3 per agent hour overage charge.
  — <https://aws.amazon.com/quick/pricing/>

## What practitioners say

- Vendor documentation does not verify that the modes match specific Claude variants. Agentic hours meter workflow execution, not standard foundation model API tokens. (2026-11-21)
  — <https://x.com/interjc/status/2124164577743261840>

## Superseded by this

- AWS AI agent workflows used to need dedicated Bedrock API token provisioning and a custom orchestrator deployment.
  — <https://aws.amazon.com/quick/pricing/>

## Still unknown

- A 2026 physical attack or physical data loss at AWS: no evidence was found. The reviewed events and public material describe only the launch and pricing of AWS Quick.
- The foundation models behind Fast, Balanced and Smart. Third parties report Claude 5.5 Haiku, Sonnet and Opus, but official AWS technical documentation does not confirm it.
- The agentic-hour quotas for the individual Free and Plus tiers, beyond the trial duration. Public documentation does not quantify them.

## Sources

| source | title | read |
|---|---|---|
| https://quick.aws.com/sn | AWS Quick Console and Agent Workspace | 2026-11-22 |
| https://aws.amazon.com/quick/pricing/ | AWS Quick Pricing and Agentic Hours | 2026-11-22 |
| https://x.com/interjc/status/2124164577743261840 | Post on AWS Quick Tiering, Modes, and Agentic Hours | 2026-11-22 |

## Agent brief {#agent-brief}

- **Subject:** organization:amazon-web-services, thread amazon-generative-ai-platform-and-models, 3 dated events 2023-04-13 → 2026-11-21.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:d4fde9fd1cccfb4c4f490dcab8bd0b9be045e5b5a85574f9cc0d77f9046957bf -->
## 2026-11-30 — AWS Quick announces Docs, Sheets, and Slides previews

AWS Quick introduced collaborative cloud editors. Agents can comment, make tracked suggestions, and work with a visible cursor. Quick Docs enters preview in December, followed by Sheets and Slides in January 2027.

## 2026-11-30 — AWS Quick introduces preview productivity editors

AWS Quick announced Docs, Sheets, and Slides for agent-assisted documents, spreadsheets, and presentations. They are preview products, and the announcement does not establish general availability.

## 2026-11-30 — AWS Quick schedules editor previews

AWS Quick scheduled a December customer preview for Quick Docs. Quick Sheets and Quick Slides are planned for January 2027 previews. Agents can propose source-linked updates from connected business systems.

### Usage and practices

- Open Quick chat and request a document or visual creation. [Source](https://docs.aws.amazon.com/zh_cn/quick/latest/userguide/document-and-visual-creation.html)
- Optionally upload CSV, Excel, Word, PowerPoint, PDF, or JSON files. State the desired content, structure, format, and analysis requirements. [Source](https://docs.aws.amazon.com/zh_cn/quick/latest/userguide/document-and-visual-creation.html)
- Review the result in the preview panel. Request follow-up edits if needed, then download it in a supported format. [Source](https://docs.aws.amazon.com/zh_cn/quick/latest/userguide/document-and-visual-creation.html)
- State the required content, structure, formatting, and constraints instead of asking only for a generic report. [Source](https://docs.aws.amazon.com/zh_cn/quick/latest/userguide/document-and-visual-creation.html)
- Use real CSV, Excel, or JSON data when accuracy matters. Otherwise, generated values can be illustrative defaults. [Source](https://docs.aws.amazon.com/zh_cn/quick/latest/userguide/document-and-visual-creation.html)
- Start with a draft and make targeted follow-up edits. Upload a PowerPoint template when consistent presentation styling matters. [Source](https://docs.aws.amazon.com/zh_cn/quick/latest/userguide/document-and-visual-creation.html)

### Additional evidence

- 2026-11-30: AWS says agents can leave or answer comments, make tracked edits, and use their own visible cursor in shared files. Quick Docs starts customer preview in December, followed by Sheets and Slides in January 2027. [Source](https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work?ftag=YHF4eb9d17)
- 2026-11-30: The release introduces preview products; it does not show general availability. AWS also says Quick Sheets supports more than 500 common spreadsheet functions and pivot tables. [Source](https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work?ftag=YHF4eb9d17)
- 2026-11-30: The tools can connect documents, sheets, or slides to existing Quick-connected applications and AWS services, including Amazon S3 and Amazon Aurora. AWS says the resulting updates appear as source-linked suggestions. [Source](https://www.aboutamazon.com/news/aws/aws-quick-ai-for-work?ftag=YHF4eb9d17)

### Subsequent developments

- 2026-04-28: Amazon Quick made chat-based document and visual creation available. Users could generate and refine Word, Excel, PowerPoint, PDF, and image outputs. Document creation was available in Quick-supported AWS Regions, while visual creation was in preview in Northern Virginia and Oregon. [Source](https://aws.amazon.com/cn/about-aws/whats-new/2026/04/amazon-quick/)
- 2026-11-09: Amazon Quick was renamed AWS Quick. AWS said existing customers needed no action and could use the product as before. [Source](https://aws.amazon.com/cn/about-aws/whats-new/2026/11/amazon-quick-aws-quick/)

### Superseded guidance (retained for history)

- 2026-11-09: The name Amazon Quick is obsolete for the current product identity. AWS renamed it AWS Quick without changing existing customer usage. [Source](https://aws.amazon.com/cn/about-aws/whats-new/2026/11/amazon-quick-aws-quick/)

### Limits and open questions

- The subject label “aws-data-loss-physical-attack-2026” does not match the reviewed events, which concern AWS Quick productivity tools. No public evidence links these identities.
- AWS gives preview timing for the new editors but does not state their pricing, preview regions, enrollment process, or general-availability date in the reviewed announcement.
- The documented chat-based document-generation workflow predates the new Quick Docs, Sheets, and Slides editors. The reviewed public documentation does not establish that these editors are already accessible to every Quick user.

<!-- Retained base: 6b07645ab3138ca006667bb301ec514e06dc28b7; article blob: d3874aa6694f62901dac805ce5e6861816b1dcf5 -->

<!-- live-update:f4dd8564abf6ea5c5f750a04904f5ff17c3104abca2d4392f2772e29bdc807a0 -->
## 2026-12-02 — AWS Trainium3SR enters limited preview; Nvidia GPU plan predates re:Invent

AWS says Trainium3SR combines Trainium3 prompt processing with an SRAM-based decode chip in limited preview. AWS and Nvidia announced the additional 2 million GPU plan for 2027–2028 in August.

### Usage and practices

- Use Amazon Ergo through Amazon Bedrock. Do not assume direct Trainium3SR access. Select the global or US cross-Region inference profile because in-Region inference is not supported. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Call the bedrock-runtime endpoint with model ID global.amazon.ergo-1.0 or us.amazon.ergo-1.0. Supported APIs are Responses, Chat Completions, Converse, and InvokeModel. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Treat Trainium3SR capacity as limited preview. Confirm access before making it a production dependency. [Source](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)
- Use cross-Region inference, or choose another model, when strict single-Region residency is required. Ergo does not support in-Region inference. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Check Bedrock service quotas and request increases before scaling an Ergo workload. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Treat 2,200 tokens per second as AWS's maximum for the Ergo configuration. It is not a general application throughput guarantee. [Source](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)

### Additional evidence

- 2026-12-02: AWS specifies that Trainium3SR uses two chips. Trainium3 performs prefill, while the SRAM-based chip performs decode. The up-to-2,200 output-tokens-per-second figure is AWS's Ergo result. Availability is limited preview, with more capacity planned over coming months. [Source](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)
- 2026-12-02: The 2 million-GPU plan was announced on August 26, not first at re:Invent. It covers additional Blackwell Ultra, Rubin, and Rubin Ultra GPUs planned for 2027–2028. [Source](https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai)
- 2026-12-02: AWS and NVIDIA announced on August 26, 2026 that AWS planned to deploy 2 million additional NVIDIA GPUs across its global infrastructure in 2027–2028. [Source](https://www.aboutamazon.com/news/aws/aws-nvidia-2-million-gpus-ai)

### Subsequent developments

- 2026-08-26: AWS and NVIDIA announced plans to deploy an additional 2 million NVIDIA GPUs across AWS Global Infrastructure in 2027–2028. The plan spans Blackwell Ultra, Rubin, and Rubin Ultra. [Source](https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai)
- 2026-12-01: AWS introduced Trainium3SR in limited preview. Trainium3 handles prompt prefill, and an SRAM-based chip handles token decode. [Source](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)
- 2026-12-01: Amazon states that it announced Trainium4 in December 2025, with a goal of at least 6x Trainium3 compute and 4x its memory bandwidth. [Source](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)

### Superseded guidance (retained for history)

- 2026-08-26: The 2 million additional NVIDIA GPU commitment was a new re:Invent 2026 announcement. [Source](https://nvidianews.nvidia.com/news/aws-and-nvidia-to-deliver-2-million-additional-gpus-and-next-generation-infrastructure-for-agentic-and-physical-ai)
- 2026-12-01: Trainium4's published target was at least 6x Trainium3 compute and 4x memory bandwidth. [Source](https://www.aboutamazon.com/news/aws/aws-trainium3sr-ai-inference-chip)

### Limits and open questions

- The subject key names an AWS data-loss physical attack. The reviewed event and all corroborating sources concern AI inference hardware and GPU-capacity plans. No public source found connects them.
- AWS does not provide public eligibility, pricing, or a self-service enrollment path for Trainium3SR limited preview.
- No qualifying practitioner discussion was found in the searched community sources.

<!-- Retained base: c513a3f3803cf2b7987f23dc82391f85a713b4c8; article blob: fa0c5321d3a4d7f50dc62b0019fafb993fb51f74 -->

<!-- live-update:2d2d6d1b1a46a71da900baa54590d0321fd268f7e57b5b2df9d267389803559c -->
## 2026-12-04 — AWS re:Invent 2026 AI announcements include Ergo, Trainium3SR, Greenlight and DuckDB-powered Athena

AWS's briefing lists Amazon Ergo, Trainium3SR, AWS Greenlight in preview, Bedrock Gateway and smart routing in gated preview, and DuckDB-powered Athena in preview. AWS Context is generally available. The briefing reports no new update to the Middle East data-loss incident.

### Usage and practices

- Find the workloads, configuration and encryption keys whose only recoverable copy sits in one Region. Then define the recovery requirement for losing several data centers or a whole Region. [Source](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-is-different-in-the-cloud.html)
- Create an AWS Backup plan with a copy rule to a destination Region and vault for supported resources. Confirm first that the resource type supports cross-Region copy. [Source](https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html)
- For S3, configure cross-Region replication. Where failover is required, use bidirectional replication with Multi-Region Access Point failover controls. [Source](https://docs.aws.amazon.com/AmazonS3/latest/userguide/data-protection.html)
- Restore a representative recovery point in the destination Region. Validate application configuration, identities and keys there before relying on the plan. [Source](https://docs.aws.amazon.com/aws-backup/latest/devguide/restoring-s3.html)
- Multi-AZ deployment protects against zonal failure. It does not prove recovery from losing an entire Region, so when that risk matters, keep data and infrastructure definitions in another Region. [Source](https://docs.aws.amazon.com/whitepapers/latest/disaster-recovery-workloads-on-aws/disaster-recovery-is-different-in-the-cloud.html)
- Cross-Region backup copies can be scheduled or on demand. Account for resource support, cold-tier restrictions and the initial full copy. [Source](https://docs.aws.amazon.com/aws-backup/latest/devguide/cross-region-backup.html)
- Use S3 Versioning and Object Lock against accidental deletion or overwrite. Use replication or AWS Backup for a separate recoverable copy. [Source](https://docs.aws.amazon.com/AmazonS3/latest/userguide/data-protection.html)
- Check whether data-residency, contractual and key-management rules allow a usable recovery copy outside the affected jurisdiction. Record any exception as residual risk. [Source](https://www.infoq.cn/article/YWXyACETW4aRchQbSJE0)

### What practitioners say

- Practitioners debated whether the incident was a provider failure or a trade-off between architecture and cost. One view kept coming back: cross-Region recovery must cover application dependencies and be exercised repeatedly, not assumed from durability claims. (2026-09-23) [Source](https://news.ycombinator.com/item?id=49719249)

### Additional evidence

- 2026-12-04: The linked briefing is dated December 3 and covers re:Invent AI launches: Amazon Ergo, Trainium3SR, AWS Greenlight in preview, Bedrock Gateway and smart routing in gated preview, DuckDB-powered Athena in preview, and generally available AWS Context. It reports no update to the Middle East data-loss incident. [Source](https://www.aboutamazon.com/news/aws/aws-re-invent-2026-ai-news-updates)

### Subsequent developments

- 2026-03-01: AWS reported that objects struck the mec1-az2 data center in the Middle East (UAE) Region and caused sparks and fire. The other Availability Zones were then working normally. [Source](https://news.ycombinator.com/item?id=47209781)
- 2026-04-30: AWS reported the Bahrain Region unavailable after conflict-related damage. It told customers to recover resources in other Regions from remote backups. [Source](https://health.aws.amazon.com/health/status?eventID=arn%3Aaws%3Ahealth%3Aus-east-1%3A%3Aevent%2FMULTIPLE_SERVICES%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE_7EB95_9ACD11D39CE)
- 2026-09-15: AWS determined it could not restore resources and data hosted exclusively in Bahrain, because the damage spanned multiple Availability Zones. It separately determined that resources and data hosted exclusively in UAE Availability Zone mec1-az2 could not be restored. [Source](https://health.aws.amazon.com/health/status?eventID=arn%3Aaws%3Ahealth%3Aus-east-1%3A%3Aevent%2FMULTIPLE_SERVICES%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE_7EB95_9ACD11D39CE)

### Superseded guidance (retained for history)

- 2026-09-15: A multi-AZ deployment alone is sufficient to preserve access to data through a Region-wide physical disaster. [Source](https://health.aws.amazon.com/health/status?eventID=arn%3Aaws%3Ahealth%3Aus-east-1%3A%3Aevent%2FMULTIPLE_SERVICES%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE_7EB95_9ACD11D39CE)
- 2026-09-15: AWS can restore resources and data that were hosted exclusively in Bahrain or UAE Availability Zone mec1-az2 after this incident. [Source](https://health.aws.amazon.com/health/status?eventID=arn%3Aaws%3Ahealth%3Aus-east-1%3A%3Aevent%2FMULTIPLE_SERVICES%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE%2FAWS_MULTIPLE_SERVICES_OPERATIONAL_ISSUE_7EB95_9ACD11D39CE)

### Limits and open questions

- The December 4 item is a re:Invent AI-announcement briefing, while the subject label names a Middle East physical-damage and data-loss incident. No public source found establishes a factual connection between them.
- AWS Health states the operational consequences and recovery guidance. It does not attribute the physical damage to a named actor, so claims of a specific attacker are not treated as established here.
- The public Health page keeps the dated historical updates. It gives no exhaustive service-by-service inventory of unrecoverable customer data.


<!-- Retained base: 65410d90f7c5bf5d266a5c889d2769066772244d; article blob: 0010433dd9ec9841bedd7caf338b2101013041ff -->
