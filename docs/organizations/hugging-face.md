---
title: Hugging Face
category: organizations
date: 2025-02-03
tags: [dreambooth-hackathon, hf-inference-providers, hugging-face, hugging-face-mcp, hugging-face-platform-evolution, huggingface-local-apps, organization]
aliases: ["Hugging Face"]
---

# Hugging Face

**Development line:** `organization:hugging-face` · thread `hugging-face-platform-evolution`  
**Last event:** 2025-02-03 · 4 dated since 2022-12-28 · **Researched:** 2026-09-04 · confidence: medium

## What it is

Hugging Face is a GitHub-style ML platform for teams that publish, evaluate, run, or connect models, datasets, and AI apps.

- Hub repositories for models, datasets, and Spaces.
- Inference Providers for compatible serverless models through one API.
- MCP access to Hub search, documentation, selected Spaces, Jobs, and Sandboxes.

## Development line

- **2022-12-28 — Hugging Face published materials for a DreamBooth hackathon.** Hugging Face linked a DreamBooth Hackathon page and a Colab notebook for diffusion workflows.
- **2024-05-24 — Hugging Face added a Local Apps product path.** Hugging Face linked Local Apps task code and a settings page to support local application workflows.
- **2024-06-05 — Hugging Face published a Spaces secrets disclosure.** Hugging Face disclosed secrets in Spaces, making credential security in Spaces a public concern for maintainers and users.
- **2025-02-03 — Hugging Face announced Inference Providers.** Hugging Face announced Inference Providers as a platform route to access inference through integrated providers.

## What changed

Hugging Face expanded from hosted model collaboration into a platform with local, routed, and agent-facing execution paths.

- 2022-12-28 — DreamBooth Hackathon gave a notebook path to personalize Stable Diffusion from a handful of images and publish models to the Hub. The contest ended in January 2023.
- 2024-05-24 — Local Apps added runnable local-runtime snippets to model pages. The linked mutable source covers llama.cpp, vLLM, SGLang, and MLX, but the May 2024 implementation is not pinned.
- 2024-06-05 — Following the May 31 Space-secrets disclosure, Hugging Face rotated affected tokens, removed organization tokens from Spaces, added KMS-backed secrets, and moved users to fine-grained tokens.
- 2025-02-03 — Recorded shortly after the January 28 launch, Inference Providers shifted serverless use from a single Hub endpoint to a provider-routed API with compatible model pages, SDK support, personal provider keys, and Hugging Face-routed billing.
- 2025-06-07 — Aligned with the June 6 official MCP Server launch, MCP-compatible assistants could search Hub resources and call selected Gradio apps. It launched as experimental.
- 2026-07-22 (found today) — MCP added the hf_fs navigation tool for repositories, storage, documentation, and papers, plus Sandboxes attached to buckets and repositories.

## How to use this

Review and remediate secrets used in Hugging Face Spaces after the 2024-06-05 Spaces disclosure. Evaluate Hugging Face Inference Providers as a provider-mediated inference access path after 2025-02-03 when selecting deployment workflows.

1. Create a fine-grained access token scoped to the repository or inference task, then authenticate a development machine with hf auth login.
  — <https://huggingface.co/docs/hub/en/security-tokens>
2. Create a model, dataset, or Space repository; set owner, visibility, and license; then upload through hf upload or Git/Xet.
  — <https://huggingface.co/docs/hub/en/repositories-getting-started>
3. Publish a Model Card in the repository README with intended uses, limitations, training information, datasets, and evaluation results.
  — <https://huggingface.co/docs/hub/en/model-cards>
4. For hosted inference, select a compatible Hub model and call it through InferenceClient with an explicit model and provider when the workload needs predictable routing.
  — <https://huggingface.co/docs/huggingface_hub/guides/inference>
5. For an agent workflow, open MCP Settings while signed in, use the generated client configuration, restart the client, then add only the Hub or Space tools needed for the task.
  — <https://huggingface.co/docs/hub/en/agents-mcp>
6. For a Space, select public, protected, or private visibility deliberately and put credentials in Space Secrets rather than source code or public Variables.
  — <https://huggingface.co/docs/hub/en/spaces-overview>

## Best practices

- Use one fine-grained token per application or usage; use OIDC Trusted Publishers for CI where available instead of storing a long-lived token.
  — <https://huggingface.co/docs/hub/en/security-tokens>
- Treat the Model Card as a release requirement: state intended use, known limits, training inputs and parameters, and evaluation evidence.
  — <https://huggingface.co/docs/hub/en/model-cards>
