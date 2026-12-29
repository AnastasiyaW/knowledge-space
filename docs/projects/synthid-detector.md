---
title: "SynthID Detector"
category: "projects"
date: 2026-12-10
tags: ["project", "synthid-detector", "synthid-detector-release"]
aliases: ["SynthID Detector"]
---

# SynthID Detector

SynthID Detector checks images, video and audio for SynthID watermarks and C2PA Content Credentials, for publishers, investigators and platforms.

**Development line:** project:synthid-detector · thread synthid-detector-release  
**Last event:** 2026-12-10 · 2 dated since 2026-10-07 · **Researched:** 2026-12-10 · confidence: medium

## What it is

SynthID Detector is a verification service for publishers, investigators and platforms. It checks uploaded images, video and audio for SynthID watermarks and C2PA Content Credentials. It comes as a web service and as a Verify AI API for image workflows.

It verifies the provenance signals that are available. It does not tell you whether every AI-generated file is synthetic. A positive result is evidence. A negative result is inconclusive.

## Development line

- **2026-10-07 — SynthID Detector update.** SynthID Detector became globally available in English for checking images, video and audio from Google and listed partners.
- **2026-12-10 — Google updates SynthID Detector with C2PA checks and Verify AI API.** Google announced that SynthID Detector can now check C2PA Content Credentials, and launched a Verify AI API.
  - C2PA checks apply to uploaded images, video and audio. General availability of the Verify AI API is limited to images. (2026-12-10) — <https://cryptobriefing.com/google-synthid-detector-c2pa-verify-ai-api/>

## What changed

SynthID Detector now checks C2PA Content Credentials as well as SynthID watermarks. Verify AI gives developers automated image verification.

## How to use this

1. Upload an image, video or audio file to SynthID Detector and read the provenance signals it returns.
  — <https://blog.google/innovation-and-ai/models-and-research/google-deepmind/synth-id-ai-content/>
2. For an image workflow, call the Verify AI API to check the available C2PA and AI-detection signals from code.
  — <https://cryptobriefing.com/google-synthid-detector-c2pa-verify-ai-api/>

## Best practices

- Treat a missing watermark as inconclusive. Test the transformations your own publishing pipeline applies before you rely on detection results.
  — <https://www.reddit.com/r/StableDiffusion/comments/1x04xfr/synthid_available_globally_starting_today/>

## What practitioners say

- Users report that SynthID checks a watermark applied by the provider. It is not a general AI-content detector. They caution that a negative result does not show human origin. (2026-10-07)
  — <https://www.reddit.com/r/StableDiffusion/comments/1x04xfr/synthid_available_globally_starting_today/>

## Superseded by this

- SynthID Detector was earlier described as a checker for SynthID watermarks only. That scope is now incomplete.
  — <https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/>

## Still unknown

- The dated first-party release page could not be read. So API access terms, pricing, regional coverage, file limits and accuracy metrics are unverified.
- No independent official documentation for the Verify AI API was found.

## Sources

| source | title | read |
|---|---|---|
| https://blog.google/innovation-and-ai/technology/ai/new-updates-to-synthid-detector/ | New updates to SynthID Detector | 2026-12-11 |
| https://cryptobriefing.com/google-synthid-detector-c2pa-verify-ai-api/ | Google adds C2PA checks to SynthID Detector, opens Verify AI API for images | 2026-12-11 |
| https://blog.google/innovation-and-ai/models-and-research/google-deepmind/synth-id-ai-content/ | We're making it easier to identify AI-generated content globally. | 2026-12-11 |
| https://www.reddit.com/r/StableDiffusion/comments/1x04xfr/synthid_available_globally_starting_today/ | SynthID available globally starting today | 2026-12-11 |

## Agent brief {#agent-brief}

- **Subject:** project:synthid-detector, thread synthid-detector-release, 2 dated events from 2026-10-07 to 2026-12-10.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** medium. The dated superseded entries above decide what is obsolete.
