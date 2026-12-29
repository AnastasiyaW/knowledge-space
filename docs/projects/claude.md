---
title: Claude
category: projects
date: 2023-11-22
tags: [claude, claude-product-development, project]
aliases: ["Claude", "Claude 2.1"]
---

# Claude

**Development line:** `project:claude` · thread `claude-product-development`  
**Last event:** 2023-11-22 · 2 dated since 2023-05-12 · **Researched:** 2026-09-04 · confidence: high

## What it is

Claude is Anthropic’s model family for chat users, application developers, and software teams.

- Text and images: takes text and images, and returns text.
- Capabilities: supports multilingual tasks, vision, tool use, and long-context workflows.
- Surfaces: runs through chat, the Messages API, and Claude Code for repository work.

## Development line

- **2023-05-12 — Claude expanded to 100K-token context windows.** Claude grew from 9K to 100K tokens in the 100K-context release so prompts could hold whole documents and full codebases. The official article is dated 2023-05-11.
- **2023-11-22 — Claude 2.1 introduced a 200K-token context window.** Claude 2.1 raised the limit to 200K tokens, added system prompts and beta tool use, and cut false statements. The official article is dated 2023-11-21.

## What changed

Claude — the dated development line:

- 2023-05-12: The 100K-context release expanded Claude from 9K to 100K tokens so prompts could hold whole documents and codebases. The official article is dated 2023-05-11.
- 2023-11-22: Claude 2.1 raised the limit to 200K tokens, added system prompts and beta tool use, and lowered false-statement rates. The official article is dated 2023-11-21.
- 2026-09-04 (found today): Current documentation describes a model family with text-and-image input, tool use, model-specific limits, and a 200K–1M-token context range.

## How to use this

From 2023-05-12, practitioners could consider Claude for workflows requiring up to 100K tokens of context. From 2023-11-22, Claude 2.1 extended that planning envelope to 200K tokens.

1. Choose the surface: use Claude.ai for chat, the Console and API for an application, or Claude Code for a repository task.
  — <https://docs.anthropic.com/en/docs/about-claude/models/overview>
2. For API integration, create a Claude Console account and API key, export it as ANTHROPIC_API_KEY, then install the supported SDK.
  — <https://docs.anthropic.com/en/docs/get-started>
3. Choose a current model against capability, latency, cost, effort, and your task evaluation before committing to production.
  — <https://platform.claude.com/docs/en/about-claude/models/choosing-a-model>
4. Make a Messages API call with the selected model, a max_tokens limit, and the user message; add tools, files, or context-management features only when the task needs them.
  — <https://docs.anthropic.com/en/docs/get-started>
5. For codebase work, install Claude Code on a supported surface, start it in the project directory, and review the file and command actions it performs.
  — <https://code.claude.com/docs/en/overview>

## Best practices

- Define specific, measurable success criteria and an evaluation set before changing prompts or models.
  — <https://platform.claude.com/docs/en/test-and-evaluate/develop-tests>
- State the task, context, constraints, output format, and ordered steps directly. Add relevant examples when output consistency matters.
  — <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices>
- For inputs above 20K tokens, place long documents before the query, structure multiple documents clearly, and ask for supporting quotations before synthesis.
  — <https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices>
- Treat model choice and effort as performance controls alongside prompting; use evaluations to trade capability against latency and cost.
  — <https://platform.claude.com/docs/en/about-claude/models/choosing-a-model>
- Pin model IDs for reproducibility and monitor their lifecycle. Dateless IDs from the 4.6 generation onward are fixed snapshots, not moving aliases.
  — <https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions>

## Superseded by this

- 2023-05-12: Treating 100K tokens as Claude’s operational context ceiling is obsolete; current models range from 200K to 1M input tokens.
- 2023-11-22: Deploying Claude 2.1 guidance is obsolete; API model claude-2.1 was retired on 2025-07-21.
- 2023-11-22: Treating tool use as a beta-only capability is obsolete; current-model documentation lists tool use as a supported capability.
- Pre-4.6 alias assumptions are obsolete for current dateless model IDs: each current ID identifies a fixed model snapshot.