- Set an explicit Hub model ID and named provider in production; recommended models and automatic provider selection can change.
  — <https://huggingface.co/docs/huggingface_hub/guides/inference>
- Verify model-task-provider compatibility before deployment; a model hosted on the Hub is not automatically available from every inference provider.
  — <https://huggingface.co/docs/inference-providers/index>
- Keep Space secrets out of code and Variables; Secrets are private while Variables are publicly viewable and copied with duplicated Spaces.
  — <https://huggingface.co/docs/hub/en/spaces-overview>
- Use the MCP Settings-generated configuration and keep write-capable repository tools, Jobs, Sandboxes, and community Spaces opt-in.
  — <https://huggingface.co/docs/hub/en/agents-mcp>

## Superseded by this

- 2022-12-28 — DreamBooth Hackathon prize, certificate, and leaderboard-submission workflows are obsolete because the event ended in January 2023.
- 2024-06-05 — Guidance based on broad classic read/write tokens is superseded by per-application fine-grained tokens and short-lived OIDC-issued tokens for CI.
- 2025-02-03 — Assuming a single static hosted Inference API for every Hub model is superseded by provider compatibility and explicit provider selection.
- 2025-06-07 — Hand-written fixed MCP client configuration is superseded by the generated Settings configuration and hf_fs navigation.

## Still unknown

- Hugging Face combines a repository platform, local-runtime integration layer, inference gateway, Spaces platform, and MCP connector. These events reflect a platform chronology, not one single product migration.
- The 2025-06-07 post returned no readable content during research. Hugging Face's June 6 changelog independently confirms the MCP launch, but not the post's exact wording.
- The Local Apps reference points to mutable repository source rather than an immutable May 2024 revision, so its exact historical behaviour is unverified.
- Current prices, quotas, data-processing terms, and availability were not quoted because they vary by plan, model, and provider.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/dreambooth-hackathon | DreamBooth Hackathon | 2026-09-04 |
| https://github.com/huggingface/huggingface.js/blob/main/packages/tasks/src/local-apps.ts | local-apps.ts — huggingface.js | 2026-09-04 |
| https://raw.githubusercontent.com/huggingface/huggingface.js/main/packages/tasks/src/local-apps.ts | local-apps.ts raw source | 2026-09-04 |
| https://huggingface.co/blog/space-secrets-disclosure | Space secrets leak disclosure | 2026-09-04 |
| https://huggingface.co/blog/inference-providers | Welcome to Inference Providers on the Hub | 2026-09-04 |
| https://x.com/_akhaliq/status/1931013733406445702 | x.com status 1931013733406445702 | 2026-09-04 |
| https://huggingface.co/changelog/hf-mcp-server | Connect Your MCP Client to the Hugging Face Hub | 2026-09-04 |
| https://huggingface.co/changelog/mcp-improvements-jul-26 | MCP Server Enhancements | 2026-09-04 |
| https://huggingface.co/docs/hub/en/index | Hugging Face Hub documentation | 2026-09-04 |
| https://huggingface.co/docs/hub/en/repositories-getting-started | Getting Started with Repositories | 2026-09-04 |
| https://huggingface.co/docs/hub/en/model-cards | Model Cards | 2026-09-04 |
| https://huggingface.co/docs/hub/en/security-tokens | User access tokens | 2026-09-04 |
| https://huggingface.co/docs/inference-providers/index | Inference Providers | 2026-09-04 |
| https://huggingface.co/docs/huggingface_hub/guides/inference | Run Inference on servers | 2026-09-04 |
| https://huggingface.co/docs/hub/en/agents-mcp | Hugging Face MCP Server | 2026-09-04 |
| https://huggingface.co/docs/hub/en/spaces-overview | Spaces Overview | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `organization:hugging-face`, thread `hugging-face-platform-evolution`, 4 dated events 2022-12-28 → 2025-02-03.
- **Practical note:** After the 2024-06-05 Spaces disclosure, review and remediate any secrets used in Hugging Face Spaces; from 2025-02-03, evaluate Hugging Face Inference Providers as a provider-mediated inference access path when selecting deployment workflows.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:f62ca88eb3e2654fdb4652382fa74b3128a5b63cc592f232dae0fa33792aae59 -->
# 2026-11-28 — Five malicious GGUF repositories were reported on Hugging Face

2026-11-28 — Five malicious GGUF repositories were reported on Hugging Face, for people who download or run local models.

