---
title: Mubert — Mubert Text-to-Music
category: organizations
tags: [mubert, mubert-text-to-music, organization]
aliases: ["Mubert"]
---

# Mubert — Mubert Text-to-Music

**Development line:** `organization:mubert` · thread `mubert-text-to-music`  
**Events:** 1 dated, 2022-10-20 → 2022-10-20 · **Researched:** 2026-09-04 · confidence: medium

## What it is

Mubert is a service for generating and licensing music for video authors and teams who need a Render web tool or an API instead of building their own music system. Capabilities: - Render: text or image → track, choice of type and duration; - API v3: generation of tracks and streams, parameters and webhook statuses; - Track Editor: sections, layers, BPM, key and duration of an already generated track. Limit: Text-to-Music in the API accepts an English prompt of up to 200 characters; Text-to-Music and Image-to-Music must be enabled by contract. Verdict: Render suits manual work, API v3 suits integration into a product.

## Development line

- **2022-10-20 — Mubert published a text-to-music GitHub and Colab workflow.** On 2022-10-20, Mubert's development line included a public GitHub repository and linked Google Colab notebook for a text-to-music workflow. The dated links establish the availability of those implementation resources, but do not establish their underlying model, support status, or performance.

## What changed

Mubert's path runs from a prompt-to-music demo to separate interfaces for authors and integrations. - 2022-10-20: the GitHub repository and Colab notebook showed generation from a text prompt and duration through the Mubert API, including loop and track modes. - 2022-10-28: only a link to the earlier The source post is available; a separate product change cannot be confirmed from it. - Found today, 2026-09-04: Mubert Render accepts text or an image to create a track, and API v3 documents track and stream generation, user credentials and webhook notifications. - Found today, 2026-09-04: Track Editor in Render changes sections and layers of a track created in Mubert; Remix creates a new version and keeps the original. Limit: the current primary pages do not give launch dates for API v3 or Track Editor. Verdict: the historical Colab remains an example of early integration, but not the current working interface.

## How to use this

From 2022-10-20, practitioners could use Mubert's linked GitHub repository and Colab notebook as a starting point for evaluating a text-to-music workflow; the dated links alone do not justify assumptions about current availability or capabilities.

1. Mubert Render — open Generate, enter text in English or upload an image, choose Track and a duration, then start generation.
  — <https://mubert.com/render>
2. Mubert Render — open the created track in Track Editor, change sections, layers, BPM, key or duration, then click Remix and save the new version.
  — <https://mubert.com/render/track-editor>
3. Mubert Render — before publishing, choose the licence type that fits your specific use and download the track within the plan you chose.
  — <https://mubert.com/documents/mubert_render_license.pdf>
4. Mubert API — request API keys and, before integrating, check the permitted capabilities and licence limits.
  — <https://mubert.com/api/docs>
5. Mubert API — create a customer record for each end user and use the issued customer-id and access-token in public requests.
  — <https://mubert.com/api/docs>
6. Mubert API — send a request to public/tracks with a prompt or playlist_index, a duration and parameters; then get the track status or set up a webhook for the licence.
  — <https://mubert.com/api/docs>

## Best practices

- Mubert API — write an explicit English prompt of no more than 200 characters, always set the duration, and choose track for a composition with a start and an end, or loop for looping.
  — <https://mubert.com/api/docs>
- Mubert API — before running Text-to-Music or Image-to-Music, check that the feature is enabled by contract and that the licence limit is enough for the load.
  — <https://mubert.com/api/docs>
- Mubert API — for asynchronous generation, handle webhook statuses or poll the track model, and do not treat the file as ready right after sending the request.
  — <https://mubert.com/api/docs>
- Mubert Render — keep the original track and work in iterations: Remix does not overwrite the original; the editor does not accept uploaded external audio and does not export layers separately.
  — <https://mubert.com/render/track-editor>
- Mubert Render — agree the licence before release: do not distribute the track separately or through a stock marketplace unless a specific contract allows it.
  — <https://mubert.com/documents/mubert_render_license.pdf>

## Superseded by this

- 2022-10-20: starting new work from the Mubert-Text-to-Music Colab notebook is an outdated default practice; for new tasks use Render or API v3. This is a change of working route based on the current primary endpoints, not an official notice that the repository is closed.
- 2022-10-20: treating the free attribution licence stated in the notebook as the current publication rule is outdated guidance; rights are defined by the current Render licence or a separate API contract.

## Still unknown

- The content of the source for the 2022-10-28 event is unavailable: the URL The source returned an error, so it cannot be established whether this was a repost, a comment or a separate release.
- Search in Simplified Chinese did not find a current primary Mubert page in Chinese; only English, Korean and Japanese localizations were found.
- On the Track Editor page the Pro and Business plans state “App & Services”, but the Mubert Render licence prohibits using a track in a mobile app or software; before such use, get written clarification or work under a separate API contract.
- No confirmation was found that the two events relate to different objects: both point to Mubert, but the second event is not substantive enough to build a separate development line.

## Sources

| source | title | read |
|---|---|---|
| https://github.com/MubertAI/Mubert-Text-to-Music | GitHub — MubertAI/Mubert-Text-to-Music | 2026-09-04 |
| https://colab.research.google.com/github/ferluht/Mubert-Text-to-Music/blob/main/Mubert_Text_to_Music.ipynb | Google Colab — Mubert_Text_to_Music.ipynb | 2026-09-04 |
| https://mubert.com/render | Mubert Music Rendering — Render Music | 2026-09-04 |
| https://mubert.com/render/track-editor | AI Track Editor by Mubert — Edit AI Music | 2026-09-04 |
| https://mubert.com/api/docs | Mubert API Docs — AI Music Generation API Documentation | 2026-09-04 |
| https://mubert.com/documents/mubert_render_license.pdf | Mubert Render License | 2026-09-04 |

## Agent brief {#agent-brief}

- **Subject:** `organization:mubert`, thread `mubert-text-to-music`, 1 dated events 2022-10-20 → 2022-10-20.
- **Practical note:** From 2022-10-20, practitioners could use Mubert's linked GitHub repository and Colab notebook as a starting point for evaluating a text-to-music workflow; the dated links alone do not justify assumptions about current availability or capabilities.
- **Confidence:** medium. Dated supersedes above are the authority for what is obsolete.
