---
title: "SANS AI: sans-ai-anti-ai-scraping-font-extension — Sans Ai Anti Ai Scraping Font Extension"
category: "projects"
date: 2026-12-04
tags: ["project", "sans-ai", "sans-ai-anti-ai-scraping-font-extension"]
aliases: ["SANS AI: sans-ai-anti-ai-scraping-font-extension"]
---

# SANS AI: sans-ai-anti-ai-scraping-font-extension — Sans Ai Anti Ai Scraping Font Extension

SANS AI is a Chrome extension that scrambles copied text, for writers and publishers who want to deter bulk AI scraping.

**Development line:** project:sans-ai · thread sans-ai-anti-ai-scraping-font-extension  
**Last event:** 2026-12-04 · 2 dated since 2026-12-03 · **Researched:** 2026-12-05 · confidence: medium

## What it is

SANS AI is a Chrome extension and font workflow for writers, publishers and screenwriters who want to deter bulk text harvesting. It covers social posts, web embeds, and PDF or DOCX conversion. The transformed text still looks normal on screen, but copied text comes out scrambled.

It cannot stop screen capture, OCR, or recovery of material that was already scraped. It is a local deterrent against future copy-based scraping, not a complete content-protection system.

## Development line

- **2026-12-03 — SANS AI: sans-ai-anti-ai-scraping-font-extension update.** The Chrome Web Store listing moved to version 4.5.8. It documents separate Social, Web, and PDF or Word modes, and says there is no account and all processing is local.
- **2026-12-04 — RMIT and writers' guild release SANS AI font to block AI text extraction.** As of 2026-12-04, RMIT and a writers' guild released SANS AI, a Chrome extension. It swaps character codes, so text looks normal to people but gives unreadable output to AI extraction. The Register tested it in Google Docs. The result was about 32,000 garbage characters, with a readable request in them that AI systems not read, summarize, or train on the text. The developers admit AI can still read screenshots. The tool targets mass text harvesting.
  - In that hands-on test the advertised right-click action did not appear in Google Docs. The extension did offer a field for pasting and converting text. So the claimed workflow holds only in part: check your own editor instead of assuming right-click conversion works everywhere. (2026-12-04) — <https://www.theregister.com/ai-and-ml/2026/12/04/australian-university-and-ad-agency-create-a-font-ai-cant-read/5314475>
  - Chinese-language coverage adds that conversion runs on the local device, with no registration and no cloud upload. It describes a paste-to-convert input, not only a right-click action. (2026-12-04) — <https://ai.cnmo.com/news/823908.html>

## What changed

As of 2026-12-04, SANS AI has three conversion paths: Social, Web, and PDF or Word. Each uses a different underlying character encoding. RMIT says it protects against future copy-based scraping, not images or historical copies. Check the workflow on your own publishing surface before relying on it.

## How to use this

1. Install the SANS AI extension from the Chrome Web Store.
  — <https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en>
2. For social or web publishing, write normally, select the text, then choose “Obscure with Sans AI”. For web output, paste the result into an HTML or embed block together with the supplied font.
  — <https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en>
3. For a document, drag a PDF or DOCX file into the tool and download the protected PDF.
  — <https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en>

## Best practices

- Apply the transformation before publication, so it is not too late: it cannot remove copies already scraped, downloaded, or archived.
  — <https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai>
- Test copying, search, and automatic translation on the target publishing surface, because the altered underlying text can affect those tools.
  — <https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai>
- Treat SANS AI as a deterrent to passive text scraping. It does not protect against screenshots or image-based text recognition.
  — <https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai>

## Superseded by this

- Nothing marked obsolete yet.

## Still unknown

- No independent, reproducible benchmark shows which AI scrapers or models the transformation blocks, or how often it fails.
- The Chrome Web Store listing advertises a right-click workflow, but an independent test could not reproduce that control in Google Docs.
- No public evidence was found of practitioner discussion or sustained real-world use beyond launch coverage and the store listing.

## Sources

| source | title | read |
|---|---|---|
| https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai | Sans AI - RMIT University | 2026-12-05 |
| https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en | Sans AI - Chrome Web Store | 2026-12-05 |
| https://www.theregister.com/ai-and-ml/2026/12/04/australian-university-and-ad-agency-create-a-font-ai-cant-read/5314475 | Australian university and ad agency create a font AI can’t read | 2026-12-05 |
| https://ai.cnmo.com/news/823908.html | 澳大利亚皇家墨尔本理工大学联合机构推出防AI抓取字体 | 2026-12-05 |

## Agent brief {#agent-brief}

- **Subject:** project:sans-ai, thread sans-ai-anti-ai-scraping-font-extension, 2 dated events 2026-12-03 → 2026-12-04.
- **Practical note:** See the usage and practice sections above, with their limits.
- **Confidence:** medium. The dated supersedes above decide what is obsolete.
