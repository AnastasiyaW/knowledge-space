---
title: Nemotron 3.5 Lightning
category: projects
date: 2026-08-12
tags: [nemotron-3-5-lightning, nvidia-nemotron, nvidia_nemotron, project]
aliases: ["Nemotron 3.5 Lightning"]
---

# Nemotron 3.5 Lightning

**Development line:** `project:nvidia-nemotron` · thread `nemotron-3-5-lightning`  
**Last event:** 2026-08-12 · 1 dated since 2026-08-12 · **Researched:** 2026-09-05 · confidence: high

## What it is

Nemotron 3.5 Lightning — текстовая гибридная MoE-модель с 30B общих и 3B активных параметров для разработчиков агентных систем, чат-ботов и RAG. Возможности: рассуждение с переключателем thinking, tool use, код, длинный контекст до 1M токенов, speculative decoding; доступны NVFP4 и BF16 варианты. Практический предел: NVFP4 checkpoint занимает около 22 GB; NVIDIA указывает запуск на одной DGX Spark или H100. Вердикт: это исполнительная модель для частых агентных вызовов, а не замена более крупной модели для сложного планирования.

## Development line

- **2026-08-12 — Nemotron 3.5 Lightning public model and playground resources surfaced.** Вышла NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 — коммерчески применимый 30B/3B-active гибрид Mamba-2/MoE/attention с контекстом до 1M токенов; вместе с ним представлены BF16, NVFP4, DSpark/DFlash для speculative decoding и маршрутизация через NeMo Switchyard. Первичная карточка модели датирует релиз 2026-08-11, поэтому событие 12 августа отражает следующий день публикации/распространения, а не отдельную модель.

## What changed

2026-08-12: вышла NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 — коммерчески применимый 30B/3B-active гибрид Mamba-2/MoE/attention с контекстом до 1M токенов; вместе с ним представлены BF16, NVFP4, DSpark/DFlash для speculative decoding и маршрутизация через NeMo Switchyard. Первичная карточка модели датирует релиз 2026-08-11, поэтому событие 12 августа отражает следующий день публикации/распространения, а не отдельную модель. 2026-08-17: NVIDIA опубликовала разбор QAD-рецепта NVFP4: checkpoint сжат примерно с 66 GB BF16 до 22 GB; это документация к уже вышедшему checkpoint, не новый базовый релиз.

## How to use this

From 2026-08-12, practitioners should treat Nemotron 3.5 Lightning as a line with public model artifacts, a hosted playground, and related Switchyard tooling; select the specific published model or deployment path from those resources rather than relying on an unverified repost.

1. Для быстрого прототипа вызовите NVIDIA Build API через OpenAI-совместимый клиент с именем модели `nvidia/nemotron-3.5-lightning-30b-a3b`; задайте `enable_thinking` и ограничьте reasoning budget под задачу.
  — <https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b>
2. Для self-hosting запустите NVFP4 checkpoint через vLLM или SGLang и используйте возвращаемое `/v1/models` имя в OpenAI-совместимом клиенте.
  — <https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4>
3. В агентной системе направляйте в Lightning массовые действия — вызовы инструментов, проверку результатов и форматирование — а сложное планирование оставляйте более сильной модели.
  — <https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/>

## Best practices

- Сначала измерьте базовый NVFP4/BF16 путь на собственных задачах; speculative decoding выбирайте по concurrency: DSpark рекомендован для DGX Spark и низкой concurrency, а MTP — для средней и высокой.
  — <https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/>
- Не используйте маршрутизацию как неявный fallback: задайте явные правила, какой класс задач идёт в Lightning, и проверяйте качество и стоимость маршрутов через Switchyard.
  — <https://github.com/NVIDIA-NeMo/Switchyard>
- Для жёсткого лимита памяти рассматривайте NVFP4; QAD-рецепт NVIDIA предназначен для восстановления качества после агрессивной квантизации и требует отдельной проверки на целевых agentic benchmarks.
  — <https://developer.nvidia.com/blog/developing-nemotron-3-5-lightning-nvfp4-with-qad-using-nvidia-model-optimizer/>

## Superseded by this

- 2026-08-17: представление, что NVFP4 — только обычная post-training quantization, устарело для официального Lightning NVFP4 checkpoint: NVIDIA описывает QAD-дистилляцию поверх PTQ.
- 2026-08-12: для исполнения рутинных высокочастотных агентных шагов прежняя рекомендация назначать ту же крупную reasoning-модель на каждый вызов заменена архитектурой «планирование — сильная модель, исполнение — Lightning».

## Still unknown

- Нельзя по доступным первичным материалам установить точное время публикации всех пяти ссылок 12 августа; модельная карточка указывает release date 2026-08-11, поэтому расхождение в один день может быть следствием времени публикации или часового пояса.
- Заявления NVIDIA о скорости и бенчмарках не заменяют измерение на конкретном железе, версии сервера, concurrency и агентном harness.

## Sources

