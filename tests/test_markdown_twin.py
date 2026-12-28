"""The Markdown an agent reads must carry links that work outside the site."""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "hooks"))

import markdown_twin  # noqa: E402

SITE = "https://happyin.space/"


class MarkdownTwin(unittest.TestCase):
    def link(self, text: str, src: str = "kafka/x.md") -> str:
        return markdown_twin.absolute_links(text, src, SITE)

    def test_relative_links_become_page_urls(self) -> None:
        self.assertEqual(self.link("[a](topics.md)"), "[a](https://happyin.space/kafka/topics/)")
        self.assertEqual(self.link("[a](../go/index.md#b)"), "[a](https://happyin.space/go/#b)")
        self.assertEqual(self.link("[a](index.md)", "about.md"), "[a](https://happyin.space/)")

    def test_other_text_is_untouched(self) -> None:
        for text in ("[a](https://x.dev/readme.md)", "[a](#part)", "```\n[a](topics.md)\n```", "[a](../../out.md)"):
            self.assertEqual(self.link(text), text)

    def test_files_are_written_next_to_the_html(self) -> None:
        def page(src: str, dest: str, home: bool = False) -> SimpleNamespace:
            return SimpleNamespace(file=SimpleNamespace(src_uri=src, dest_uri=dest), is_homepage=home,
                                   canonical_url=SITE + dest.removesuffix("index.html"))
        with tempfile.TemporaryDirectory() as tmp:
            config = {"site_url": SITE, "site_dir": tmp}
            markdown_twin._pages.clear()
            self.assertEqual(markdown_twin.on_page_markdown("# X", page("kafka/x.md", "kafka/x/index.html"), config), "# X")
            markdown_twin.on_page_markdown("home", page("index.md", "index.html", home=True), config)
            markdown_twin.on_post_build(config)
            self.assertEqual((Path(tmp) / "kafka/x/index.md").read_text(encoding="utf-8"),
                             "# X\n\n---\nSource: https://happyin.space/kafka/x/\n")
            self.assertFalse((Path(tmp) / "index.md").exists())

    def test_the_hook_runs_right_after_wikilinks(self) -> None:
        config = (ROOT / "mkdocs.yml").read_text(encoding="utf-8")
        self.assertIn("  - hooks/wikilinks.py\n  - hooks/markdown_twin.py\n", config)


if __name__ == "__main__":
    unittest.main()