Security researchers reported five malicious GGUF model repositories and 2,428 recorded downloads. That figure does not measure infections. A later public check found the named repositories disabled.

## Usage and practices

- Find a model repository, then use the Hub’s client library, an integrated library, an Inference Provider or an Inference Endpoint for the intended workflow. [Source](https://huggingface.co/docs/hub/en/models-the-hub)
- Before downloading or running an artifact, inspect the repository and its file-level malware-scan status. [Source](https://huggingface.co/docs/hub/en/security-malware)
- Use organization access controls and repository roles when a team manages shared models, datasets or Spaces. [Source](https://huggingface.co/docs/hub/index)
- Treat malware-scan badges as checks to review. Scanning runs on commits for files smaller than 2 GB. A missing badge can mean scanning is pending or failed. [Source](https://huggingface.co/docs/hub/en/security-malware)
- For serialized model weights, prefer publishers you trust, signed commits or safer supported loading paths. Pickle deserialization can execute code. [Source](https://huggingface.co/docs/hub/en/security-pickle)

## What practitioners say

- Some local-model users recommend limiting downloads to established publishers. They also acknowledge that publisher reputation reduces rather than eliminates risk. (2026-11-30) [Source](https://www.reddit.com/r/LocalLLaMA/comments/1y80yjf/gguf_llm_models_with_hidden_malware_on_hugging/)

## Additional evidence

- 2026-11-28: The original research reported five malicious GGUF model repositories from two accounts after scanning 3,273,389 public repositories. It recorded 2,428 downloads, which is not a count of infections or affected people. [Source](https://malspark.com/blog/malicious-gguf-models-hugging-face/)
- 2026-11-28: A contemporaneous verification found the five named repositories marked disabled in Hugging Face’s public API on 28 November. It could not establish when the disabling occurred or whether local copies had been removed. [Source](https://onthewire.ai/article/open-source-security-project-malspark-says-five-gguf-models-on-hugging-face-were)
- 2026-11-28: A Chinese-language incident analysis distinguishes malicious model distribution from a compromise of Hugging Face infrastructure or a GGUF-parser escape. It notes that loading a file alone does not demonstrate payload execution. [Source](https://www.ohshit.app/zh/incidents/gguf-model-template-malware/)

## Limits and open questions

- The available public sources do not establish how many systems executed a payload, whether any users were compromised or the exact time each repository was disabled.
- The scanner documentation does not establish whether its malware scanner detected these particular GGUF files before external reporting.
- The event concerns untrusted artifacts hosted on the Hub. The evidence reviewed does not establish a Hugging Face infrastructure compromise.

<!-- Retained base: 4a10185435270b9a829fe9d4222aceab596efc9c; article blob: 93c1ffd5b4a04243c8000b928929e73e0daf79cd -->

<!-- live-update:3b93ee86e1484e22ead39d95916dbdc2165e22d3c3fa07af2a9b4bf3ccdf2e19 -->
## 2026-11-30 — Hugging Face publishes Fall 2026 open-source ecosystem report

The report records growth in public Hub assets. It says agents, tools and MCP infrastructure accounted for a larger share of new Spaces.

### Usage and practices

- Create a Hub repository for a model, dataset or application. Use its version history, metadata and collaboration controls to share the asset. [Source](https://huggingface.co/docs/hub/index)
- Create a Space with Gradio, Docker or static HTML. Push commits to its Git repository to trigger rebuilds and restarts. [Source](https://huggingface.co/docs/hub/en/spaces-overview)
- Create a token with inference permission. Then call an available model through InferenceClient or the OpenAI-compatible router. [Source](https://huggingface.co/docs/hub/en/models-inference)
- Publish model cards with limitations, biases, task metadata and evaluation results. This lets users assess fitness before deployment. [Source](https://huggingface.co/docs/hub/index)
- For CI publishing, use scoped OIDC trusted publishers. Pin repository, branch or workflow claims, and enable inference access only when the workload needs it. [Source](https://huggingface.co/docs/hub/en/trusted-publishers)

### What practitioners say

- One contributor reported that a remaining InferenceClient method still targeted the retired api-inference host. Most inference routing had moved to router.huggingface.co. Practitioners should test the specific client method they depend on instead of assuming that all legacy calls migrated together. (2026-09-12) [Source](https://github.com/huggingface/huggingface_hub/issues/4887)

### Additional evidence

- 2026-11-30: The report counted more than three million public models, one million datasets and 1.5 million Spaces. It estimated that two million repositories were added in the first ten months of 2026. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- 2026-11-30: The report said agents, tools and Model Context Protocol infrastructure made up about 20% of classifiable new Spaces during January–September 2026, compared with 3% in 2024. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)

### Limits and open questions

- The report describes public ecosystem activity. It is not a product-release changelog and does not by itself establish a change to a specific hosted service or API.
- The current Hub documentation reports two million AI apps, while the November 30 report counted 1.5 million Spaces. The reviewed material does not explain whether the scopes or measurement times differ.

<!-- Retained base: 48a4fb5dab76e107ee4e4746183e66b8e7b7e788; article blob: 6aefcef886512353930e1d7934a46cec421a84ef -->

<!-- live-update:6aa001e370f641cbb728960daecc4bcd21338fabebfa70fdff00cace46c6b210 -->
# Hugging Face

Hugging Face is the open AI ecosystem for those who choose, test and publish models.

## 2026-12-01 — Hugging Face: open models have come close to the closed frontier

Hugging Face's autumn review estimates the lag of leading open models at 2–5 months, at roughly a tenth of the cost. This is an aggregated estimate, not a universal result for every task.

## 2026-12-01 — Hugging Face published its autumn review of open AI

The review notes record-fast interest in Qwen3.8-27B on the Hub. Qwen, Kimi and DeepSeek were among the labs that released most of the most popular open models. At the same time, the gap for open models persists in scientific agentic tasks.

### Usage and practices

- Create or select a Hub repository and log in via the web interface or CLI. For large files, the documentation requires Git-Xet. [Source](https://huggingface.co/docs/hub/repositories-getting-started)
- Select a model through the Inference Providers filter or open its page. Then test the request in the Playground or via InferenceClient. [Source](https://huggingface.co/docs/hub/en/models-inference)
- Before deployment, read the model card: purpose, limitations, training data and evaluation results. [Source](https://huggingface.co/docs/hub/main/model-cards)
- When publishing a model, fill in the model card with purpose, limitations, training data and evaluation results. This makes the artifact verifiable and comparable. [Source](https://huggingface.co/docs/hub/main/model-cards)
- For a release, add the licence, related research, evaluation data and risk information per the Hub checklist. [Source](https://huggingface.co/docs/hub/en/model-release-checklist)
- For paid inference, issue a fine-grained token only with the needed permission. When price and routing matter, explicitly choose a provider or selection policy. [Source](https://huggingface.co/docs/inference-providers/main/index)

### What practitioners say

- A forum user notes that some Hub models have no connected Inference Provider. For them, they suggest a self-hosted server chosen by price and latency requirements, for example TGI. (2026-02-05) [Source](https://discuss.huggingface.co/t/how-are-you-deploying-hf-models-that-dont-have-inference-providers/172964)

### Additional evidence

- 2026-12-01: The primary report is dated 30 November 2026. It estimates the lag of leading open models behind the closed frontier at 2–5 months, at roughly a tenth of the cost. For GLM-5.3 it gives $3.99 per task versus $13.41 for Fable 5, with a one-percentage-point difference on DeepSWE. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- 2026-12-01: The report calls Qwen3.8-27B a record for early interest on the Hub: more than 13 thousand likes in the first month and more than 18 thousand in three months. The authors separately note the persisting lag of open weights on scientific tasks. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- 2026-12-01: The report says Qwen3.8-27B set the fastest uptake record, while most of the most-liked open models come from China-based labs including Qwen, Kimi, and DeepSeek. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- 2026-12-01: The report describes record-speed Hub engagement, identifies Qwen, Kimi, and DeepSeek among the most-liked open-model labs, and reports a continuing gap on scientific-research agent workflows. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- 2026-12-01: The report names Kimi among the China-based labs behind a majority of the most-liked open models and says Kimi K3 saw vertical first-month growth. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)
- 2026-12-01: The report names DeepSeek among the China-based labs behind a majority of the most-liked open models and reports DeepSeek V4.1 Flash’s scientific-workflow result. [Source](https://huggingface.co/blog/huggingface/state-of-os-hf-fall-2026)

### Limits and open questions

- The autumn material is a review of the open AI ecosystem, not an announcement of a single new Hugging Face feature.
- Performance and cost comparisons depend on individual benchmarks and their harness. They cannot be carried over to all workloads.
- The two entries for 1 December describe the same autumn report, not two independent platform changes.

<!-- Retained base: 4239d1e565dc9ed69a0d761884bc701b7d8b2b76; article blob: ff3940ab1d292f7cdaf0b25b2b3dfe44641fbd59 -->
