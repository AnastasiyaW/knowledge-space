---
title: Amazon — Amazon generative AI platform and models
category: organizations
tags: [amazon, amazon-generative-ai-platform-and-models, amazon-nova, amazon_bedrock_codewhisperer, organization]
aliases: ["Amazon"]
---

# Amazon — Amazon generative AI platform and models

**Development line:** `organization:amazon` · thread `amazon-generative-ai-platform-and-models`  
**Events:** 2 dated, 2023-04-13 → 2024-12-04 · **Researched:** 2026-09-03 · confidence: medium

## What it is

Amazon — в этой линии AWS два разных рабочих пути: Amazon Bedrock — управляемая платформа для GenAI-приложений и агентов; Amazon Nova — собственное семейство моделей в Bedrock; Amazon Q Developer — помощник для кода, в который вошёл CodeWhisperer. Возможности: - открыть модели AWS и сторонних поставщиков через Model Catalog и API Bedrock; - прототипировать Nova 2 Lite и Sonic в playground или вызывать Nova 2 через Converse и InvokeModel; - использовать Q Developer в IDE для предложений кода и чата, пока поддержка плагинов действует. Ограничение: запрос Nova может выполняться до 60 минут, а поддержка IDE-плагинов Q Developer заканчивается 2027-04-30. Вывод: для нового GenAI-сервиса выбирайте Bedrock и нужную модель Nova или стороннего поставщика; CodeWhisperer/Q Developer не следует считать долгосрочным основанием новой IDE-интеграции.

## Development line

- **2023-04-13 — Amazon introduces Bedrock and expands its generative AI offering.** On 2023-04-13, Amazon introduced Amazon Bedrock as part of its entry into the generative AI platform market. The linked materials also place Amazon CodeWhisperer within this developer-facing AI expansion, making the post a material step in Amazon's generative AI development.
- **2024-12-04 — Amazon announces Amazon Nova models for Bedrock.** On 2024-12-04, Amazon announced the Amazon Nova family of AI models for use through Amazon Bedrock. This was a material development because it extended Amazon's generative AI line from a platform for model access toward named first-party model offerings.

## What changed

2023-04-13 — Amazon Bedrock вышел в ограниченном preview как API к базовым моделям AWS и сторонних поставщиков. В тот же день CodeWhisperer стал общедоступным помощником для кода в IDE с individual и professional уровнями. Это с начала были разные продукты: платформа инференса и кодовый помощник. 2023-09-28 (найдено сегодня) — Bedrock стал общедоступным: AWS добавила управляемый выбор моделей, provisioned throughput и интеграции с CloudWatch и CloudTrail; состояние preview закончилось. 2024-04-30 (найдено сегодня) — Amazon CodeWhisperer вошёл в Amazon Q Developer; самостоятельное наименование CodeWhisperer перестало быть текущим для IDE-продукта. 2024-12-04 — Amazon представила Nova в Bedrock: исходные Micro (только текст), Lite и Pro (мультимодальные), а также Canvas для изображений и Reel для видео; Premier был заявлен как следующая модель. 2026-08-17 (найдено сегодня) — AWS задокументировала, что поддержка IDE-плагинов Amazon Q Developer закончится 2027-04-30, и указывает Kiro как путь к сходным возможностям. 2026-09-03 (найдено сегодня) — текущие каталог Bedrock и документация Nova показывают более новую линию Nova 2, включая Lite и Sonic; для большинства сценариев AWS рекомендует Converse API. Не считайте набор моделей из анонса 2024 года полным текущим списком.

## How to use this

Since 2023-04-13, practitioners evaluating Amazon's AI stack should treat Bedrock as a core platform option; since 2024-12-04, they should also assess Amazon Nova alongside third-party Bedrock models for relevant workloads.

1. Для нового GenAI-приложения откройте Model Catalog Amazon Bedrock, выберите модель и проверьте разрешения AWS Marketplace: при корректных разрешениях модели доступны по умолчанию; затем запускайте playground или вызывайте InvokeModel либо Converse.
  — <https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html>
2. Для быстрого прототипа Amazon Nova 2 используйте Chat или Text playground с Nova 2 Lite либо Sonic; для приложения перейдите к Bedrock InvokeModel или Converse API.
  — <https://docs.aws.amazon.com/nova/latest/nova2-userguide/getting-started-nova-2.html>
3. В коде создайте клиент bedrock-runtime и вызывайте Converse с modelId и массивом сообщений; добавьте system-инструкцию, параметры инференса и потоковый ответ только когда это нужно интерфейсу.
  — <https://docs.aws.amazon.com/nova/latest/nova2-userguide/using-converse-api.html>
