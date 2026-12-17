---
title: "Fish Audio Realtime1-Mini"
category: "projects"
date: 2026-12-16
tags: ["fish-audio-realtime1-mini", "fish-audio-realtime1-mini-release", "fish_audio", "project"]
aliases: ["Fish Audio", "Fish Audio Realtime1-Mini"]
---

# Fish Audio Realtime1-Mini

**Development line:** project:fish-audio-realtime1-mini · thread fish-audio-realtime1-mini-release  
**Last event:** 2026-12-16 · 5 dated since 2026-12-14 · **Researched:** 2026-12-17 · confidence: medium

## What it is

Fish Audio Realtime1-Mini is an open-weight speech-in, text-out reasoning model for teams building live phone and voice agents.

- Reads streaming caller audio.
- Produces replies or tool calls.
- Pairs with Fish Audio ATD for turn control and a voice layer for spoken output.

The core model is 35B-A3B, with 3B active parameters per token.

Use the hosted WebSocket API for a managed voice agent. Or combine the released components in a self-hosted pipeline.

## Development line

- **2026-12-14 — Fish Audio Realtime1-Mini update.** Fish Audio published Realtime1-Mini and ATD as open-weight components for its real-time voice-agent stack.
- **2026-12-16 — Fish Audio opens Realtime1-Mini full-duplex voice model with open weights.** Realtime1-Mini listens and replies at the same time. It processes the audio signal directly, with 35B parameters and about 3B active per token. It scored 84.9 on the Artificial Analysis Speech-to-Speech ranking, fifth of 23 voice systems. Its turn-taking module supports ten languages, including Russian.
- **2026-12-16 — Fish Audio releases open Realtime1-Mini speech dialogue model.** Realtime1-Mini is a 35B/3B hybrid MoE model built on Qwen3.5-35B-A3B with a 262k-token context. It listens to raw speech without transcription. It scores 84.9 on Artificial Analysis Speech-to-Speech v2.1. That puts it above GPT-Live-1 and Eleven Realtime Max, and below Gemini 4 Live and Grok Voice 3.0.
- **2026-12-16 — Fish Audio releases Realtime1-Mini, a speech model that hears call audio directly.** Realtime1-Mini listens to call audio directly and replies by voice. It has 35B total and 3B active parameters, and a 262,144-token context. The API costs $1.20 per hour of conversation. The event summary says it is compatible with OpenAI Realtime events; a cited source does not confirm this. It accepts 8 kHz G.711 and 16-bit PCM audio.
- **2026-12-16 — Further release details.**
  - The technical report narrows the release scope. Realtime1-Mini is the speech-in, text-out reasoning model behind a larger full-duplex voice agent. Turn detection and speech output come as separate components. (2026-12-14) — <https://arxiv.org/abs/2612.21664>
  - The release documentation says the 84.9 score applies to Fish Audio's production voice-agent endpoint. The separately released Thinker is evaluated offline as speech-in, text-out. It is not evaluated as the complete full-duplex system. (2026-12-14) — <https://fish.audio/blog/fish-audio-realtime1-mini/>
  - The Chinese release documentation says ATD makes a turn decision every 320 ms. It reports evaluation across 10 languages, including Russian. (2026-12-14) — <https://fish.audio/zh-CN/blog/fish-audio-realtime1-mini/>
  - Fish Audio separates the open-weight reasoning and turn-detection stack from its hosted API. In the API, Live 3 provides the full-duplex voice interaction layer instead of standard TTS. (2026-12-14) — <https://fish.audio/blog/fish-audio-realtime1-mini/>

## What changed

2026-12-14 — Fish Audio published the open-weight Realtime1-Mini reasoning core and the ATD turn detector. The audio-reasoning and turn-control components are separate from the hosted voice interaction layer.

## How to use this

1. Create a Fish Audio API key with realtime permission. Keep it on a server, not in a client application.
  — <https://docs.fish.audio/api-reference/endpoint/websocket/realtime>
