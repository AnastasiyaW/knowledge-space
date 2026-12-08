"""Topic pages link to the topics they name, name them, or share a rare tag; home lists fresh ones."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "hooks"))

import related_topics as rt  # noqa: E402


def page(title: str, body: str, tags: str = "organization", aliases: str = "") -> str:
    alias = f"aliases: [{aliases}]\n" if aliases else ""
    return f"---\ntitle: {title}\ntags: [{tags}]\n{alias}---\n\n# {title}\n\n{body}\n"


TOPICS = {
    "organizations/openai.md": rt.parse("organizations/openai.md",
                                        page("OpenAI", "Competes with Anthropic.", aliases='"OpenAI"')),
    "organizations/anthropic.md": rt.parse("organizations/anthropic.md", page("Anthropic", "Makes Claude.")),
    "projects/claude-code.md": rt.parse("projects/claude-code.md",
                                        page("Claude Code", "A CLI.", tags="project, agents", aliases='"Claude Code"')),
    "projects/codex.md": rt.parse("projects/codex.md", page("Codex", "Another CLI.", tags="project, agents")),
    "projects/openaiish.md": rt.parse("projects/openaiish.md", page("Lone", "Mentions OpenAIish and NotOpenAI-x only.")),
}


class RelatedTopicsTest(unittest.TestCase):
    def test_mentions_link_both_ways(self):
        related = rt.relate(TOPICS)
        self.assertIn("organizations/anthropic.md", related["organizations/openai.md"])
        self.assertIn("organizations/openai.md", related["organizations/anthropic.md"])

    def test_shared_rare_tag_links_but_generic_tag_does_not(self):
        related = rt.relate(TOPICS)
        self.assertEqual(related["projects/codex.md"], ["projects/claude-code.md"])
        self.assertNotIn("organizations/anthropic.md", related["projects/codex.md"])

    def test_name_inside_a_longer_word_is_not_a_mention(self):
        self.assertEqual(rt.relate(TOPICS)["projects/openaiish.md"], [])

    def test_section_uses_relative_links_across_folders(self):
        text = rt.section("projects/codex.md", ["organizations/openai.md"], TOPICS, "Related")
        self.assertIn("- [OpenAI](../organizations/openai.md)", text)

    def test_home_block_goes_above_domains(self):
        rt._topics.clear(); rt._topics.update(TOPICS)
        rt._related.clear(); rt._recent[:] = ["projects/codex.md"]
        home = SimpleNamespace(file=SimpleNamespace(src_uri="index.md"))
        out = rt.on_page_markdown("# Home\n\nIntro.\n\n## Domains\n\nList.\n", home, {}, None)
        self.assertLess(out.index("## Recently updated"), out.index("## Domains"))
        self.assertIn("- [Codex](projects/codex.md)", out)

    def test_page_without_relations_is_unchanged(self):
        rt._topics.clear(); rt._topics.update(TOPICS)
        rt._related.clear(); rt._related.update(rt.relate(TOPICS))
        lone = SimpleNamespace(file=SimpleNamespace(src_uri="projects/openaiish.md"))
        self.assertEqual(rt.on_page_markdown("body", lone, {}, None), "body")


if __name__ == "__main__":
    unittest.main()
