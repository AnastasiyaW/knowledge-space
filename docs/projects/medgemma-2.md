---
title: "MedGemma 2: medgemma-2-release — Medgemma 2 Release"
category: "projects"
date: 2026-12-04
tags: ["medgemma-2", "medgemma-2-release", "project"]
aliases: ["MedGemma 2: medgemma-2-release"]
---

# MedGemma 2: medgemma-2-release — Medgemma 2 Release

**Development line:** project:medgemma-2 · thread medgemma-2-release  
**Last event:** 2026-12-04 · 1 dated since 2026-12-04 · **Researched:** 2026-12-05 · confidence: high

## What it is

MedGemma 2 is a Gemma 4-based model family for healthcare developers. It covers medical text and image work, tool calling, FHIR and SQL query generation, clinical-score code generation, and grounded citations.

The 26B MoE model needs about 58 GB of inference memory at BF16. The E4B LiteRT-LM build is listed at about 4–5 GB. Run it inside a validated, clinician-supervised workflow, not for direct clinical decisions.

## Development line

- **2026-12-04 — Google releases MedGemma 2 open medical AI models.** Google introduced MedGemma 2, a family of open AI models for building healthcare applications. The compact E4B version runs fully offline on phones, tablets and laptops. The 26B model targets local computers and servers. Google reported higher results than base Gemma 4 models on four medical benchmarks. It presents the models as developer tools that still need regulatory review before clinical use.
  - The official technical announcement is dated 2026-12-03 and calls the release general availability. It names a 26B MoE model that activates 4B parameters per token, and an E4B model. It adds native tool calling and grounding, so the models do more than answer medical questions. (2026-12-03) — <https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/>
  - The 26B MoE targets hospital servers, private cloud or local hosting. The E4B targets mobile devices and offline workstations. Google lists roughly 58 GB of BF16 inference memory for the 26B MoE, 18 GB for BF16 E4B, and 4–5 GB for mixed-precision E4B LiteRT-LM. (2026-12-03) — <https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/>

## What changed

MedGemma 2 moves the MedGemma line from simple question answering toward clinical workflows with tools. It adds native medical tool calling and grounding. It comes in two sizes: 26B MoE for servers and local compute, and E4B for edge and offline devices.

## How to use this

1. Pick 26B MoE for multi-step, higher-throughput clinical tool workflows. Pick E4B for offline mobile and desktop apps. Match the choice to the documented hardware and memory requirements.
  — <https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/>
2. Connect only authorized patient-record, calculation, literature or institutional-guideline tools. Run any generated clinical-score code in a controlled environment.
  — <https://blog.google/innovation-and-ai/technology/health/medgemma-2/>
3. Validate and adapt the application for its use case, with clinical oversight, before deployment. Do not use model output directly for diagnosis, patient management or treatment recommendations.
  — <https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/>

## Best practices

- Treat the model as a starting point for a downstream healthcare application. Then validate it for the use case and adapt it in a meaningful way.
  — <https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/>
- Keep clinician verification possible: ground answers in supplied medical literature or institutional guidance, and cite the source passages.
  — <https://blog.google/innovation-and-ai/technology/health/medgemma-2/>

## What practitioners say

- One community commenter questioned the practical use case. Their view: it is mainly a tool for companies that integrate medical software into their own systems. (2026-12-04)
  — <https://www.reddit.com/r/machinelearningnews/comments/1yciz71/google_releases_medgemma_2_an_open_medical_model/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The public release material gives benchmark results reported by the vendor. It does not establish safety or effectiveness for any specific clinical deployment.
- No first-party public model-card URL has been independently verified.

## Sources

| source | title | read |
|---|---|---|
| https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers/ | Introducing MedGemma 2: Our most capable open model for health AI developers | 2026-12-05 |
| https://blog.google/innovation-and-ai/technology/health/medgemma-2/ | Introducing MedGemma 2: our most advanced open model for healthcare | 2026-12-05 |
| https://www.ithome.com/1/036/705.htm | 谷歌最强医疗 AI 模型：MedGemma 2 登场，查漏补缺辅助医生看病 | 2026-12-05 |
| https://www.reddit.com/r/machinelearningnews/comments/1yciz71/google_releases_medgemma_2_an_open_medical_model/ | Google releases MedGemma 2, an open medical model with FHIR tool calling | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:medgemma-2, thread medgemma-2-release, 1 dated events 2026-12-04 → 2026-12-04.
- **Practical note:** the usage and practice sections above carry the sources and the limits.
- **Confidence:** high. The dated supersedes above decide what is obsolete.