4. Для регулируемого сценария привяжите конкретный guardrail и его числовую версию к IAM-политике через условие bedrock:GuardrailIdentifier, чтобы запрос без нужной защиты был отклонён.
  — <https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-permissions-id.html>
5. Если команда временно продолжает Amazon Q Developer, установите расширение для IDE и войдите через AWS Builder ID или IAM Identity Center; одновременно заведите отдельный план миграции до 2027-04-30.
  — <https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-in-IDE-setup.html>

## Best practices

- По умолчанию выбирайте Converse: он даёт единый интерфейс для разных моделей; Invoke API оставляйте для случаев, когда требуется нативная схема конкретной модели.
  — <https://docs.aws.amazon.com/nova/latest/nova2-userguide/core-inference.html>
- Настройте read timeout клиента под долгие запросы Nova: AWS предупреждает, что отдельный инференс может занимать до 60 минут, и показывает конфигурацию на 3600 секунд.
  — <https://docs.aws.amazon.com/nova/latest/nova2-userguide/core-inference.html>
- Пишите простую однозначную инструкцию после контекста, отделяйте входные данные разделителями, явно задавайте формат результата и параметры инференса; изменения промпта проверяйте на отложенном наборе, а не только на примерах разработки.
  — <https://docs.aws.amazon.com/bedrock/latest/userguide/design-a-prompt.html>
- Не полагайтесь на добровольное подключение защиты вызывающим кодом: IAM должен требовать конкретные идентификатор и версию guardrail для каждого inference-запроса.
  — <https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-permissions-id.html>
- Перед принятием подсказки CodeWhisperer/Q Developer проверяйте код, URL исходного репозитория и лицензию, если система отметила сходство с публичным кодом; это не заменяется автоматическим принятием рекомендации.
  — <https://aws.amazon.com/ru/codewhisperer/>

## Superseded by this

- 2023-04-13 — статус Amazon Bedrock как limited preview устарел: сервис стал общедоступным 2023-09-28.
- 2023-04-13 — самостоятельное наименование Amazon CodeWhisperer как текущего IDE-продукта устарело: с 2024-04-30 он входит в Amazon Q Developer.
- 2024-12-04 — считать исходные Nova Micro, Lite, Pro, Canvas и Reel полным актуальным выбором моделей устарело: текущий каталог включает линию Nova 2, в том числе Lite и Sonic.
- До 2026-08-17 — совет строить новую долгоживущую IDE-интеграцию на Amazon Q Developer без миграционного срока устарел: объявлен конец поддержки именно IDE-плагинов 2027-04-30.

## Still unknown

- Amazon Nova/Bedrock и CodeWhisperer/Amazon Q Developer — две разные продуктовые линии AWS, а не один продукт и не последовательные версии; эта запись объединяет их только на уровне компании.
- Уведомление о 2027-04-30 относится именно к IDE-плагинам Amazon Q Developer; из проверенных источников нельзя вывести статус Q Developer CLI, консоли и остальных компонентов после этой даты.
- Доступность Nova, цены, квоты, Marketplace-условия и нужные разрешения зависят от региона и аккаунта AWS; в этой проверке не было доступа к конкретному аккаунту или региону.
- Анонс 2024 года планировал Nova Premier на первый квартал 2025 года; его текущая региональная доступность и цена отдельно не проверялись.
- Для Bedrock 2023-04-13 здесь использован датированный вторичный источник; отдельный первичный AWS-анонс limited preview не был получен.

## Sources

| source | title | read |
|---|---|---|
| https://techcrunch.com/2023/04/13/with-bedrock-amazon-enters-the-generative-ai-race/ | With Bedrock, Amazon enters the generative AI race | 2026-09-03 |
| https://aws.amazon.com/ru/codewhisperer/ | Генератор кода на основе искусственного интеллекта – Amazon CodeWhisperer – AWS | 2026-09-03 |
| https://aws.amazon.com/about-aws/whats-new/2023/04/amazon-codewhisperer-generally-available/ | Amazon CodeWhisperer is now generally available | 2026-09-03 |
| https://aws.amazon.com/about-aws/whats-new/2023/09/amazon-bedrock-generally-available/ | Amazon Bedrock is now generally available | 2026-09-03 |
| https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/doc-history.html | Document history for Amazon Q Developer User Guide | 2026-09-03 |
| https://www.aboutamazon.com/news/aws/amazon-nova-artificial-intelligence-bedrock-aws | Amazon Nova: Meet our new foundation models in Amazon Bedrock | 2026-09-03 |
| https://aws.amazon.com/bedrock | Amazon Bedrock – Build genAI applications and agents at production scale – AWS | 2026-09-03 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/model-cards.html | Models at a glance - Amazon Bedrock | 2026-09-03 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/model-access.html | Request access to models - Amazon Bedrock | 2026-09-03 |
| https://docs.aws.amazon.com/nova/latest/nova2-userguide/getting-started-nova-2.html | Getting started with Amazon Nova 2 - Amazon Nova | 2026-09-03 |
| https://docs.aws.amazon.com/nova/latest/nova2-userguide/using-converse-api.html | Using the Converse API - Amazon Nova | 2026-09-03 |
| https://docs.aws.amazon.com/nova/latest/nova2-userguide/core-inference.html | Core inference - Amazon Nova | 2026-09-03 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/design-a-prompt.html | Design a prompt - Amazon Bedrock | 2026-09-03 |
| https://docs.aws.amazon.com/bedrock/latest/userguide/guardrails-permissions-id.html | Enforce the use of specific guardrails in model inference requests - Amazon Bedrock | 2026-09-03 |
| https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-in-IDE-setup.html | Installing the Amazon Q Developer extension or plugin in your IDE - Amazon Q Developer | 2026-09-03 |
| https://docs.aws.amazon.com/amazonq/latest/qdeveloper-ug/q-developer-ide-end-of-support.html | Amazon Q Developer IDE plugins end of support - Amazon Q Developer | 2026-09-03 |

