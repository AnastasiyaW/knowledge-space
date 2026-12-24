"""
MkDocs hook: one H1 per page.

Later updates are appended to topic pages as new `# ` sections, so 20 articles had two to four H1
headings (counted 2026-12-22). Every H1 after the first becomes an H2.
"""

import re

_FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def demote(markdown: str) -> str:
    out, seen, fence = [], False, ""
    for line in markdown.split("\n"):
        m = _FENCE.match(line)
        if m and not fence:
            fence = m.group(1)
        elif m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence):
            fence = ""
        elif not fence and line.startswith("# "):
            line, seen = ("#" + line if seen else line), True
        out.append(line)
    return "\n".join(out)


def on_page_markdown(markdown, page, config, files, **kwargs):
    return demote(markdown)
