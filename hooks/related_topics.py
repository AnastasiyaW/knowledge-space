"""
MkDocs hook: link organization and project pages to each other, and the home page to fresh ones.

Search Console, 2026-12-08: of the 746 organization and project pages, organizations/openai,
organizations/yandex and every sampled project page were "URL is unknown to Google";
organizations/nvidia was "Discovered - currently not indexed". A topic page linked only from
a list of 87 or 657 names, and linking to no other topic, gives a crawler one way in.

Each topic page gets a "Related" section built from the pages it names, the pages that name
it, and shared tags; the home page gets the most recently changed topics above "## Domains".
"""

from __future__ import annotations

import posixpath
import re
import subprocess
from pathlib import Path

TOPIC_DIRS = ("organizations/", "projects/")
GENERIC_TAGS = {"organization", "project"}
MAX_RELATED = 8
MAX_RECENT = 12
MIN_NAME = 4
FRONT = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)

_topics: dict[str, dict] = {}
_related: dict[str, list[str]] = {}
_recent: list[str] = []


def _field(front: str, key: str) -> list[str]:
    m = re.search(rf"^{key}:\s*(.+)$", front, re.M)
    if not m:
        return []
    value = m.group(1).strip()
    if value.startswith("["):
        return [v.strip().strip("\"'") for v in value[1:-1].split(",") if v.strip()]
    return [value.strip("\"'")]


def parse(src: str, text: str) -> dict:
    m = FRONT.match(text)
    front, body = (m.group(1), text[m.end():]) if m else ("", text)
    title = (_field(front, "title") or [Path(src).stem])[0]
    names = {n for n in [title, *_field(front, "aliases")] if len(n) >= MIN_NAME}
    tags = {t for t in _field(front, "tags") if t not in GENERIC_TAGS}
    return {"title": title, "names": names, "tags": tags, "body": body}


def relate(topics: dict[str, dict], limit: int = MAX_RELATED) -> dict[str, list[str]]:
    """Rank other topics by mentions in either direction (weight 3 each) and shared tags."""
    owner: dict[str, set[str]] = {}
    for src, t in topics.items():
        for n in t["names"]:
            owner.setdefault(n, set()).add(src)
    score: dict[str, dict[str, int]] = {src: {} for src in topics}
    if owner:
        # one alternation, longest names first, so "OpenAI Codex" wins over "OpenAI"
        names = sorted(owner, key=len, reverse=True)
        mention = re.compile(r"(?<![\w-])(" + "|".join(map(re.escape, names)) + r")(?![\w-])")
        for a, ta in topics.items():
            for b in {s for n in mention.findall(ta["body"]) for s in owner[n]} - {a}:
                score[a][b] = score[a].get(b, 0) + 3
                score[b][a] = score[b].get(a, 0) + 3
    by_tag: dict[str, set[str]] = {}
    for src, t in topics.items():
        for tag in t["tags"]:
            by_tag.setdefault(tag, set()).add(src)
    for members in by_tag.values():
        if len(members) > 50:
            continue  # a tag shared by dozens of pages says nothing about any pair of them
        for a in members:
            for b in members - {a}:
                score[a][b] = score[a].get(b, 0) + 1
    return {src: [b for b, _ in sorted(s.items(), key=lambda kv: (-kv[1], topics[kv[0]]["title"]))][:limit]
            for src, s in score.items()}


def last_changed(docs: Path) -> dict[str, str]:
    """docs-relative path -> last commit day, for topic pages only; empty outside git."""
    try:
        log = subprocess.run(["git", "log", "--format=%x00%cs", "--name-only", "--no-renames", "--",
                              *[d.rstrip("/") for d in TOPIC_DIRS]],
                             cwd=docs, capture_output=True, text=True, encoding="utf-8", check=True).stdout
        top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=docs, capture_output=True,
                             text=True, encoding="utf-8", check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return {}
    prefix = docs.resolve().relative_to(Path(top).resolve()).as_posix().rstrip("/") + "/"
    day, seen = "", {}
    for line in log.splitlines():
        if line.startswith("\x00"):
            day = line[1:]
        elif line.startswith(prefix) and day:
            seen.setdefault(line[len(prefix):], day)
    return seen


def section(page_src: str, targets: list[str], topics: dict[str, dict], heading: str) -> str:
    here = posixpath.dirname(page_src)
    lines = [f"- [{topics[t]['title']}]({posixpath.relpath(t, here)})" for t in targets]
    return f"\n\n## {heading}\n\n" + "\n".join(lines) + "\n"


def on_files(files, config, **kwargs):
    docs = Path(config["docs_dir"])
    _topics.clear()
    for f in files:
        src = f.src_uri
        if src.endswith(".md") and src.startswith(TOPIC_DIRS) and not src.endswith("index.md"):
            _topics[src] = parse(src, (docs / src).read_text(encoding="utf-8"))
    _related.clear()
    _related.update(relate(_topics))
    changed = last_changed(docs)
    _recent[:] = sorted((s for s in _topics if s in changed), key=lambda s: (changed[s], s), reverse=True)[:MAX_RECENT]
    return files


def on_page_markdown(markdown, page, config, files, **kwargs):
    src = page.file.src_uri
    if src in _topics and _related.get(src):
        return markdown.rstrip() + section(src, _related[src], _topics, "Related")
    if src == "index.md" and _recent:
        block = section(src, _recent, _topics, "Recently updated").lstrip("\n") + "\n"
        if "\n## Domains" in markdown:
            return markdown.replace("\n## Domains", "\n" + block + "\n## Domains", 1)
        return markdown.rstrip() + "\n\n" + block
    return markdown