## Agent brief {#agent-brief}

- **Subject:** `organization:amazon`, thread `amazon-generative-ai-platform-and-models`, 2 dated events 2023-04-13 → 2024-12-04.
- **Practical note:** Since 2023-04-13, practitioners evaluating Amazon's AI stack should treat Bedrock as a core platform option; since 2024-12-04, they should also assess Amazon Nova alongside third-party Bedrock models for relevant workloads.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:627d9e6baa7ed2ef7bec03037cf411be6e595f805bf8b8250d766eedc307e302 -->
## 2026-11-26 — Amazon Trainium3 UltraServer benchmarked on AgentX with vLLM Neuron backend

The AgentX benchmark ran a 744B-parameter model in FP4 precision on Trainium3 UltraServer clusters. The vLLM Neuron integration worked directly over the NeuronLink-v4 and NeuronSwitch-v1 fabric.

## 2026-11-26 — Trainium3 UltraServer achieves 2.28x inference perf-per-dollar in SemiAnalysis model

SemiAnalysis modeling reported 2.28x more throughput per dollar for a 112-chip Trainium3 cluster than for NVIDIA GB300 NVL72. The workload was long-context and agentic, priced at $1.05 per chip-hour. The trade-off is worse P90 time-to-first-token latency.

### Usage and practices

- Provision an EC2 Trainium3 UltraServer cluster with the NeuronLink interconnect fabric. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)
- Deploy mixture-of-experts models on the native vLLM Neuron backend, so no custom serving wrapper is needed. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)
- Set wide expert parallelism and FP4 precision to get the most throughput out of the UltraServer chips. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)
- Aim at high-throughput, multi-turn agentic workloads with long input context and prefix caching, where cost per token dominates. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)
- Buffer or prefetch requests when P90 time-to-first-token matters, because the latency profile is asymmetric. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)
- Use the standard vLLM serving interfaces, so the model stays portable between AWS custom silicon and GPUs. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)

### Additional evidence

- 2026-11-26: The AgentX benchmark ran a 744B-parameter model (GLM-5.2/5.3) in FP4 precision. The traces were multi-turn agentic coding, with a median prompt length of 142,000 tokens and heavy prefix caching. The vLLM Neuron integration removed the custom proprietary wrappers and ran directly over the NeuronLink-v4 and NeuronSwitch-v1 fabric. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)
- 2026-11-26: The 2.28x performance-per-dollar figure was measured at a P90 interaction speed of 246 tokens/s/user on a 112-chip Trainium3 cluster. Latency is asymmetric: P90 time-to-first-token (TTFT) was 4.5 seconds on Trainium3 and 1.8 seconds on NVIDIA GB300 NVL72. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)

### Superseded guidance (retained for history)

