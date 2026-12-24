"""
MkDocs hook: write each article's Markdown next to its HTML (/kafka/x/ -> /kafka/x/index.md).

functions/_middleware.js serves that file when a client sends `Accept: text/markdown`, which
coding agents do. Runs right after hooks/wikilinks.py, so [[links]] are already resolved and no
later hook has added HTML. Relative links become absolute: the text is read outside the site.
"""

import posixpath
import re
from pathlib import Path

# ](target.md), ](../x/target.md#anchor), ](target.md "title")
_LINK = re.compile(r"\]\((?![a-z][a-z0-9+.-]*:|/|#)([^)\s#]+)\.md(#[^)\s]*)?((?:\s+\"[^\"]*\")?)\)", re.IGNORECASE)
_FENCE = re.compile(r"^\s*(```|~~~)")

_pages: dict[str, str] = {}


def _url(site_url: str, src: str) -> str:
    """The page URL of a source path without its .md, with use_directory_urls on."""
    path = "" if src == "index" else src[: -len("index")] if src.endswith("/index") else src + "/"
    return site_url.rstrip("/") + "/" + path


def absolute_links(markdown: str, src_uri: str, site_url: str) -> str:
    here = posixpath.dirname(src_uri)

    def replace(match: re.Match) -> str:
        target = posixpath.normpath(posixpath.join(here, match.group(1)))
        if target.startswith(".."):
            return match.group(0)
        return f"]({_url(site_url, target)}{match.group(2) or ''}{match.group(3)})"

    out, fenced = [], False
    for line in markdown.split("\n"):
        if _FENCE.match(line):
            fenced = not fenced
        elif not fenced:
            line = _LINK.sub(replace, line)
        out.append(line)
    return "\n".join(out)


def on_page_markdown(markdown, page, config, **kwargs):
    # The home page is HTML blocks; the middleware answers it with llms.txt instead.
    if not page.is_homepage:
        text = absolute_links(markdown, page.file.src_uri, config["site_url"]).strip()
        _pages[page.file.dest_uri] = f"{text}\n\n---\nSource: {page.canonical_url}\n"
    return markdown


def on_post_build(config, **kwargs):
    site = Path(config["site_dir"])
    for dest, text in _pages.items():
        target = (site / dest).with_suffix(".md")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8", newline="\n")
    print(f"[markdown_twin] {len(_pages)} Markdown files written")
