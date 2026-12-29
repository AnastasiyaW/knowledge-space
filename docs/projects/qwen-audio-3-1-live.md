---
title: "Qwen-Audio-3.1-Live"
category: "projects"
date: 2026-11-30
tags: ["project", "qwen", "qwen-audio-3-1-live", "qwen-model-and-capability-releases", "qwen-video", "qwen_model_updates"]
aliases: ["Qwen", "Qwen-Audio-3.1-Live", "Qwen3.5-122B-A10B-FP8"]
---

# Qwen-Audio-3.1-Live

Qwen includes Qwen-Audio-3.1-Live, a QwenCloud speech-to-speech service for voice agents that converse while software handles tasks.

**Development line:** project:qwen-audio-3-1-live · thread qwen-model-and-capability-releases  
**Last event:** 2026-11-30 · 8 dated since 2026-03-03 · **Researched:** 2026-12-01 · confidence: high

## What it is

Qwen-Audio-3.1-Live is a QwenCloud real-time speech-to-speech service for voice agents that need to converse while an application or backend model handles tasks.

- Simultaneous audio input and output.
- Client and Responses task modes.
- Function calling.
- WebSocket, WebRTC, and AOQ access.

The system instructions and function configuration allow 65,536 tokens. Each session is billed for at least three seconds.

Choose it for live voice workflows with task delegation. Use a simpler realtime voice model when the application does not need that coordination layer.

## Development line

