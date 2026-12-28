"""41 pages had an unquoted colon in `title:`; MkDocs dropped their title, description and tags."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "hooks"))

from validate import validate_article  # noqa: E402


def yaml_errors(text: str) -> list[str]:
    return [w for w in validate_article(Path("kafka/a.md"), text) if "not valid YAML" in w]


class FrontMatter(unittest.TestCase):
    def test_an_unquoted_colon_is_an_error(self) -> None:
        self.assertEqual(len(yaml_errors("---\ntitle: Flow Matching: A Contract\n---\n# A\n")), 1)
        self.assertEqual(yaml_errors('---\ntitle: "Flow Matching: A Contract"\n---\n# A\n'), [])
        self.assertEqual(yaml_errors("# A\n"), [])

    def test_every_page_has_valid_front_matter(self) -> None:
        broken = [p.name for p in (ROOT / "docs").rglob("*.md") if yaml_errors(p.read_text(encoding="utf-8"))]
        self.assertEqual(broken, [])


if __name__ == "__main__":
    unittest.main()
