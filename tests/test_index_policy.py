"""The index policy holds back one-event project pages, and does nothing until it is switched on."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace as NS

import jinja2

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "hooks"))

import index_policy as ip  # noqa: E402

RICH = "- **2026-09-01 — A.**\n\n## 2026-09-20 — B\n\n<https://a.example/x> <https://b.example/y>\n"
THIN = "- **2026-09-01 — A.**\n\n<https://a.example/x> <https://b.example/y>\n"


def run(src: str, text: str, enabled: bool, **meta) -> bool:
    page = NS(file=NS(src_uri=src), meta=dict(meta))
    out = ip.on_page_markdown(text, page, {"extra": {"index_policy": {"enabled": enabled}}}, None)
    assert out == text
    return bool(page.meta.get("noindex"))


class IndexPolicy(unittest.TestCase):
    def test_the_repository_ships_it_switched_off(self) -> None:
        config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
        self.assertIn("  index_policy:\n    enabled: false\n", config.replace("\r\n", "\n"))
        self.assertFalse(run("projects/a.md", THIN, enabled=False))

    def test_only_thin_project_pages_are_held_back(self) -> None:
        self.assertTrue(run("projects/a.md", THIN, True))
        self.assertTrue(run("projects/a.md", RICH.replace("b.example", "a.example"), True))
        self.assertFalse(run("projects/a.md", RICH, True))
        broad = "- **2026-09-01 — A.**\n" + " ".join(f"<https://a.example/{i}>" for i in range(10))
        self.assertFalse(run("projects/a.md", broad, True))
        self.assertFalse(run("projects/index.md", "# Projects", True))
        self.assertFalse(run("kafka/a.md", THIN, True))

    def test_machine_translated_project_pages_are_held_back(self) -> None:
        self.assertTrue(run("projects/a.md", RICH, True, translation="machine"))

    def test_held_pages_leave_the_sitemap_and_carry_the_tag(self) -> None:
        env = jinja2.Environment(loader=jinja2.FileSystemLoader(str(ROOT / "overrides")))

        def entry(url: str, **meta) -> NS:
            return NS(page=NS(is_link=False, abs_url="/" + url, canonical_url="https://happyin.space/" + url,
                              update_date="2026-12-10", meta=meta))

        xml = env.get_template("sitemap.xml").render(pages=[entry("keep/"), entry("held/", noindex=True)])
        self.assertTrue(xml.startswith("<?xml"))
        self.assertIn("keep/</loc>", xml)
        self.assertIn("<lastmod>2026-12-10</lastmod>", xml)
        self.assertNotIn("held/", xml)
        template = (ROOT / "overrides" / "main.html").read_text(encoding="utf-8")
        self.assertIn('{% if page and page.meta and page.meta.noindex %}<meta name="robots" content="noindex, follow">{% endif %}', template)


if __name__ == "__main__":
    unittest.main()