| source | title | read |
|---|---|---|
| https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 model card | 2026-09-05 |
| https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/ | NVIDIA Nemotron 3.5 Lightning Delivers Fast, Accurate Specialized Task Execution for Long-Running Agents | 2026-09-05 |
| https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b | nvidia/nemotron-3.5-lightning-30b-a3b on NVIDIA Build | 2026-09-05 |
| https://github.com/NVIDIA-NeMo/Switchyard | NVIDIA-NeMo/Switchyard | 2026-09-05 |
| https://developer.nvidia.com/blog/developing-nemotron-3-5-lightning-nvfp4-with-qad-using-nvidia-model-optimizer/ | Developing Nemotron 3.5 Lightning NVFP4 with QAD Using NVIDIA Model Optimizer | 2026-09-05 |

## Agent brief {#agent-brief}

- **Subject:** `project:nvidia-nemotron`, thread `nemotron-3-5-lightning`, 1 dated events 2026-08-12 → 2026-08-12.
- **Practical note:** From 2026-08-12, practitioners should treat Nemotron 3.5 Lightning as a line with public model artifacts, a hosted playground, and related Switchyard tooling; select the specific published model or deployment path from those resources rather than relying on an unverified repost.
- **Confidence:** high. Dated supersedes above are the authority for what is obsolete.

<!-- live-update:99150fbb26fb05c1e7476aab4c4cef1c64778e565132150ac0a954e6e4086a2a -->
# 2026-12-02 — NVIDIA publishes scientific post-training guidance for Nemotron 3.5 Super VL

NVIDIA publishes scientific post-training guidance for Nemotron 3.5 Super VL for teams building custom reinforcement-learning workflows.

The guide uses experimental data to build a custom reinforcement-learning environment with NeMo Gym. It then post-trains Nemotron 3.5 Super VL with NVIDIA NeMo RL. This is a Super VL workflow, not a Nemotron 3.5 Lightning release or Lightning-specific training recipe.

### Usage and practices

- Choose BF16 for higher-precision deployment, or NVFP4 when the serving stack and hardware support it. Confirm the model’s context and language limits before integration. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- Use Lightning for routine agent execution. Route complex planning to a stronger planning model when the application uses multiple models. [Source](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)
- Use the published Lightning recipe to choose supervised fine-tuning, PEFT, reinforcement learning, evaluation, or quantization stages for a customized checkpoint. [Source](https://docs.nvidia.com/nemotron/nightly/nemotron/lightning35/README.html)
- Use DFlash or DSpark only when their serving scenario matches the deployment. Measure the resulting system instead of assuming speculative decoding helps every workload. [Source](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)
- Start with the model card’s recommended sampling settings, temperature 1.0 and top\_p 0.95. Tune them only against a representative application evaluation. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- Reproduce or adapt the published evaluation recipes before comparing checkpoint results. Keep their container, prompt, inference, parser, and scoring settings. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- Treat Lightning as an execution-focused model in a routed system. Do not assume it is the right model for complex planning. [Source](https://developer.nvidia.com/blog/nvidia-nemotron-3-5-lightning-delivers-fast-accurate-specialized-task-execution-for-long-running-agents/)

### What practitioners say

- One practitioner testing on DGX Spark found that a constrained required-tool-call request could repeat the same call until the token budget ran out. They recommend testing the client’s tool-calling contract with the actual model and parser combination. (2026-08-12) [Source](https://dev.classmethod.jp/articles/dgx-spark-nemotron-3-5-lightning-first-touch/)

### Additional evidence

- 2026-12-02: The scientific post-training recipe is specifically for multimodal Nemotron 3.5 Super VL. Lightning is a 30B-total, 3B-active text model. This event should not be read as a Lightning release or Lightning-specific scientific-training guide. [Source](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)
- 2026-12-02: NVIDIA states that the guide starts with a raw experimental dataset, builds a custom RL environment with NeMo Gym, and applies RL with NVIDIA NeMo RL to post-train Nemotron 3.5 Super VL. [Source](https://developer.nvidia.com/blog/post-training-nvidia-nemotron-to-increase-accuracy-in-your-scientific-domain/)
- 2026-12-02: The NVIDIA blog is dated Dec 02, 2026. [Source](https://developer.nvidia.com/blog/post-training-nvidia-nemotron-to-increase-accuracy-in-your-scientific-domain/)

### Subsequent developments

- 2026-08-11: NVIDIA released the Nemotron 3.5 Lightning 30B-A3B checkpoint line, including BF16 and NVFP4 forms, for autonomous-agent and general instruction-following deployments. [Source](https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b/modelcard)
- 2026-10-14: NVIDIA published the technical overview for Nemotron 3.5 Super and Lightning. It documents Lightning’s 1M-token long-context phase and the DFlash and DSpark standalone speculative drafters. [Source](https://research.nvidia.com/labs/nemotron/Nemotron-3.5-Super-and-Lightning/)

### Limits and open questions

- No primary source found that presents the December 2 scientific post-training workflow as a Lightning-specific recipe. The cited guide names Nemotron 3.5 Super VL instead.
- No evidence was found that the scientific-domain drug-metabolism accuracy figures apply to Nemotron 3.5 Lightning.

<!-- Retained base: 3612f2547b4485a02c92a1388e8330818b941de1; article blob: 8fbfeab3ccc96e81a6ca297dfc0a92c109c7b561 -->
