"""
MkDocs hook: the projects/ and organizations/ hubs list all their pages, and those pages stop
repeating the whole list in the sidebar.

Measured on the live site on 2026-12-22: /projects/ linked to 5 pages from its text, while every
one of the 734 project pages carried 788 sidebar links (1,876 words) next to 600-700 words of its
own. Now the hub carries the list in its text, A to Z, and a topic page shows only its neighbours.
navigation.prune does not help here: it drops other sections, never the siblings of the open page.

A section without a hub page keeps its full sidebar, so no page loses its last link.
"""

import posixpath
import re
from pathlib import Path

HUBS = ("projects/index.md", "organizations/index.md")
# simplification: a fixed window; make it a setting if another section needs a different one.
NEIGHBOURS = 10   # pages shown on each side of the open one

_TITLE = re.compile(r"\A---\s*\n.*?^title:\s*(.+?)\s*$.*?^---\s*$", re.S | re.M)
_LINKED = re.compile(r"\]\(([^)\s#]+\.md)")

_titles: dict[str, dict[str, str]] = {}   # hub -> {page source path: title}


def title_of(text: str, src: str) -> str:
    m = _TITLE.match(text)
    return m.group(1).strip("\"'") if m else Path(src).stem.replace("-", " ")


def listing(markdown: str, hub: str, titles: dict[str, str]) -> str:
    """`### A` groups of links to the pages the hub does not link yet."""
    here = posixpath.dirname(hub)
    linked = {posixpath.normpath(posixpath.join(here, t)) for t in _LINKED.findall(markdown)}
    groups: dict[str, list[str]] = {}
    for src, title in sorted(titles.items(), key=lambda kv: (kv[1].casefold(), kv[0])):
        if src in linked:
            continue
        letter = title[0].upper() if title[0].isalpha() else "0-9"
        label = title.replace("[", "\\[").replace("]", "\\]")
        groups.setdefault(letter, []).append(f"- [{label}]({posixpath.relpath(src, here)})")
    return "".join(f"\n\n### {letter}\n\n" + "\n".join(links) for letter, links in groups.items())


def window(children: list, page, size: int = NEIGHBOURS) -> list:
    """The hub page plus `size` siblings on each side of the open page."""
    at = children.index(page)
    lo = max(0, min(at - size, len(children) - 2 * size - 1))
    near = children[lo:lo + 2 * size + 1]
    return [c for c in children if getattr(c, "is_index", False) and c not in near] + near


def on_files(files, config, **kwargs):
    _titles.clear()
    sources = {f.src_uri: f for f in files}
    for hub in HUBS:
        if hub in sources:
            folder = posixpath.dirname(hub) + "/"
            _titles[hub] = {
                src: title_of(f.content_string, src) for src, f in sources.items()
                if src.startswith(folder) and src.endswith(".md") and src != hub
            }
    return files


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    if src in _titles:
        return markdown.rstrip() + listing(markdown, src, _titles[src]) + "\n"
    return markdown


def on_page_context(context, page, config, nav, **kwargs):
    hub = posixpath.dirname(page.file.src_uri) + "/index.md"
    if hub in _titles and page.parent and page in page.parent.children:
        # The navigation tree is shared by all pages: on_post_page puts the full list back.
        page.parent._all_children = page.parent.children
        page.parent.children = window(page.parent.children, page)
    return context


def on_post_page(output, page, config, **kwargs):
    if page.parent and getattr(page.parent, "_all_children", None):
        page.parent.children = page.parent._all_children
        page.parent._all_children = None
    return output
