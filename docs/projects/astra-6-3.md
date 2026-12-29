---
title: "Astra 6.3"
category: "projects"
date: 2026-12-11
tags: ["astra-6-3", "astra-model-line", "project"]
aliases: ["Astra 6.3"]
---

# Astra 6.3

Astra 6.3 is OpenAI's reasoning model for coding, design, research, audio and video, in the API, ChatGPT and Codex.

**Development line:** project:astra-6-3 · thread astra-model-line  
**Last event:** 2026-12-11 · 7 dated since 2026-09-03 · **Researched:** 2026-12-12 · confidence: high

## What it is

Astra 6.3 is a reasoning model for developers and ChatGPT/Codex users. They use it for coding, visual design, research, audio and video.

What it does:

- API access
- configurable reasoning effort
- video inspection
- direct audio input
- persistent reasoning

The context window is 1.05 million tokens. Use it for difficult multimodal or tool-assisted work, and check important media findings against the original file.

## Development line

- **2026-09-03 — GPT-6 Astra release.** GPT-6 Astra was released in the Responses API and Chat Completions. It was the earlier Astra model, for reasoning, coding, computer use, research and document creation. — <https://developers.openai.com/api/docs/changelog?mw_entry=2026-09-29-6c7f4b1077236ab2>
- **2026-11-17 — GPT-6.2 Astra release.** GPT-6.2 Astra was released in the Responses API and Chat Completions for demanding reasoning and coding tasks. — <https://developers.openai.com/api/docs/changelog?mw_entry=2026-09-29-6c7f4b1077236ab2>
- **2026-12-11 — Astra 6.3 release with unchanged API prices and native audio-video handling.** A post dated 2026-12-11 announces Astra 6.3. It claims about 25% faster API responses. The API prices are $8/$0.4/$40, unchanged from GPT-6.2 Astra, so this is not a price cut. It lists a 3x larger subscription quota and native joint audio and video processing, which lowers cost. Native video understanding is coming to ChatGPT/Codex. The post also mentions design and tone updates, and a persistent mode that thinks longer than max mode. — <https://openai.com/index/introducing-gpt-6-3-astra/>, <https://deploymentsafety.openai.com/gpt-6-3-astra>
- **2026-12-11 — Details from the announcement, changelog and system card.**
  - The listed API prices are unchanged from GPT-6.2 Astra, so this is not a price cut. They are $8 input, $0.40 cached input and $40 output per million tokens. (2026-12-11) — <https://openai.com/index/introducing-gpt-6-3-astra/>
  - The API model identifier is `gpt-6.3-astra`. It is available in the Responses API and Chat Completions, with direct audio input in Responses. It uses the `video_read` tool to choose which parts of a video to inspect. (2026-12-11) — <https://developers.openai.com/api/docs/changelog?mw_entry=2026-09-29-6c7f4b1077236ab2>
  - Persistent reasoning is a beta Responses API feature. It can give the model up to 24 hours per turn to use tools, check work and try another approach. (2026-12-11) — <https://developers.openai.com/api/docs/changelog?mw_entry=2026-09-29-6c7f4b1077236ab2>
  - The system card places the deployment at the Critical cybersecurity threshold. It places it at High thresholds for biological and chemical capabilities and for AI self-improvement. (2026-12-11) — <https://deploymentsafety.openai.com/gpt-6-3-astra>
  - OpenAI states that GPT-6.3 Astra has 3x usage for specified ChatGPT plans and directly perceives sound and motion. It processes audio directly and reduces video-analysis cost by jointly encoding video frames, which reduces token use. Audio and video understanding is rolling out in ChatGPT and Codex. It improves collaboration and design, and Persistent mode can work longer than max effort. (undated) — <https://openai.com/index/introducing-gpt-6-3-astra/>

## What changed

Astra 6.3 succeeds GPT-6.2 Astra as the current Astra API model. It adds direct audio input, video inspection, Persistent mode and higher API serving speed. The API token prices stay the same.

## How to use this

1. For an API integration, select `gpt-6.3-astra`. Use the Responses API when the task needs direct audio, video understanding or persistent reasoning.
  — <https://developers.openai.com/api/docs/models/gpt-6.3-astra?site_locale=en>
2. For persistent work, create a background response and include the hosted `clock` tool. Set `reasoning.experimental.persistent.deadline` to `24h` and leave fixed reasoning effort unset.
  — <https://developers.openai.com/api/docs/guides/persistent-reasoning>
3. In ChatGPT Work or Codex, choose GPT-6.3 Astra. Attach an audio file or video and ask a focused question. For a video moment, include a timestamp.
  — <https://help.openai.com/en/articles/6825453-chatgpt-release-notes>

## Best practices

- Use either fixed reasoning effort or Persistent mode in one request, not both. Choose Persistent mode for work that needs repeated testing or tool use.
  — <https://developers.openai.com/api/docs/guides/persistent-reasoning>
- For video analysis, include a timestamp. Check material findings against the original recording, because the analysis can be incomplete or inaccurate.
  — <https://help.openai.com/en/articles/6825453-chatgpt-release-notes>

## What practitioners say

- One Codex practitioner reported strong early results on difficult engineering tasks and considered replacing a mixed-model workflow. Discussion participants cautioned that a few hours of use is too little for a final judgment. (2026-12-12)
  — <https://www.reddit.com/r/codex/comments/1yiosn4/initial_astra_63_experience/>

## Superseded by this

- Guidance that selects GPT-6.2 Astra as the latest Astra API model is obsolete.
  — <https://developers.openai.com/api/docs/changelog?mw_entry=2026-09-29-6c7f4b1077236ab2>

## Still unknown

- Audio and video availability varies by product, eligible plan, workspace configuration and staged rollout status.
- No qualifying Simplified-Chinese source added facts beyond the first-party English documentation.

## Sources

| source | title | read |
|---|---|---|
| https://openai.com/index/introducing-gpt-6-3-astra/ | Introducing GPT-6.3 Astra \| OpenAI | 2026-12-12 |
| https://deploymentsafety.openai.com/gpt-6-3-astra | GPT-6.3 Astra System Card - OpenAI Deployment Safety Hub | 2026-12-12 |
| https://developers.openai.com/api/docs/models/gpt-6.3-astra?site_locale=en | GPT-6.3 Astra Model \| OpenAI API | 2026-12-12 |
| https://developers.openai.com/api/docs/guides/persistent-reasoning | Persistent reasoning \| OpenAI API | 2026-12-12 |
| https://developers.openai.com/api/docs/changelog?mw_entry=2026-09-29-6c7f4b1077236ab2 | Changelog \| OpenAI API | 2026-12-12 |
| https://help.openai.com/en/articles/6825453-chatgpt-release-notes | ChatGPT release notes \| OpenAI Help Center | 2026-12-12 |
| https://www.reddit.com/r/codex/comments/1yiosn4/initial_astra_63_experience/ | Initial Astra 6.3 Experience : r/codex | 2026-12-12 |

## Agent brief {#agent-brief}

- **Subject:** project:astra-6-3, thread astra-model-line, 7 dated events 2026-09-03 → 2026-12-11.
- **Practical note:** Select `gpt-6.3-astra`; the usage and best-practice sections above give the steps and their limits.
- **Confidence:** high. The "Superseded by this" section says what is obsolete.