- **2026-03-03 — Qwen3.5-122B-A10B-FP8 checkpoint reference.** On 2026-03-03, the Qwen development line included a link to the Hugging Face repository named Qwen/Qwen3.5-122B-A10B-FP8. This is a dated reference to a distinct Qwen model checkpoint. The supplied evidence does not establish release notes, capabilities, or licensing terms.
- **2026-06-30 — Qwen3-ASR-1.7B-hf checkpoint reference.** On 2026-06-30, the Qwen development line included a link to the Hugging Face repository named Qwen/Qwen3-ASR-1.7B-hf. Its ASR-oriented model name extends the recorded Qwen line into speech recognition. No additional claim comes from the accompanying link.
- **2026-11-23 — Qwen update.** Qwen’s Chinese model changelog listed qwen-audio-3.1-live as supporting real-time voice dialogue while an application or backend model processes tasks. The voice model can continue speaking about task progress and results.
- **2026-11-30 — Alibaba Qwen releases Qwen-Audio-3.1-Live full-duplex voice model.** Alibaba Qwen opened access to Qwen-Audio-3.1-Live, a real-time full-duplex voice model that runs agentic tasks in the background. It uses an Interleaved Dual-Stream architecture, a Real-time Task Harness with Client and Responses modes, and WebSocket access through QwenCloud and Alibaba Cloud Model Studio with per-second billing for active sessions.
- **2026-11-30 — Qwen-Audio-3.1-Live voice model update released.** Qwen released an update to its voice live model that listens and speaks simultaneously. It handles barge-in interruptions, keeps user and model state tracks synchronized, runs background tasks with function calling, supports WebSocket/WebRTC access, and charges $0.00071 per second with a limit of 5 concurrent WebSocket connections.
- **2026-11-30 — Qwen-Audio-3.1-Live voice model released by Alibaba.** Alibaba’s Qwen team introduced Qwen-Audio-3.1-Live, a real-time voice dialogue model that listens and speaks simultaneously while a background model handles complex tasks. It supports two modes \(Client and Responses QwenCloud\), streams audio over WebSocket through WebRTC or AOQ, and costs $2.56 per hour of conversation plus background model usage. The post says Qwen has not published its own benchmarks.
- **2026-11-30 — Alibaba Qwen releases Qwen-Audio-3.1-Live voice dialogue model.** Alibaba’s Qwen team presented Qwen-Audio-3.1-Live, a full-duplex voice model that listens and speaks simultaneously while a background model handles complex tasks. It offers two modes \(client-side API handling and Responses mode through QwenCloud\), streams audio over WebSocket on five connections through WebRTC or AOQ, and lists pricing of $2.56 per hour of conversation plus background model usage. The post says Qwen has not published its own benchmarks.
- **2026-11-30 — Alibaba Qwen releases Qwen-Audio-3.1-Live full-duplex voice model.** Alibaba Qwen made Qwen-Audio-3.1-Live available. It runs background reasoning and agent tool calls without pausing the conversation. It offers Client and Responses modes for the Real-time Task Harness and WebSocket access through QwenCloud and Alibaba Cloud Model Studio with per-second billing for active sessions.
- **2026-11-30 — other reporting on this date.**
  - The model documentation sets a 65,536-token combined limit for frontend system instructions and function configuration. It says backend-model usage in Responses mode is billed separately by backend token use. (undated) — <https://docs.qwencloud.com/models/qwen-audio-3-1-live>
  - The official model page confirms $0.000710 per second in Singapore, a three-second minimum session charge, billing during text, silence, and idle time, and a maximum of five concurrent WebSocket connections. (undated) — <https://docs.qwencloud.com/models/qwen-audio-3-1-live>
  - The documented endpoint uses \`model=qwen-audio-3.1-live\`. After connection, the application selects the frontend speech model through \`session.update\`. The public model page does not publish vendor benchmark results. (undated) — <https://docs.qwencloud.com/api-reference/qwen-audio-live/websocket-access>
  - QwenCloud’s Realtime API overview lists qwen-audio-3.1-live as supporting WebSocket, WebRTC, and AOQ. These are documented access methods, not separate model variants. (undated) — <https://docs.qwencloud.com/api-reference/realtime-api/overview>
  - The maintained integration guide says the voice frontend may continue asking questions and reporting progress while a Client-mode application or Responses-mode configured backend completes work. It also marks the former \`/api-ws/v1/realtime\` path as no longer maintained. (undated) — <https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live>

## What changed

2026-11-23 — Qwen’s Chinese model changelog listed qwen-audio-3.1-live for real-time voice conversation. The foreground voice interaction continues while an application or backend model handles a task.

Current documentation deprecates the former Qwen-Audio-Live WebSocket route while keeping it available. It recommends the maintained \`/api-ws/v1/live\` route instead.

## How to use this

1. Choose Client mode when the application must run its own agents or business workflow. Choose Responses mode when QwenCloud should invoke the configured backend model. Define business tools through function calling.
  — <https://docs.qwencloud.com/models/qwen-audio-3-1-live>
2. Open a WebSocket session against the Singapore or Beijing \`/api-ws/v1/live\` endpoint with \`model=qwen-audio-3.1-live\` and a Bearer DashScope API key.
  — <https://docs.qwencloud.com/api-reference/qwen-audio-live/websocket-access>
3. Send \`session.update\`, wait for \`session.updated\`, then stream Base64-encoded 16 kHz, 16-bit mono PCM through \`session.input\_audio.append\`. Decode returned 24 kHz, 16-bit mono PCM audio deltas.
  — <https://docs.qwencloud.com/api-reference/qwen-audio-live/websocket-access>
4. Use the model for real-time conversations that need task delegation. It is not the default choice for ordinary low-cost voice chat.
  — <https://docs.qwencloud.com/developer-guides/speech/s2s-models>

## Best practices

- Migrate integrations from \`/api-ws/v1/realtime\` to \`/api-ws/v1/live\`. The old route remains available but is no longer maintained.
  — <https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live>
- End idle sessions explicitly, or avoid them. Silence and idle time count as billable session duration, with a three-second minimum per connection.
  — <https://docs.qwencloud.com/models/qwen-audio-3-1-live>
- Reserve Qwen-Audio-3.1-Live for voice conversations with task delegation. QwenCloud’s model-selection guide distinguishes it from its Realtime models for ordinary voice-assistant and customer-service conversations.
  — <https://docs.qwencloud.com/developer-guides/speech/s2s-models>

## Superseded by this

- Use \`/api-ws/v1/realtime\` as the default Qwen-Audio-Live WebSocket route.
  — <https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live>

## Still unknown

- The five 2026-11-30 records overlap substantially. Public evidence supports the product facts, but it does not establish that they were five distinct release or update actions.
- The official Chinese changelog dates the model listing to 2026-11-23, while the reviewed event set dates all five records to 2026-11-30. The available public material does not resolve whether the latter is a later announcement, a regional availability change, or a duplicate intake date.
- No public practitioner report with direct hands-on experience specific to Qwen-Audio-3.1-Live was located in the research run.
- QwenCloud documentation does not publish a vendor benchmark table for this exact model page. Benchmark claims from secondary coverage were therefore excluded.

## Sources

| source | title | read |
|---|---|---|
| https://www.qwencloud.com/models/qwen-audio-3.1-live | Qwen-Audio-3.1-Live — QwenCloud | 2026-12-01 |
| https://docs.qwencloud.com/models/qwen-audio-3-1-live | qwen-audio-3.1-live — QwenCloud documentation | 2026-12-01 |
| https://docs.qwencloud.com/developer-guides/speech/qwen-audio-live | Qwen-Audio-Live — QwenCloud developer guide | 2026-12-01 |
| https://docs.qwencloud.com/api-reference/qwen-audio-live/websocket-access | Qwen-Audio-Live WebSocket access — QwenCloud | 2026-12-01 |
| https://docs.qwencloud.com/api-reference/realtime-api/overview | Realtime API overview — QwenCloud | 2026-12-01 |
| https://docs.qwencloud.com/developer-guides/speech/s2s-models | Speech-to-speech overview — QwenCloud | 2026-12-01 |
| https://platform.qianwenai.com/docs/changelog/models | 模型上架与更新 — 千问AI平台 | 2026-12-01 |
| https://platform.qianwenai.com/docs/models/qwen-audio-3-1-live | qwen-audio-3-1-live — 千问AI平台 | 2026-12-01 |

## Agent brief {#agent-brief}

- **Subject:** project:qwen-audio-3-1-live, thread qwen-model-and-capability-releases, 8 dated events 2026-03-03 → 2026-11-30.
- **Practical note:** The sourced usage and practice sections above include the limits.
- **Confidence:** high. The dated superseded item above is the authority for what is obsolete.