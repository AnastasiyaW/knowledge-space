---
title: "Google Antigravity: feature-swarm — Feature Swarm"
category: "projects"
date: 2026-11-30
tags: ["feature-swarm", "google-antigravity", "project"]
aliases: ["Google Antigravity: feature-swarm"]
---

# Google Antigravity: feature-swarm — Feature Swarm

Google Antigravity /swarm is a multi-agent coding command for developers who can split work across independent tracks.

**Development line:** project:google-antigravity · thread feature-swarm  
**Last event:** 2026-11-30 · 2 dated since 2026-11-10 · **Researched:** 2026-12-01 · confidence: medium

## What it is

Google Antigravity /swarm splits a coding task across named workers, a coordinator and a verifier. It supports parallel implementation, investigations, code review and tests. Workers share a board and may use separate working copies. The feature is still in preview. Use it when the work can be divided without overlapping edits.

## Development line

- **2026-11-10 — Google Antigravity: feature-swarm update.** Google rolled out Gemini 4 Carbon in Antigravity and introduced /swarm in preview. The release describes a coordinator that starts parallel workers and a verifier on a shared message board. /swarm began rolling out in the Antigravity App and CLI.
- **2026-11-30 — Google Antigravity lead discusses autonomous agents reshaping software engineering.** Google Antigravity lead Varun Mohan described autonomous agents and Gemini 4 reshaping everyday software engineering, according to a Google AI blog post.
  - The discussion names the related agentic capabilities: Orchestrator, /swarm and Remote Agents. It says /swarm uses parallel agents in isolated workspaces for migrations spanning dozens of files. Verifier agents run tests and challenge diffs. Carbon can handle architecture and verification while faster models handle routine edits. (2026-11-30) — <https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/>

## What changed

Google Antigravity /swarm is now documented as the multi-agent command for work that can be divided among independent files, packages, tests or investigation tracks. It uses a coordinator, named workers and a verifier on a shared board.

## How to use this

1. Choose a task that divides cleanly by file, package, test suite or investigation track. State the expected verification in the task prompt.
  — <https://antigravity.google/docs/swarm>
2. In an Antigravity project, enter \`/swarm\` followed by the task. In the App, insert the command from the composer, or enter it in the CLI.
  — <https://antigravity.google/docs/swarm>
3. Monitor assignments, worker reports and verifier results in the App Swarm pane or the CLI \`/swarm board\`. Steer the coordinator when priorities or scope change.
  — <https://antigravity.google/docs/swarm>
4. Review the verifier’s diff and test results before accepting the coordinator’s final report.
  — <https://antigravity.google/docs/swarm>

## Best practices

- Use /swarm for work with independent pieces. Use a normal agent for routine work and /boost for hard, tightly coupled debugging or refactoring.
  — <https://antigravity.google/docs/boost/>
- Describe the requested result and how to verify it, so the coordinator can assign non-overlapping ownership and a verifier.
  — <https://antigravity.google/docs/swarm>
- Assign a verifier and inspect its test results and diff review. A verifier normally serves two to four workers.
  — <https://antigravity.google/docs/swarm>
- Budget for parallel work. Each worker is an agent, so a swarm spends quota faster than a single conversation.
  — <https://antigravity.google/docs/swarm>

## What practitioners say

- One practitioner distinguishes /swarm as parallel worker-and-verifier coordination from Orchestrator’s single-session planner-and-executor approach. Another reports that Orchestrator availability can differ by account. (2026-12-01)
  — <https://www.reddit.com/r/google_antigravity/comments/1xv2mrg/what_is_the_difference_between_swarm_and/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- “feature-swarm” is not the public product name in the reviewed Google materials. The documented capability is \`/swarm\`.
- The official documentation describes current behavior but does not provide a public changelog date for every later change after the November 10 preview rollout.
- Model availability and organization-admin restrictions can vary by plan and account.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/ | How agents are reshaping software engineering | 2026-12-01 |
| https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity | Gemini 4 Carbon and /swarm | 2026-12-01 |
| https://antigravity.google/docs/swarm | Swarm \(/swarm\) | 2026-12-01 |
| https://antigravity.google/docs/boost/ | Boost deep reasoning \(/boost\) | 2026-12-01 |
| https://www.reddit.com/r/google_antigravity/comments/1xv2mrg/what_is_the_difference_between_swarm_and/ | What is the difference between /swarm and Orchestrator | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:google-antigravity, thread feature-swarm, 2 dated events 2026-11-10 → 2026-11-30.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:736b7320b538029380ff0dd00f67697b98e9118aa6128ae4f98f4ec66f22d3e2 -->
# Google Antigravity

Google Antigravity supports coordinated agent workflows for developers and scientific-literature review for human reviewers.

## 2026-12-01 — Google Antigravity expands coordinated agent workflows

Google Antigravity added Orchestrator routing between Gemini 4 Carbon and Hydrogen, `/swarm` workspaces with verifier agents, remote cloud-VM agents and integrations. The reported performance gains come from vendor benchmark measurements.

## 2026-12-01 — Google Antigravity adds scientific-literature skills

Google Antigravity added Dataset Curator and Citation Checker through its Scientific Literature plugin. They support source-linked data extraction and citation review for human reviewers.

### Usage and practices

- Give the agent a bounded task. Let it inspect context, plan, use tools, read the evidence and iterate. Review the resulting diff before accepting it. [Source](https://antigravity.google/docs/learn/how-agents-work)
- Use Orchestrator for multi-file work that benefits from a planner and faster executor. Use `/swarm` only when work separates across files or packages and needs an independent verifier. [Source](https://antigravity.google/docs/learn/how-agents-work)
- Install the Scientific Literature plugin and define the target data schema with the agent. Then inspect provenance links in the Curated Dataset Viewer or review citation findings in the Citation Check Viewer. [Source](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)
- Set clear task boundaries. Review plans and diffs before accepting edits or sensitive commands. Use automated tests and visual checks for verification. [Source](https://antigravity.google/docs/learn/how-agents-work)
- Keep repositories verifiable with fast deterministic tests, clear compiler or lint signals, isolated test environments and reusable project context. [Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
- For literature workflows, inspect source-linked extracted values. Manually assess inconclusive or nuanced citation-entailment findings. [Source](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)

### Additional evidence

- 2026-12-01: The update names the routed models. Orchestrator dynamically switches between Gemini 4 Carbon for planning or escalation and Gemini 4 Hydrogen for execution. It describes `/swarm` as parallel agents in isolated workspaces with verifier agents, and Remote Agents as cloud-VM workers that can be checked asynchronously. The 19% speed and 24% quota figures are vendor Terminal-Bench 4.0 measurements. [Source](https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/)
- 2026-12-01: The release includes Dataset Curator and Citation Checker in the Scientific Literature plugin. Paper Finder supports retrieving open-access PDFs, XML, figures and supplements. Dataset Curator links extracted fields to source locations. Citation Checker checks whether references exist and whether retrieved source text supports cited claims. [Source](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/)

### Limits and open questions

- The developer-agent and scientific-literature capabilities are documented as separate product surfaces. The public materials do not establish whether every feature has identical plan, region or account availability.
- No public practitioner page with an explicit, reliably recoverable publication date was retained.

<!-- Retained base: 4ef5c348f7389dc4f04ad7686f5ba8c81a26ef85; article blob: f189994dd321765723afb3c69d1d67466a4c555b -->