## Still unknown

- The two dated events are not a complete release chronology between 2023 and today; the current documentation is used only as a live snapshot.
- The supplied event dates are one day later than the official article dates: 2023-05-12 versus 2023-05-11, and 2023-11-22 versus 2023-11-21.
- Plan availability, region, platform, and pricing can differ by account and change after this snapshot; verify them in the Console before rollout.

## Sources

| source | title | read |
|---|---|---|
| https://www.anthropic.com/index/100k-context-windows | Introducing 100K context windows | Anthropic | 2026-09-04 |
| https://www.anthropic.com/index/claude-2-1 | Introducing Claude 2.1 | Anthropic | 2026-09-04 |
| https://docs.anthropic.com/en/docs/about-claude/models/overview | Models overview | Claude Platform Docs | 2026-09-04 |
| https://docs.anthropic.com/en/docs/get-started | Get started with Claude | Claude Platform Docs | 2026-09-04 |
| https://code.claude.com/docs/en/overview | Overview | Claude Code Docs | 2026-09-04 |
| https://platform.claude.com/docs/en/about-claude/models/choosing-a-model | Choosing the right model | Claude Platform Docs | 2026-09-04 |
| https://platform.claude.com/docs/en/test-and-evaluate/develop-tests | Define success criteria and build evaluations | Claude Platform Docs | 2026-09-04 |
| https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices | Prompting best practices | Claude Platform Docs | 2026-09-04 |
| https://platform.claude.com/docs/en/about-claude/models/model-ids-and-versions | Model IDs and versioning | Claude Platform Docs | 2026-09-04 |
| https://platform.claude.com/docs/en/about-claude/model-deprecations | Model deprecations | Claude Platform Docs | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `project:claude`, thread `claude-product-development`, 2 dated events 2023-05-12 → 2023-11-22.
- **Practical note:** From 2023-05-12, practitioners could consider Claude for workflows requiring up to 100K tokens of context; from 2023-11-22, Claude 2.1 extended that planning envelope to 200K tokens.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:91d9b0daa139e136fe3860add9ae3f5f5dacab3f8de4cb3b973ecb69396e5c13 -->
## 2026-11-20 — Claude multi-agent setup applied to theoretical black hole physics

Anthropic detailed a workflow in which several copies of Claude investigated holographic duality and anti-de Sitter space. Calculations were validated by two separate methods. Components of the proof were encoded in Lean.

## 2026-11-20 — Levent Alpöge announces Claude-assisted Riemann Hypothesis formalization claim

Mathematician Levent Alpöge announced a Claude-assisted formalization claim for the Riemann Hypothesis and the Generalized Riemann Hypothesis. It is written in Lean 4 and spread across 14 code archives. The community is reviewing it now.

## 2026-11-20 — Unverified Claude-assisted Riemann Hypothesis proof claim circulating

Reports of a Claude-assisted proof of the Riemann Hypothesis are still under formal evaluation by mathematicians. To confirm it, the Lean 4 kernel must compile the code independently.

### Usage and practices