- 2026-11-26: AWS Neuron hardware requires proprietary serving wrappers and custom runtime glue, so it cannot be a drop-in match for standard open-source engines. [Source](https://x.com/SemiAnalysis_/status/2125658708357128703)

### Limits and open questions

- Public search results from third-party sites (supercomputing.news, cryptobriefing.com, officechai.com, amazon.com) came back only as temporary search-engine redirects. There were no direct permanent article URLs, so they cannot be cited as secondary sources.
- General availability dates for EC2 Trn3 UltraServer instances are not announced. Neither are commercial on-demand prices beyond the modeled $1.05 per chip-hour hyperscaler TCO estimate.
- The benchmark release does not say how well FP4 quantization holds accuracy on broader production evaluation suites. Only the tested 744B MoE checkpoint was covered.

<!-- Retained base: 24e47c487718c6d5e8a3eb5e549a30b2eafa082d; article blob: fa4e0fedbdeb62150b3b249ceb0419c4e31768a8 -->

<!-- live-update:fa585553ec8831d34ca7b342013950e4c3328cf6f764c9a36929cbb06e8d4ca0 -->
# Amazon Ergo

Amazon Ergo is an open-weight text model for coding and agent workflows, offered through Bedrock or self-hosting.

## Development

- 2026-12-01: Amazon made Ergo available on Amazon Bedrock for software engineering and agentic workflows, with US and Global cross-Region inference. The announcement also says SageMaker AI can fine-tune the model with customer data. [Source](https://aws.amazon.com/about-aws/whats-new/2026/11/amazon-ergo-open-weight-foundation-model-amazon-bedrock/)
- 2026-12-02: Amazon released Ergo-1.0 for Bedrock and self-hosting. It is available through Bedrock cross-Region inference and as downloadable weights for self-hosting.
- 2026-12-02: Amazon documented local and managed deployment paths. The Ergo model card covers Bedrock APIs, vLLM, and SGLang. The published MXFP4 weights are a 626 GB download.
- 2026-12-02: Amazon's Ergo license requires a separate agreement before a qualifying Model-as-a-Service provider above the stated revenue threshold offers the model. Internal use and non-MaaS product features are excluded from that condition.

### Usage and practices

- Choose the managed route when you need Bedrock controls. Use `us.amazon.ergo-1.0` for US Geo inference or `global.amazon.ergo-1.0` for Global inference; in-Region inference is not supported. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- Call Ergo through the `bedrock-runtime` endpoint with Responses, Chat Completions, Converse, or InvokeModel. Then add its client-side tool-use and structured-output features to the agent loop. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- For self-hosting, choose the checkpoint precision that fits the deployment budget. Serve the model with vLLM or SGLang, and use the published chat template instead of constructing a prompt format ad hoc. [Source](https://huggingface.co/Amazon-FMR/Ergo?inference_api=true&inference_provider=featherless-ai)
- Treat the weights as open-weight, not unrestricted. Review the acceptable-use terms, the Model-as-a-Service revenue threshold, and the ban on reconstructing training data before redistribution or a hosted offering. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html)
- Use the documented 1M-token context and 128K-token output ceilings to bound agent tasks. Begin local experiments with temperature 1.0 and top\_p 0.99, as listed in the model card. [Source](https://huggingface.co/Amazon-FMR/Ergo?inference_api=true&inference_provider=featherless-ai)
- Check data residency before deployment. US Geo confines routing to listed US regions, while Global can route among enabled regions; neither choice is an in-Region endpoint. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)

### What practitioners say

- Some practitioners question whether a 626 GB download makes self-hosting realistic for most teams. They expect Bedrock to be the more workable route. (2026-12-02) [Source](https://news.ycombinator.com/item?id=50718402)
- Users say the license's safety and redistribution restrictions differ materially from an unrestricted open-source release. (2026-12-02) [Source](https://news.ycombinator.com/item?id=50718402)

### Additional evidence

- 2026-12-02: The commercial-revenue condition applies specifically to a Model-as-a-Service business. After the licensee and affiliates exceed US$20 million gross revenue in any consecutive 12-month period, a separate Amazon agreement is required before offering Ergo or a customized version as that service. Internal use and use as a component of a non-MaaS product are expressly excluded. The license also prohibits attempts to reconstruct training data. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-license.html)
- 2026-12-02: The managed release is Amazon Ergo-1.0. Bedrock supports Responses, Chat Completions, Converse, and InvokeModel through `bedrock-runtime`; it accepts and produces text, and is available only through US Geo or Global cross-Region inference, not in-Region inference. [Source](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- 2026-12-02: The downloadable MXFP4 checkpoint is 626 GB. MXFP8 and BF16 variants are 1.17 TB and 2.22 TB. The model card provides vLLM and SGLang serving examples and recommends temperature 1.0, top\_p 0.99, and up to 131,072 output tokens. [Source](https://huggingface.co/Amazon-FMR/Ergo?inference_api=true&inference_provider=featherless-ai)

### Limits and open questions

- Amazon's benchmark, speed, and cost figures are vendor-reported unless explicitly marked as an independently run public leaderboard result.
- The public materials establish checkpoint download sizes but do not provide a complete hardware-sizing guide for self-hosting each precision.
- The reviewed event date is 2026-12-02, while the primary release and Bedrock announcements are dated 2026-12-01. The event findings therefore add release details without changing the reviewed event date.


<!-- Retained base: b7eeda683d01542b8866cd15eca150ec831e299c; article blob: 8e66b577ade6927e822f5d7ae2e3567060343221 -->
