---
title: "Cryptography Incident Review Group (CIRG): cirg-rsa-ai-concerns-response — Cirg Rsa Ai Concerns Response"
category: "projects"
date: 2026-11-30
tags: ["cirg-rsa-ai-concerns-response", "cryptography-incident-review-group", "project"]
aliases: ["Cryptography Incident Review Group (CIRG): cirg-rsa-ai-concerns-response"]
---

# Cryptography Incident Review Group \(CIRG\): cirg-rsa-ai-concerns-response — Cirg Rsa Ai Concerns Response

Cryptography Incident Review Group \(CIRG\) reviews cryptographic advances and advises people handling disclosures and resilience.

**Development line:** project:cryptography-incident-review-group · thread cirg-rsa-ai-concerns-response  
**Last event:** 2026-11-30 · 1 dated since 2026-11-30 · **Researched:** 2026-12-01 · confidence: medium

## What it is

Cryptography Incident Review Group \(CIRG\) is a group of cryptographers. It reviews cryptanalytic advances and advises people disclosing a break, communicating with affected parties, and planning cryptographic resilience.

- Public assessment of lattice-cryptography findings.
- Contribution contact.
- Disclosure and resilience advice.
- Limit: no public incident-intake procedure or operating methodology is published.

Use its assessment as technical context, not as a replacement for an incident-response process.

## Development line

- **2026-11-30 — Cryptography Incident Review Group \(CIRG\) announced by Anthropic engineer Steve Weiss.** A post dated 2026-11-30 reports that Steve Weiss, an Anthropic engineer and cryptographer, announced CIRG, an independent group of researchers advising on cryptography-related breach disclosure and cryptographic resilience planning. Members reportedly attended a mid-November Lattice Frontier workshop at MIT. The post's claims about an Anthropic lattice-cryptanalysis breakthrough are rumor and unconfirmed. The group's website shows one 'Forthcoming statement' entry.
  - CIRG published an initial assessment of Anthropic's lattice-cryptography findings. It identifies a quantum quasi-polynomial-time algorithm for some Ring-LWE and Module-LWE variants. For current ML-KEM and ML-DSA parameters, the attack requires vastly more computation than previous impractical attacks and large-scale quantum computation. (2026-11-30) — <https://cirg.org/statements/1/>

## What changed

CIRG now has a public initial assessment, not only a forthcoming-statement listing. The assessment says the reported quantum algorithm concerns some Ring-LWE and Module-LWE variants. It does not compromise current ML-KEM or ML-DSA deployments or improve classical attacks on mainstream lattice systems.

## How to use this

1. Read CIRG's initial assessment. It distinguishes the reported asymptotic result from a practical compromise of current ML-KEM or ML-DSA deployments.
   — <https://cirg.org/statements/1/>
2. Use the listed contact address only to offer a contribution. The site does not publish an incident-submission workflow.
   — <https://cirg.org/>

## Best practices

- Continue the transition to post-quantum cryptography. Do not delay it because of this result.
  — <https://cirg.org/statements/1/>
- For current NIST post-quantum standards, select the highest security level each application can support.
  — <https://cirg.org/statements/1/>
- Use cryptographic agility. Consider hybrids based on different mathematical foundations so an individual scheme can be replaced quickly.
  — <https://cirg.org/statements/1/>

## Superseded by this

- The public state in which CIRG listed only a forthcoming statement is obsolete. CIRG now links to an initial assessment.
  — <https://cirg.org/>

## Still unknown

- CIRG has not published a public incident-submission process, response times, decision rules, or disclosure playbook.
- Its governance, funding, and formal independence arrangements are not described in the reviewed first-party material.
- The available public material does not establish how CIRG would handle a live cryptographic compromise beyond its general advisory remit.

## Sources

| source | title | read |
|---|---|---|
| https://cirg.org/ | Cryptography Incident Review Group | 2026-12-01 |
| https://cirg.org/statements/1/ | Initial Assessment of Anthropic’s Findings on Lattice Cryptography | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:cryptography-incident-review-group, thread cirg-rsa-ai-concerns-response, 1 dated events 2026-11-30 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.