---
title: "Perplexity: perplexity-hybrid-compute — Perplexity Hybrid Compute"
category: "organizations"
date: 2026-12-03
tags: ["organization", "perplexity", "perplexity-hybrid-compute"]
aliases: ["Perplexity", "Perplexity: perplexity-hybrid-compute"]
---

# Perplexity: perplexity-hybrid-compute — Perplexity Hybrid Compute

Perplexity: hybrid compute is Perplexity infrastructure used with Computer for security operations and incident response.

**Development line:** organization:perplexity · thread perplexity-hybrid-compute  
**Last event:** 2026-12-03 · 5 dated since 2026-10-24 · **Researched:** 2026-12-04 · confidence: high

## What it is

Perplexity: hybrid compute is Perplexity infrastructure operated with its Computer agent platform. It supports alert triage, log analysis, and incident response.

The setup combines application services, cloud controls, and agent-assisted monitoring. The public account describes an attempted credential-harvesting intrusion, not a public product named “hybrid compute.”

The disclosed attacker did not reach internal services, private customer data, or platform secrets. This is a security-operations disclosure, not a separately documented Perplexity offering.

## Development line

- **2026-10-24 — Perplexity: perplexity-hybrid-compute update.** The campaign began with disposable-account creation and low-volume reconnaissance against Perplexity infrastructure. (found in research)
- **2026-11-02 — Perplexity: perplexity-hybrid-compute update.** Perplexity Computer flagged high-rate SSRF and API probing, then escalated the activity to the security team. (found in research)
- **2026-11-04 — Perplexity: perplexity-hybrid-compute update.** Perplexity found the attacker’s exposed server, compiled indicators with Computer’s assistance, and notified two other companies whose workspaces appeared on that server. (found in research)
- **2026-12-02 — Perplexity: perplexity-hybrid-compute update.** Perplexity published its technical account of the campaign and stated that its controls blocked every probe. (found in research)
- **2026-12-03 — Perplexity reports attempted token theft by autonomous AI hacker agent.** Perplexity said that in late October to early November, an attacker used an autonomous agent built on a large language model to attack the company's infrastructure and obtain credentials for cloud and AI services. The report was published on 2026-12-03.
  - Perplexity’s dated account says the attacker used the open-source Cairn agent harness. It peaked at roughly 48,000 requests in 13 minutes across 28,000 guessed routes, rotated more than 40 disposable accounts and about 290 proxy addresses, and failed to access Perplexity internal services, private customer data, or platform secrets. The target credentials were intended to invoke two frontier models through Amazon Bedrock; Perplexity did not name those models. (2026-12-02) — <https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker>

## What changed

Perplexity expanded an attempted-token-theft account into a technical incident disclosure. It identified the attacker’s use of the Cairn agent harness, quantified the probing, documented the controls that blocked it, and separated its unaffected environment from unverified evidence about two other targets.

## How to use this

No verified usage steps yet - see the development line and the sources.

## Best practices

- Validate outbound URLs and enforce authorization checks at the connection stage so SSRF payloads cannot reach internal or link-local destinations.
  — <https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker>
- Correlate disposable accounts, source IPs, email domains, and callback hosts. Per-account rate limits alone did not reveal the campaign’s full scope.
  — <https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker>
- Cross-check application requests against cloud audit logs. Monitor the actor continuously and add targeted defense-in-depth controls during the incident.
  — <https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker>

## What practitioners say

- One r/Perplexity participant argues that the practical change is attack economics: autonomous agents can prioritize and repeat reconnaissance without a person coordinating every step. (2026-12-04)
  — <https://www.reddit.com/r/Perplexity/comments/1ycikw0/an_autonomous_ai_agent_spent_nearly_two_weeks/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- Public sources do not define “perplexity-hybrid-compute” as a standalone Perplexity product or service.
- Perplexity did not identify the two frontier models sought through Amazon Bedrock.
- Claims about impact at the two other companies derive from recovered attacker workspaces. Perplexity says the agent’s records may misread responses or overstate partial access.

## Sources

| source | title | read |
|---|---|---|
| https://www.perplexity.ai/en-GB/hub/blog/how-perplexity-defended-against-an-autonomous-ai-attacker | How Perplexity defended against an autonomous AI attacker | 2026-12-04 |
| https://www.bleepingcomputer.com/news/security/autonomous-ai-attack-targeted-perplexity-to-steal-cloud-credentials/ | Autonomous AI attack targeted Perplexity to steal cloud credentials | 2026-12-04 |
| https://www.unite.ai/zh-cn/perplexity-details-autonomous-ai-campaign-targeting-cloud-credentials/ | Perplexity详述针对云凭证的自主AI攻击行动 | 2026-12-04 |
| https://www.reddit.com/r/Perplexity/comments/1ycikw0/an_autonomous_ai_agent_spent_nearly_two_weeks/ | An autonomous AI agent spent nearly two weeks trying to breach Perplexity | 2026-12-04 |

## Agent brief {#agent-brief}

- **Subject:** organization:perplexity, thread perplexity-hybrid-compute, 5 dated events 2026-10-24 → 2026-12-03.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.
