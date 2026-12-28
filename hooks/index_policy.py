"""
MkDocs hook: which project pages are offered to search engines. OFF until the maintainer sets
`extra.index_policy.enabled: true` in mkdocs.yml.

Measured 2026-12-22: 734 of 1,686 English articles are project pages built on one outline; Search
Console showed 1 of them in 90 days (1 impression). Half (362) hold a single dated event.

A project page is offered when it holds at least MIN_EVENTS dated events and links to at least
MIN_HOSTS source sites, or cites MANY_PAGES different pages. The others get `noindex, follow` and
leave the sitemap; readers, links and the Markdown listings keep them. A page comes back by itself
once it passes the threshold.
Machine-translated project pages follow the same switch and are never offered: the original is.
"""

import re

MIN_EVENTS = 2
MIN_HOSTS = 2
# One event but many cited pages is a real article: the only project page Search Console
# showed (capcut) is one of these, and the event count alone held it back.
MANY_PAGES = 10

_EVENT = re.compile(r"^(?:- \*\*|#{1,3} )20\d\d-\d\d-\d\d", re.M)
_HOST = re.compile(r"https?://(?:www\.)?([^/\s)>|\"]+)")

_PAGE = re.compile(r"https?://(?!happyin\.space)[^\s)>|\"]+")

_held: list[str] = []


def offered(markdown: str, meta: dict) -> bool:
    if meta.get("translation") == "machine":
        return False
    hosts = {h.lower() for h in _HOST.findall(markdown)} - {"happyin.space"}
    events = len(_EVENT.findall(markdown))
    pages = set(_PAGE.findall(markdown))
    return (events >= MIN_EVENTS and len(hosts) >= MIN_HOSTS) or len(pages) >= MANY_PAGES


def on_config(config, **kwargs):
    _held.clear()
    return config


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    if src.startswith("projects/") and src != "projects/index.md" and not offered(markdown, page.meta):
        _held.append(src)
        if config["extra"].get("index_policy", {}).get("enabled") is True:
            page.meta["noindex"] = True
    return markdown


def on_post_build(config, **kwargs):
    state = "on" if config["extra"].get("index_policy", {}).get("enabled") is True else "off, would hold back"
    print(f"[index_policy] {state}: {len(_held)} project pages")
