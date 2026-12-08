---
title: "SANS AI"
category: "projects"
date: 2026-12-04
tags: ["project", "sans-ai", "sans-ai-anti-ai-scraping-font-extension"]
aliases: ["SANS AI"]
---

# SANS AI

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

<!-- live-update:e53d064456ff6c4247d26e2ebd8064b120501f7cbc68438297b4b8a4f69f0696 -->
## 2026-12-07 — RMIT releases SANS AI text-scrambling font workflow

SANS AI turns selected text into document-specific glyph mappings. The text stays readable to a person, but ordinary text extraction breaks. It deters passive scraping. It does not stop screenshots or OCR, and it has accessibility costs.

### Usage and practices

- Install SANS AI from the Chrome Web Store. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- Pick the workflow you need: Social for supported post editors, Web for an HTML or embed block, PDF and Word for document conversion. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- Write normally, select the text, right-click and choose “Obscure with Sans AI”. For the web, paste the generated code into the site’s HTML or embed block. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- For a screenplay or manuscript, give the converter a PDF or .docx file and download the converted PDF. [Source](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)
- Treat it as a deterrent, not a guarantee. It cannot stop screen capture or text recognition from images. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- Test copy, search and machine translation before publishing, because the altered underlying text can break them. [Source](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)
- Do not use it for new RMIT student learning resources until screen-reader compatibility exists. RMIT's project page says the current tool is not compatible with screen readers. [Source](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)
- Apply it before the material is scraped. Converting a page that is already published does not remove copies that were scraped, downloaded or archived. [Source](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)

### What practitioners say

- Commenters argued that a scraper could decode a glyph-mapping scheme by reading the page font. They see it as a speed bump for broad ingestion, not lasting protection. They also raised accessibility concerns. (2026-12-04) [Source](https://www.reddit.com/r/ArtificialInteligence/comments/1yd0doe/rmit_launches_sans_ai_a_new_machine_resistant/)

### Additional evidence

- 2026-12-07: The Chrome Web Store lists the extension as version 4.5.8, updated on 2026-12-03. It describes three outputs: social posts, HTML/embed web pages, and protected PDF from PDF or Word input. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- 2026-12-07: A hands-on test could not reach the expected right-click action in Google Docs. The tester could still paste text into the extension's conversion field. So the claimed workflow holds only where the context-menu integration is available. [Source](https://www.theregister.com/ai-and-ml/2026/12/04/australian-university-and-ad-agency-create-a-font-ai-cant-read/5314475)
- 2026-12-07: Another report adds that the extension processes text locally and needs no account sign-in. It repeats the screenshot and OCR limit. [Source](https://technews.tw/2026/12/07/ai-proof-font-launched-by-australian-university/)

### Subsequent developments

- 2026-12-03: The Chrome Web Store listing was updated to SANS AI version 4.5.8. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)

### Limits and open questions

- No public benchmark shows which crawlers, browser automation, OCR or assistive-technology setups SANS AI defeats or supports.
- The product materials give no release roadmap and no date for screen-reader compatibility.
- The reviewed sources do not establish the extension's licensing terms beyond its Chrome Web Store distribution.


<!-- Retained base: defc9b9e85b8735cd6173eb4f656f17d04de6a95; article blob: e0138eb43a383ae759a92eef77b4182efcf9fa4c -->

<!-- live-update:fe7785f807936c65bd3f4cf9b3490c76b4c10a934d15927727a06741a2079012 -->
## 2026-12-04 — SANS AI releases a Chrome workflow to deter bulk text scraping

SANS AI changes the character data behind readable text, so copied or scraped output comes out garbled. The Chrome listing and project page call it a deterrent for large-scale extraction. It does not stop screenshots or image-based text recognition.

### Usage and practices

- Install SANS AI from the Chrome Web Store. Pick social, web or document publishing, write as usual, select the text and choose Obscure with Sans AI from the right-click menu. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- For a website with an HTML or embed block, paste the generated output with the SANS AI font. For a PDF or Word file, drag in the document and download the converted PDF. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- Run it before first publication if the aim is to deter passive scraping. Changing a page later cannot remove copies already scraped, downloaded or archived. [Source](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)
- Before publishing protected text, check copying, search, translation and assistive-technology compatibility. The tool gives no protection against screenshots or image OCR. [Source](https://www.rmit.edu.au/about/schools-colleges/media-and-communication/industry/sans-ai)

### What practitioners say

- One practitioner argues that a document-specific substitution font can be decoded by mapping its glyphs. If so, wide use may add only a small processing cost for a scraper. This is an unverified community claim, not a product test. (2026-12-05) [Source](https://www.reddit.com/r/ArtificialInteligence/comments/1yd0doe/rmit_launches_sans_ai_a_new_machine_resistant/)
- A technical blog reports accessibility and search trade-offs. It concludes that the approach may burden blind readers and offers limited resistance to determined scraping. Its code-analysis claims are not independently verified here. (2026-12-05) [Source](https://tokenstrom.com/posts/sans-ai-fact-check-the-anti-ai-font-mostly-locks-out-blind-readers/)

### Additional evidence

- 2026-12-04: The Chrome Web Store lists the current extension as version 4.5.8, updated on December 3. It gives separate workflows for plain-text social posts, HTML or embed-block websites, and PDF or Word input. It also calls the product a deterrent, not a guarantee. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)
- 2026-12-04: The Register tested Google Docs and found no right-click option. The extension offered a field for pasting text and converting it instead. This narrows the claimed interaction flow for that editor. [Source](https://www.theregister.com/ai-and-ml/2026/12/04/australian-university-and-ad-agency-create-a-font-ai-cant-read/5314475)

### Subsequent developments

- 2026-12-03: The Chrome Web Store recorded SANS AI version 4.5.8 as updated. The extension is offered by TBWA Melbourne. [Source](https://chromewebstore.google.com/detail/sans-ai/deppnpihfgjhhfenghjjnjojemlhlnaj?hl=en)

### Limits and open questions

- The first-party material does not publish a reproducible resistance test against current OCR or multimodal models.
- Public sources do not say whether the December 3 update changed behavior from an earlier release.
- The community claims about cheap decoding and accessibility impact need independent reproduction before anyone treats them as technical conclusions.


<!-- Retained base: 581dc8d02c6de142142dbd9bb5f7eac8c008e5db; article blob: e30e49f6ac73bb89cdee8ff6e6147561c0945dd9 -->
