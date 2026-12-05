---
title: "Google Cloud open-model distillation tuning"
category: "organizations"
date: 2026-12-04
tags: ["google-cloud", "google-cloud-europe-datacenter-power-outage-2026-10", "google_cloud_gemini", "organization"]
aliases: ["Google Cloud", "Google Cloud: google-cloud-europe-datacenter-power-outage-2026-10"]
---

# Google Cloud open-model distillation tuning

Google Cloud open-model distillation tuning trains a smaller Qwen 3 or Gemma 3 model from a managed GLM 5.2 teacher.

**Development line:** Google Cloud  
**Last event:** 2026-12-04 · 2 dated since 2026-05-08 · **Researched:** 2026-12-05 · confidence: high

## What it is

Google Cloud open-model distillation tuning is a Gemini Enterprise Agent Platform workflow. It is for teams that want a smaller, task-specific Qwen 3 or Gemma 3 model trained from a managed GLM 5.2 teacher.

It supports:

- one teacher
- eight listed student variants
- Cloud Storage training data
- tuning jobs created through the SDK

Training-data tokens, teacher API calls, storage and prediction are billed separately. It is a constrained open-model tuning feature, not evidence that Gemini itself is the teacher.

## Development line

- **2026-05-08 — Gemini Distillation Service enters Early Access.** The Google Cloud release notes introduced the separately named Gemini Distillation Service in Early Access. Users were told to request access.
- **2026-12-04 — Open-model distillation documentation updated.** The documentation updated on this date lists the exact lineup. GLM 5.2 MaaS is the only teacher. Students are Qwen 3 4B, 8B, 14B and 32B, plus Gemma 3 1B, 4B, 12B and 27B IT. Billing covers tuning tokens, teacher-model API calls, Cloud Storage and prediction. (2026-12-04) — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>

## What changed

Google Cloud documents open-model distillation tuning as a managed teacher-student workflow. GLM 5.2 MaaS is the listed teacher, and Qwen 3 or Gemma 3 IT models are the listed students. The separately named Gemini Distillation Service entered Early Access earlier. The current open-model documentation does not describe it as a workflow with a Gemini teacher.

## How to use this

1. Create or select a Google Cloud project, enable billing, and enable the Gemini Enterprise Agent Platform and Cloud Storage APIs.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
2. Prepare training data in Cloud Storage. Add a separate validation dataset where possible.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
3. Install google-genai and initialize a Vertex AI-backed Gen AI client for the project and region.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
4. Choose a supported Qwen 3 or Gemma 3 student model. In the tuning-job request, set the method to DISTILLATION and the teacher to GLM 5.2 MaaS.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
5. Monitor the job and evaluate the tuned model. Count the training, teacher-inference, storage and prediction charges.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>

## Best practices

- Use the global endpoint for tuning jobs, so the service can pick a supported region with free capacity.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
- Run the knowledge-distillation feasibility notebook before committing a dataset to a teacher-student pair.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
- Keep a validation dataset and evaluate the tuned model. A job that completes is not proof that it worked.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>
- Check the teacher-model quota. Estimate training-token and teacher-inference charges before launching a job.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning>

## What practitioners say

- One practitioner warns that compressed students can lose reasoning depth and edge-case reliability, even when benchmark results look similar. The advice is to test hard tasks directly. (2026-12-02)
  — <https://www.reddit.com/r/ArtificialInteligence/comments/1y7kfms/hugging_face_ceo_clem_delangue_distillation_is/>
- One practitioner suggests keeping the teacher model's licence and provenance with the resulting checkpoint, for later review. (2026-12-02)
  — <https://www.reddit.com/r/ArtificialInteligence/comments/1y7kfms/hugging_face_ceo_clem_delangue_distillation_is/>

## Superseded by this

- The claim that the December 2026 documentation update was the launch of Gemini Distillation Service is obsolete since 2026-05-08.
  — <https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes?hl=en>

## Still unknown

- The subject name supplied with this page mentions a Europe datacenter power outage, but the reviewed event and the public documentation are about model distillation. This page does not cover that outage.
- The public sources do not establish whether the open-model distillation page is the same product surface as the separately named Gemini Distillation Service, beyond both appearing in Gemini Enterprise Agent Platform documentation.
- The earlier standalone Gemini Distillation Service documentation, linked from the May release note, could not be opened in this research run. Its current access terms and supported models are unknown.

## Sources

| source | title | read |
|---|---|---|
| https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning | Supervised and distillation fine-tuning for open models | 2026-12-05 |
| https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/tuning/open-model-tuning?hl=zh-cn | 针对开放模型的监督式微调和提炼微调 | 2026-12-05 |
| https://docs.cloud.google.com/gemini-enterprise-agent-platform/release-notes?hl=en | Gemini Enterprise Agent Platform release notes | 2026-12-05 |
| https://www.reddit.com/r/ArtificialInteligence/comments/1y7kfms/hugging_face_ceo_clem_delangue_distillation_is/ | Hugging Face CEO Clem Delangue: “Distillation is good and healthy in AI” | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** Google Cloud open-model distillation tuning, 2 dated events 2026-05-08 → 2026-12-04.
- **Practical note:** the workflow uses one teacher (GLM 5.2 MaaS) and eight listed student variants. Keep a validation dataset, and estimate training-token and teacher-inference charges before launching a job.
- **Confidence:** high. The dated "Superseded by this" entries above say what is obsolete.
