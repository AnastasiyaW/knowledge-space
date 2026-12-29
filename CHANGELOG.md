# Knowledge Space Operations Log

Append-only log of changes. Updated on every ingest/edit/delete.

---

## 2026-12-22

- **Fix**: 41 pages had front matter that is not valid YAML (an unquoted colon in the title). They were
  published without title, description and tags, with the front matter printed as text. The article
  validator now reports it as an error.
- **Update**: nine articles answer the question in the first paragraph, with facts re-read in their
  sources: Kafka Streams state stores, FFmpeg encoding, FLUX.2 [klein] character LoRA, in-context
  segmentation, anatomy correction, tool use patterns, agent evaluation, LaMa, RunPod worker crashes.

- **SEO**: the projects and organizations hubs list all their pages, and those pages no longer repeat
  the list in the sidebar; the page date is the date of the page, not of the news event, and readers
  see it; one H1 per page; the home page has a real title.

## 2026-09-23

- **SEO**: fixes from the site audit.
  - The phone layout and the phone/tablet menu work again.
  - three.js loads only on the home page, and sitemap prefetch is off.
  - Meta descriptions are correct: no quote truncation, no pipeline metadata, and hubs have their own.
  - hreflang is gone.
  - Breadcrumbs link to the hubs.
  - No preview image answers 404.
  - The rules are in `.claude/rules/site-seo.md`.

## 2026-10-01

- **FIX**: `scripts/sync_indexes.py` no longer edits indexes and then crashes.
  - It stops before writing anything when a domain has no browse-page block and no `NEW_BLOCK_STYLE` entry (it used to raise `KeyError: 'organizations'` after editing 12 MOCs).
  - By default it syncs only the articles the branch changed. `--all` keeps the full sweep, and `--check` now works.
  - A second run finds nothing to do, also for slugs shared by two domains.

## 2026-04-09

- **STATS**: 691 articles across 27 domains (up from 683).
- **FIX**: Stale article counts across README, AGENTS, mkdocs.yml, index.md, welcome.md, article-rules.md.

## 2026-04-08

- **LINT**: First health check run. 686 articles, 16 broken links, 22 missing meta.
- **INIT**: Added lint.py and this CHANGELOG.md.

## 2026-04-04

- **ADDED**: Contributor guidelines for research-based article generation.

## 2026-03-31

- **STATUS**: Stage 2 DONE (558 → 686 articles). Stage 3 pending.