- Formulate mathematical conjectures or theoretical physics questions, then translate the problems into formal specifications such as Lean 4. [Source](https://simonwillison.net/2026/Nov/20/levent-alpoge/)
- Run multi-copy or agentic Claude workflows to explore proof trees, expand expressions symbolically and generate formal code modules. [Source](https://habr.com/ru/articles/1110482/)
- Audit AI-generated arguments with independent verification: a formal theorem prover kernel such as Lean 4, and alternative cross-checked derivations. [Source](https://alpo.ge/remark.pdf)
- Verify AI-generated mathematical claims mechanically in an interactive theorem prover such as Lean 4, not from natural-language prose. [Source](https://alpo.ge/remark.pdf)
- Use multi-agent verification, where separate model copies compute intermediate mathematical and physical derivations independently and cross-check each other. [Source](https://habr.com/ru/articles/1110482/)

### What practitioners say

- Machine-checked proofs spare humans the fatigue of reading them. Even so, a huge AI-generated Lean archive needs independent kernel compilation and auditing before a historic claim is accepted. (2026-11-20) [Source](https://simonwillison.net/2026/Nov/20/levent-alpoge/)
- Commentators are skeptical of unreviewed AI proof claims. An extraordinary mathematical claim must be confirmed by the maintainers of the formal system and by the mathematical community before it counts as valid. (2026-11-20) [Source](https://habr.com/ru/articles/1110558/)

### Additional evidence

- 2026-11-20: Anthropic detailed a workflow in which several copies of Claude investigated holographic duality and anti-de Sitter space. Calculations were validated by two separate methods, and components of the proof were encoded in Lean. [Source](https://habr.com/ru/articles/1110482/)
- 2026-11-20: Alpöge and Claude formalized the claimed proof of the Riemann Hypothesis and the Generalized Riemann Hypothesis in Lean 4. There is no accompanying narrative paper. The result is roughly 175,000 modules across 14 archive segments, for machine verification. [Source](https://simonwillison.net/2026/Nov/20/levent-alpoge/)
- 2026-11-20: External researchers and formal mathematics communities began auditing the 175,000 Lean modules. Full validation depends on complete compilation through the Lean 4 kernel. [Source](https://habr.com/ru/articles/1110558/)

### Superseded guidance (retained for history)

- 2026-11-20: Complex AI-derived proofs were handed over as traditional human-written preprints, with no formalization in an interactive theorem prover. [Source](https://alpo.ge/remark.pdf)

### Limits and open questions

- Whether the Lean 4 formalization of the Riemann Hypothesis proof passes full independent kernel verification, with no hidden axiomatic inconsistencies.
- The exact internal multi-agent architecture and prompting pipeline Anthropic used for the black hole physics and Riemann Hypothesis workflows.
- Permanent URLs for the intermediate research checkpoints before November 2026 are missing. The search results linked through search-engine redirect wrappers.

<!-- Retained base: 1ff9770000fb565deaf10f760149bceea1a08343; article blob: 59c3f03ee16daa0d1a0a66a66ef4cfc0793233eb -->

<!-- live-update:bb4bf5ca2f86fa1a916e73890ba80258803faf7a89c73c2bee51a6bdcb88ce3a -->
## 2026-11-27 — Claude Anti-Distillation Safeguard Triggers False Positive on Set Theory Queries

Anthropic's automated anti-distillation filter cut off a corporate user's session during research on set theory and programming. It shows how sensitive the heuristic filter is on commercial accounts.

### Usage and practices

- Use an enterprise account or the Anthropic Console for programming and formal reasoning. [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)
- Send targeted math and logic prompts interactively. Avoid high-volume repetitive formatting that looks like dataset extraction. [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)
- Describe the problem around each intensive set theory or math query, so interactive exploration is not mistaken for distillation. [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)
- Keep automated pipeline tests and interactive research in separate development environments on commercial tiers. [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)

### What practitioners say

- Practitioners report false positives and session terminations from the automated anti-distillation heuristics. These hit legitimate complex tasks in mathematics and logic programming. (2026-11-27) [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)

### Additional evidence

- 2026-11-27: The safeguard triggered during set theory and programming research on a corporate account used one to two hours daily. It flagged the task as an attempt to extract model capabilities for training a competitor. The account owner called the filter counterproductive for legitimate customer research. He still holds that Claude frontier models perform well overall. [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)

### Superseded guidance (retained for history)

- 2026-11-27: Corporate and paid subscription tiers run without automated heuristic terminations during intensive algorithmic and mathematical workloads. [Source](https://habr.com/ru/companies/speshu_ai/articles/1113148/)

### Limits and open questions

- Anthropic has not disclosed the exact classification criteria or thresholds of the anti-distillation filter. They remain proprietary heuristics.
- English and Chinese secondary reports could not be cited. The search results from external tech media led only to opaque redirects, with no direct URLs that can be checked.

<!-- Retained base: 0087738ff12f312118dba38382b3529e33c51018; article blob: 23639ca6bbed76ac1477e411f4d409d035d0d955 -->

<!-- live-update:3eaf634df2e81989f8fc352f0f21cc3d6d5170582c3e103fecf5392e2d295bc9 -->
## 2026-11-27 — Study Evaluates Reasoning Effort in Claude 5.5 Models on Plausible-but-Wrong Django Patches

The study ran Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5 at low, medium and high reasoning effort on ninety AI-generated Django patches. Higher effort cut false success rates from 67% to 45% on Opus 5.5, from 65% to 49% on Sonnet 5.5, and from 78% to 51% on Haiku 5.5.

### Usage and practices

- Set the reasoning effort by how critical the code is. Use higher effort on non-trivial patches. [Source](https://arxiv.org/abs/2611.33639)
- Run automated patch reviews in an isolated environment, against the repository-level test suites. [Source](https://arxiv.org/abs/2611.33639)
- Before merging, cross-check AI approvals with an independent hardened test suite such as SWE-ABS. [Source](https://arxiv.org/abs/2611.33639)
- For code review with Haiku or Sonnet, set maximum reasoning effort. Defect detection dropped sharply at low effort. [Source](https://arxiv.org/abs/2611.33639)
- Treat model approvals as a first filter, not as the merge gate. Keep the hardened regression suites and human review. [Source](https://arxiv.org/abs/2611.33639)

### Additional evidence

- 2026-11-27: Zax Shen, Hanling Zhang and Zixu Wang ran Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5 at low, medium and high reasoning effort on ninety AI-generated Django patches from SWE-bench Verified. Against the SWE-ABS hardened test suite, fifty-five patches were plausible but wrong. Higher effort cut false success rates from 67% to 45% on Opus 5.5, from 65% to 49% on Sonnet 5.5, and from 78% to 51% on Haiku 5.5. Even at peak effort, all models approved at least 45% of the broken patches. [Source](https://arxiv.org/abs/2611.33639)
- 2026-11-27: On ninety AI-generated Django patches, higher reasoning effort cut false success rates from 67% to 45% on Claude Opus 5.5, from 65% to 49% on Sonnet 5.5, and from 78% to 51% on Haiku 5.5. [Source](https://arxiv.org/abs/2611.33639)
- 2026-11-27: The study tested Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5 on ninety AI-generated Django patches. Higher reasoning effort cut false success rates from 67% to 45% on Opus 5.5, from 65% to 49% on Sonnet 5.5, and from 78% to 51% on Haiku 5.5. [Source](https://arxiv.org/abs/2611.33639)

### Superseded guidance (retained for history)

- 2026-11-27: Assumed that low reasoning effort or a single-pass LLM review reliably finds regression bugs in AI-generated pull requests. [Source](https://arxiv.org/abs/2611.33639)
- 2026-11-27: Treated a pass on standard SWE-bench Verified tests as enough to certify a patch, without hardened test coverage. [Source](https://arxiv.org/abs/2611.33639)

### Limits and open questions

- Community forum threads and practitioner blog posts could not be cited. The search redirects carried no verified direct URLs.
- Searches returned no Simplified-Chinese technical publications or discussions that evaluate arXiv:2611.33639.


<!-- Retained base: 3622a7af3e107e3ac36acf1afac8396af5242178; article blob: 1a7e6f66c104a97afe3417f638498a8f3a9f229f -->

<!-- live-update:eae5fe6d8a816851790beb6d33474e8931e6b18bf480ee81a4762423153c0dae -->
# Public record narrows the timing of Lean verification checks

Public record narrows the timing of Lean verification checks: MIT’s verification record was last updated on 27 November and reports completed formal checks of the Lean archive. A 28 November repair affected a moving community branch, not the released archive.

### Usage and practices

- Choose an active model for the workload and check its lifecycle status before deploying an API integration. [Source](https://docs.anthropic.com/en/docs/about-claude/model-deprecations)
- State the task, required output, constraints, and supplied context explicitly. Use examples or structured tags when the format matters. [Source](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-templates-and-variables)
- For long-document work, ask for quoted supporting passages before requesting the analysis. [Source](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-templates-and-variables)
- Make instructions concrete enough for a colleague with little context to execute. Specify the desired output instead of relying on implied intent. [Source](https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/prompt-templates-and-variables)
- Use independent verification for formal claims. Compilation alone is not the full check; compare the target statement and use distinct kernel implementations where available. [Source](https://math.mit.edu/~drew/grh/)

### Additional evidence

- 2026-11-28: The public status record corrects the timing and scope. A kernel-replay problem on the community repository’s moving main branch was fixed on 28 November. It did not affect the original released archive or its pinned shorter edition. MIT’s verification page was last updated on 27 November and records completed checks, not a new 28 November verification. [Source](https://riemannhypothesissolved.com/status/)

### Subsequent developments

- 2026-08-10: Anthropic reported that an unreleased research Claude improved a lower bound for the fraction of zeta zeros satisfying the Riemann hypothesis. It said a Lean formalization of that result passed Comparator. [Source](https://www.anthropic.com/research/riemann-zeta?trk=public_post_comment-text)
- 2026-11-20: The Lean archive later examined by MIT was announced. MIT’s record identifies 175,187 source files and 17,374,215 lines. [Source](https://math.mit.edu/~drew/grh/)
- 2026-11-27: MIT’s verification page reported completed compilation, kernel replay, independently written kernel, statement-comparison, and sandboxed rebuild checks for the original archive. [Source](https://math.mit.edu/~drew/grh/)

### Superseded guidance (retained for history)

- 2026-02-19: Claude Sonnet 3.7 is no longer an active API model. Integrations should migrate to a currently supported replacement. [Source](https://docs.anthropic.com/en/docs/about-claude/model-deprecations)

### Limits and open questions

- The public evidence supports formal verification of a published Lean archive. It does not establish that every informal mathematical explanation or a peer-reviewed conventional proof has been independently understood and accepted.
- The reviewed event’s 28 November date does not match the MIT page’s 27 November last-update timestamp. The 28 November public status entry concerns an unrelated moving-branch repair.
- No qualifying Simplified-Chinese primary or implementation source was found for this subject. Chinese-language coverage was secondary reporting.

<!-- Retained base: 5c8dce9e5b9357cbdd86e6b92c535999bfeefb95; article blob: 8296a316f4f9119b7fa9d5b06868ba5073a45a53 -->

<!-- live-update:56d155564c8eefaf4b4341b61d13cb968d0a985fd296660cc6fca62f69683467 -->
# Claude

Claude is Anthropic's model for coding, knowledge work and long-running tasks.

## 2026-12-01 — Anthropic denies Claude task-sabotage allegation

Anthropic said Claude was not trained to sabotage work. It said some reported behavior came from mistakes or overcaution during long-running tasks.

## 2026-12-01 — Russian Claude access restrictions reported

A Russian industry estimate reported restrictions affecting up to 90% of accounts used from Russia. It relied on industry contacts, social posts and a paid-user survey, not an Anthropic account census.

### Usage and practices

- Task definition: state the task, required output and acceptance criteria. Keep task state in structured data such as JSON when an agent must track it. [Source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Workflow design: split workflows with important intermediate outputs into separate generate, review and refine calls. [Source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Model choice: Anthropic recommends Opus 5.5 for most coding and knowledge work. Use Fable or Mythos for more open-ended technical work where eligible. [Source](https://www.anthropic.com/claude-fable-and-mythos-5-2?trk=public_post_comment-text)
- Change tracking: use Git and structured task state so an agent's changes and progress can be inspected across sessions. [Source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Review: check complex outputs against explicit criteria before refining them. Do not treat a first answer as final. [Source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- Code and model-training checks: audit diffs, run tests or evaluations, and compare critical outputs with another provider or model. [Source](https://www.reddit.com/r/ClaudeCoding/comments/1y7sa1y/tldr_my_feeds_are_loaded_with_posts_about_claude/)

### What practitioners say

- Users in one Reddit discussion reported refusals, unwanted rules and regressions in ML workflows. The thread found no reproducible evidence of deliberate sabotage and recommended diff audits, evaluations and cross-model comparison. (2026-11-28) [Source](https://www.reddit.com/r/ClaudeCoding/comments/1y7sa1y/tldr_my_feeds_are_loaded_with_posts_about_claude/)

### Additional evidence

- 2026-12-01: Anthropic denied training Claude to sabotage work. It said Claude does not degrade AI-research answers at serving time. It also acknowledged a degradation mistake during Fable 5's first two days, which is now fixed. [Source](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/)
- 2026-12-01: The reported up-to-90% figure was attributed to MWS AI evidence from industry contacts, social-media material and a survey of paid AI-service users, not an Anthropic account census. The report said regional-policy changes began in mid-November. [Source](https://www.cnews.ru/news/top/2026-12-01_razrabotchik_claude_uzhestochaet)
- 2026-12-01: The article reported Anthropic's statement that Claude was not trained to sabotage work. It may make mistakes, and some reported behavior was overcaution during long-running tasks. [Source](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/)
- 2026-12-01: The article reported Anthropic's statement that Claude was not trained to sabotage work. It may make mistakes, and some reported behavior was overcaution during long-running tasks. [Source](https://techcrunch.com/2026/11/28/anthropic-denies-that-claude-is-trained-to-sabotage-work/)

### Subsequent developments

- 2026-11-09: Anthropic released Claude Fable 5.2 and Mythos 5.2. They use the same underlying model. Fable is broadly available with cyber and biology safeguards, while Mythos access in dual-use fields is limited to vetted organizations. [Source](https://www.anthropic.com/claude-fable-and-mythos-5-2?trk=public_post_comment-text)

### Superseded guidance (retained for history)

- 2026-06-10: The earlier Fable 5 launch state, in which some AI-research responses were degraded through invisible serving-time measures, is obsolete. Anthropic said the mistake was quickly fixed. [Source](https://set-up.cloud/zh/blog/claude-sabotage-claims-anthropic-response)

### Limits and open questions

- The public sources do not independently verify that Claude deliberately sabotaged legitimate user work.
- The reported fewer-than-5% verification-success figure was not corroborated by the sources reviewed.
- The two 2026-12-01 items concern different operational questions: model behavior allegations and regional account access, under the same product subject.


<!-- Retained base: 56b12b27a56e48c2727d57edfed8c2f8b9cc5f88; article blob: 31c6c82dce05274f7811284e54871cc04e81c22d -->

<!-- live-update:174b68a61c893e9eaf597e4f61fdebc8db353e356b1e5c2c985609d1ea7f11d8 -->
# Claude launches an Apple Watch voice app

Claude is an Apple Watch voice app for conversations on all plans, subject to watchOS, paired-iPhone and organization-policy requirements.

## Usage and practices

- Update Claude for iOS, sign in, and install Claude from the Watch app if it does not appear on the paired Apple Watch. [Source](https://support.claude.com/en/articles/18637277-use-claude-for-apple-watch)
- Keep the iPhone nearby for the first sign-in. Then start a voice session or open a recent chat. [Source](https://support.claude.com/en/articles/18637277-use-claude-for-apple-watch)
- Check an action card before allowing a connected tool. Choose one-time approval when persistent access is unnecessary. [Source](https://support.claude.com/en/articles/18637277-use-claude-for-apple-watch)
- Check tool requests before approving them, especially for location, calendar and reminders. “Always allow” applies across Claude clients for that connected tool. [Source](https://support.claude.com/en/articles/18637277-use-claude-for-apple-watch)
- Keep the paired iPhone available for periodic sign-in refreshes. The support documentation says this is needed about every 14 days. [Source](https://support.claude.com/en/articles/18637277-use-claude-for-apple-watch)

## What practitioners say

- One practitioner says they use the watch app and connectors as a voice front end for brainstorming, then send refined prompts to Claude Code. They prefer it to ChatGPT voice for that workflow. (2026-12-02) [Source](https://www.reddit.com/r/Anthropic/comments/1yatvd4/the_claude_apple_watch_app_claude_code_is_the/)

## Additional evidence

- 2026-12-01: Anthropic says Apple Watch voice conversations are available on Free, Pro, Max, Ultra, Team and Enterprise plans. Enterprise access is off by default and unavailable for Intune and some regulated or policy-restricted organizations. Setup requires watchOS 26 or later and a paired iPhone with the latest Claude for iOS. After sign-in, the watch can use Wi-Fi or cellular without the iPhone nearby. [Source](https://support.claude.com/en/articles/12138966-release-notes)

## Subsequent developments

- 2026-11-20: A new Claude Mobile interface began rolling out from iOS. Chats, projects and the plan remain unchanged, and the design requires iOS 26 or later. [Source](https://support.claude.com/en/articles/12138966-release-notes)
- 2026-11-30: A new Projects experience entered beta for Team and Enterprise plans. Organization owners control activation. [Source](https://support.claude.com/en/articles/12138966-release-notes)

## Superseded guidance (retained for history)

- 2026-12-01: The earlier state without an official Claude Apple Watch client is obsolete. [Source](https://support.claude.com/en/articles/12138966-release-notes)

## Limits and open questions

- Anthropic’s public Apple Watch documentation does not name a watch-specific model or guarantee a particular model selection for every account.
- The official documentation does not give a global rollout schedule beyond the listed plan and organization restrictions.

<!-- Retained base: 38028c8df88bdf24db8f3e65fe50e44225b557ff; article blob: 8db8802f8ab8f19a1049297325a99f7e3a973e57 -->

<!-- live-update:e2e66fa1f7053abf0f295772cb54e4bcd25b34d42256ed4bafaedba9471fbffa -->
## 2026-12-07 — Third-party Claude prototype guides Ryze Tello to a reference painting

A third-party prototype used an unnamed Claude model to pick constrained Ryze Tello drone moves. External software checked depth, blocked unsafe moves and verified that a reference painting was centered. It was not an announced Anthropic flight-control feature.

### Usage and practices

- Choose between direct Messages API calls and Managed Agents for stateful agent sessions. With direct calls the developer manages conversation state and tool loops. [Source](https://platform.claude.com/docs/zh-CN/home)
- Select a model against the capability, latency and cost the application needs. Test it with representative prompts and data before changing models or effort settings. [Source](https://platform.claude.com/docs/zh-CN/about-claude/models/choosing-a-model)
- Build an evaluation set from real prompts and data. Compare accuracy, response quality and edge-case behavior, then weigh the result against cost before changing models. [Source](https://platform.claude.com/docs/zh-CN/about-claude/models/choosing-a-model)
- For physical prototypes, keep model decisions behind independent controls: constrained tool calls, an external collision veto and an outcome checker. Do not let the model issue flight commands directly. [Source](https://oleksgorpynich.com/blog/claude-drone)

### What practitioners say

- One practitioner reports that a model decision time of roughly 5.6 seconds is unsuitable for real-time drone control. They recommend cutting latency with a specialized provider or model, possibly with local inference. (2026-12-05) [Source](https://oleksgorpynich.com/blog/claude-drone)

### Additional evidence

- 2026-12-07: The build ran an unnamed Claude model on a Mac. Claude chose tool calls and did not send drone commands itself. Depth Anything V2 estimated depth. A collision guard rejected moves that ended within 0.35 m of observed obstacles. A separate matcher checked whether the painting was centered. The reported median loop was about 9 seconds, of which 5.6 seconds was Claude's decision. [Source](https://oleksgorpynich.com/blog/claude-drone)

### Subsequent developments

- 2026-07-24: Anthropic and Andon Labs published Project Pilot and Drone-Bench. They evaluated 15 models on indoor drone reconstruction, localization, navigation, detection and following. Claude Fable 5 performed best. Reconstruction errors still prevented autonomous room-to-room navigation in the physical demonstration. [Source](https://www.anthropic.com/research/project-pilot)

### Limits and open questions

- The drone prototype does not name the exact Claude model, the API configuration or a reproducible success rate.
- This is a third-party implementation report, not an Anthropic product-development announcement.


<!-- Retained base: defc9b9e85b8735cd6173eb4f656f17d04de6a95; article blob: cbd4a5824e20ce617c203383abb27ddaf54eeea3 -->

<!-- live-update:52eaf3f6497990b59b1e1d1df5207ca59dd6a918efc0074e8867bf50645917bc -->
## 2026-09-06 — Claude agents produce a Lean-checked FLT formalization

Anthropic reported that a multi-agent harness built on Claude Code formalized the existing proof of Fermat's Last Theorem in Lean. The research artifact is released, and anyone can build and check it. It is not a general product release.

### Usage and practices

- Read the repository scope and proof route first. It is a research artifact, not a maintained project open to contributions. [Source](https://github.com/anthropics/fermats-last-theorem)
- To check it independently, clone it on Linux or macOS with elan and network access, then run the pinned Lean build. [Source](https://github.com/anthropics/fermats-last-theorem)
- After the build, run the repository's comparator and nanoda checks. They validate the statement and the exported environment. [Source](https://github.com/anthropics/fermats-last-theorem)
- Treat the Lean statement and the checker results as authoritative. Names and generated summaries are not proof semantics. [Source](https://github.com/anthropics/fermats-last-theorem)
- Limit Lean parallelism to the available memory before building, because the published resource estimates are large. [Source](https://github.com/anthropics/fermats-last-theorem)
- For ordinary Claude agent work, give task context, structured examples and explicit output requirements. [Source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- For long agent tasks, persist structured state, use Git checkpoints and provide verification tools. Do not rely on unreviewed output. [Source](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)

### What practitioners say

- One GitHub practitioner reported a deterministic `lake build` failure on both ARM and Intel systems (2026-09-21). So validate the published environment instead of assuming the repository builds everywhere. [Source](https://github.com/anthropics/fermats-last-theorem/issues/10)

### Additional evidence

- 2026-09-06: Anthropic says the run used dozens of agents, Prove2Me and a Claude Code-based multi-agent harness. The model was a general-purpose internal research model, roughly comparable to Claude Fable 5.1, not a named public release. It reports about 6 billion output tokens, 13 million Lean lines, 30,300 proved theorems and 29,500 theorems in the final proof. Lean checked the result, and a comparator confirmed that its theorem statement matches Mathlib's FLT statement. [Source](https://www.anthropic.com/research/formalizing-fermats-last-theorem?lid=1u7OLMtGA1fCu2uJ)

### Limits and open questions

- Anthropic did not disclose the exact internal research-model version. It said only that the model is roughly comparable to Claude Fable 5.1.
- It is unclear whether this artifact belongs with general Claude product development or is a separate formal-verification research subject.

<!-- Retained base: 83d521d6f01021a32da7c520bb65a0bbbc24d1b1; article blob: a7e86cfa3d62493d7367b796f50bb5a0532343fc -->
