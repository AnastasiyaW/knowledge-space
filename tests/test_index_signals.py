"""SEO audit 2026-12-22: the projects hub linked to 5 of 734 pages while every project page carried
788 sidebar links, news-event dates were published as page dates, 20 pages had several H1."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

import jinja2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "hooks"))

import git_dates  # noqa: E402
import single_h1  # noqa: E402
import topic_hub  # noqa: E402


def source(src: str, title: str = "") -> NS:
    return NS(src_uri=src, content_string=f"---\ntitle: \"{title}\"\n---\n\n# {title}\n" if title else "# x\n")


def section(count: int, folder: str = "projects"):
    parent = NS()
    pages = [NS(is_index=i == 0, parent=parent, file=NS(src_uri=f"{folder}/{'index' if i == 0 else f'p{i:03}'}.md"))
             for i in range(count)]
    parent.children = pages
    return pages


class Hub(unittest.TestCase):
    def setUp(self) -> None:
        topic_hub.on_files([source("projects/index.md", "Projects"), source("projects/b.md", "beta [2]"),
                            source("projects/a.md", "Alpha"), source("projects/n.md", "3D Thing"),
                            source("kafka/x.md", "X"), source("organizations/o.md", "Org")], {})

    def test_the_hub_lists_every_page_of_its_folder_once(self) -> None:
        out = topic_hub.on_page_markdown("# Projects\n\n[Alpha](a.md)\n", NS(file=NS(src_uri="projects/index.md")), {}, None)
        self.assertEqual(out.count("(a.md)"), 1)
        self.assertIn("### B\n\n- [beta \\[2\\]](b.md)", out)
        self.assertIn("### 0-9\n\n- [3D Thing](n.md)", out)
        self.assertNotIn("x.md", out)

    def test_other_pages_are_unchanged(self) -> None:
        self.assertEqual(topic_hub.on_page_markdown("t", NS(file=NS(src_uri="projects/a.md")), {}, None), "t")

    def test_sidebar_shows_neighbours_and_is_restored(self) -> None:
        pages = section(735)
        for at in (0, 1, 5, 400, 734):
            topic_hub.on_page_context({}, pages[at], {}, None)
            shown = pages[at].parent.children
            self.assertIn(pages[at], shown)
            self.assertIn(pages[0], shown)
            self.assertLessEqual(len(shown), 2 * topic_hub.NEIGHBOURS + 2)
            topic_hub.on_post_page("html", pages[at], {})
            self.assertIs(pages[at].parent.children, pages)

    def test_a_section_without_a_hub_keeps_its_sidebar(self) -> None:
        pages = section(97, "organizations")   # setUp has no organizations/index.md
        topic_hub.on_page_context({}, pages[50], {}, None)
        self.assertEqual(len(pages[50].parent.children), 97)


class Dates(unittest.TestCase):
    def render(self, src: str, meta: dict) -> dict:
        git_dates._ROOT[:] = [ROOT]
        git_dates._DATES.clear()
        git_dates._DATES["docs/" + src] = ("2026-09-05", "2026-12-10")
        page = NS(file=NS(src_uri=src), meta=meta, update_date=None)
        git_dates.on_page_markdown("", page, {"docs_dir": str(ROOT / "docs")}, None)
        return page.meta

    def test_a_news_event_date_is_not_the_page_date(self) -> None:
        meta = self.render("projects/gigachat.md", {"date": "2023-05-12"})
        self.assertEqual((meta["published"], meta["updated"]), ("2026-09-05", "2026-12-10"))

    def test_a_date_written_by_hand_still_wins_elsewhere(self) -> None:
        self.assertEqual(self.render("blog/posts/welcome.md", {"date": "2026-03-01"})["published"], "2026-03-01")

    def test_readers_see_the_date_the_markup_states(self) -> None:
        self.assertEqual(self.render("kafka/a.md", {})["revision_date"], "2026-12-10")
        self.assertNotIn("revision_date", self.render("index.md", {}))


class SingleH1(unittest.TestCase):
    def test_later_h1_become_h2_and_code_is_untouched(self) -> None:
        text = "# A\n\n```bash\n# comment\n```\n\n# B\n\n### C\n"
        self.assertEqual(single_h1.demote(text), "# A\n\n```bash\n# comment\n```\n\n## B\n\n### C\n")

    def test_every_article_has_one_h1_after_the_hook(self) -> None:
        import re
        for folder in ("projects", "organizations"):
            for p in (ROOT / "docs" / folder).glob("*.md"):
                body = re.sub(r"^(```|~~~).*?^\1", "", single_h1.demote(p.read_text(encoding="utf-8")), flags=re.S | re.M)
                self.assertEqual(len(re.findall(r"^# ", body, re.M)), 1, p.name)


class Title(unittest.TestCase):
    def setUp(self) -> None:
        text = (ROOT / "overrides" / "main.html").read_text(encoding="utf-8")
        start = text.index("{% block htmltitle %}")
        self.template = jinja2.Environment().from_string(text[start:text.index("{% endblock %}", start) + 14])

    def title(self, home: bool = False, **meta) -> str:
        page = NS(meta=meta, title=meta.get("title", ""), is_homepage=home)
        return self.template.render(page=page, config=NS(site_name="Happyin Knowledge Space")).strip()

    def test_titles(self) -> None:
        self.assertEqual(self.title(title="Laminar"), "<title>Laminar - Happyin Knowledge Space</title>")
        long = "Chunking Strategies for Retrieval (September 2026)"
        self.assertEqual(self.title(title=long), f"<title>{long}</title>")
        self.assertEqual(self.title(title="Kafka & Co"), "<title>Kafka &amp; Co - Happyin Knowledge Space</title>")
        self.assertEqual(self.title(home=True, title="Home", seo_title="Notes"), "<title>Notes</title>")
        self.assertEqual(self.title(home=True, title="Home"), "<title>Happyin Knowledge Space</title>")


if __name__ == "__main__":
    unittest.main()