2. Open one WebSocket conversation with model `realtime-1-mini` at the documented Fish Realtime endpoint.
  — <https://docs.fish.audio/api-reference/endpoint/websocket/realtime>
3. Send `session.update` before the first audio packet. Include instructions, optional function tools, audio formats, and turn-taking settings.
  — <https://docs.fish.audio/api-reference/endpoint/websocket/realtime>
4. Stream caller audio continuously in 20–100 ms chunks. Handle any function call in your application, then return its result to the session.
  — <https://docs.fish.audio/api-reference/endpoint/websocket/realtime>
5. For self-hosting, get the Thinker and ATD weights. Supply a compatible streaming speech-output layer.
  — <https://github.com/fishaudio/fish-realtime>

## Best practices

- Send `session.update` before the first audio. Keep sending silence as well as speech, so automatic turn-taking works over the whole call.
  — <https://docs.fish.audio/api-reference/endpoint/websocket/realtime>
- Set turn-detection eagerness to `low` when callers may pause mid-thought. The documentation says this waits longer before replying.
  — <https://docs.fish.audio/api-reference/endpoint/websocket/realtime>
- Treat the self-hosted release as a stack of several components. Pair the Thinker with ATD and streaming TTS. Do not assume the Thinker alone emits full-duplex speech.
  — <https://github.com/fishaudio/fish-realtime>

## What practitioners say

- One practitioner fitted a quantized Thinker, ATD, and S2-Pro stack on a 32 GB AMD GPU. They still judged a conventional VAD, ASR, and TTS pipeline simpler and more reliable for a working deployment. (2026-12-17)
  — <https://www.reddit.com/r/ROCm/comments/1ymfrly/got_fish_realtime1mini_fullduplex_s2pro_running/>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- The dated events here are from 2026-12-16. The first-party English and Simplified Chinese launch pages and the technical report are dated 2026-12-14. The public material does not explain the two-day difference.
- Three events have no source link. They may be duplicate reports of the same release. Their original public source is not available.
- Fish Audio reports the 84.9 result for its production voice-agent endpoint. It is not an independent, reproducible result for the standalone open-weight Thinker.

## Sources

| source | title | read |
|---|---|---|
| https://fish.audio/blog/fish-audio-realtime1-mini/ | Fish Audio Open-Sources Realtime1-Mini: Full-Duplex Voice Agent - Fish Audio Blog | 2026-12-17 |
| https://fish.audio/zh-CN/blog/fish-audio-realtime1-mini/ | Fish Audio 开源 Realtime1-Mini：全双工语音智能体 - Fish Audio Blog | 2026-12-17 |
| https://docs.fish.audio/api-reference/endpoint/websocket/realtime | Fish Realtime - Fish Audio | 2026-12-17 |
| https://github.com/fishaudio/fish-realtime | GitHub - fishaudio/fish-realtime: SOTA Open Source S2S · GitHub | 2026-12-17 |
| https://huggingface.co/collections/fishaudio/fish-audio-realtime1-mini | Fish Audio Realtime1-Mini - a fishaudio Collection | 2026-12-17 |
| https://arxiv.org/abs/2612.21664 | Fish Audio Realtime1-Mini Technical Report | 2026-12-17 |
| https://www.reddit.com/r/ROCm/comments/1ymfrly/got_fish_realtime1mini_fullduplex_s2pro_running/ | Got Fish Realtime1-Mini full-duplex \+ S2-Pro running together on one 32GB GPU with local tools : r/ROCm | 2026-12-17 |

## Agent brief {#agent-brief}

- **Covers:** project fish-audio-realtime1-mini, thread fish-audio-realtime1-mini-release, 5 dated events from 2026-12-14 to 2026-12-16.
- **Practical note:** See the sourced usage and practice sections above, including their limits.
- **Confidence:** medium. See "Superseded by this" above for anything marked obsolete.
