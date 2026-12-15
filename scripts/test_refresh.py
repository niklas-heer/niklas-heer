"""Run with uv run --with PyYAML==6.0.3 python scripts/test_refresh.py."""
import unittest
from unittest.mock import patch

import refresh


FEED = """<rss><channel>
<item><title>A new [post] | &lt;tag&gt;</title><link>https://nheer.com/posts/new/</link></item>
<item><title>Selected</title><link>https://nheer.com/posts/selected/</link></item>
</channel></rss>"""


class TestProfile(unittest.TestCase):
    def test_only_public_projects_reach_query(self):
        def entry(name, meta):
            return {"name": name, "object": {"text": f"---\n{meta}\n---\nBody"}}

        projects = refresh.catalog([
            entry("public.md", "visibility: public\nrepo: niklas-heer/example"),
            entry("private.md", "visibility: private\nrepo: niklas-heer/personal"),
            {"name": "screens", "object": {}},
        ])
        with patch.object(refresh, "github", return_value={"p0": {}}) as api:
            refresh.activity(projects)
        query = api.call_args.args[0]
        self.assertIn('name:"example"', query)
        self.assertNotIn("personal", query)
        with self.assertRaises(ValueError):
            refresh.catalog([entry("bad.md", "visibility: public\nrepo: unknown/other")])

    def test_activity_uses_independent_dates_and_preserves_curated_copy(self):
        projects, stats = {}, {}
        for n in range(1, 5):
            repo = f"niklas-heer/repo{n}"
            projects[repo] = {
                "title": f"Tool {n}",
                "video": {"kind": "film", "youtube": f"abc1234567{n}", "published": f"2026-03-0{n}"},
            }
            stats[repo] = {
                "isPrivate": n == 4, "isArchived": False,
                "defaultBranchRef": {"target": {"committedDate": f"2026-01-0{n}"}},
                "latestRelease": {"tagName": "v1", "publishedAt": f"2026-02-0{5-n}"},
            }
        intro = "[Selected](https://nheer.com/posts/selected/)"
        block = refresh.render(projects, stats, FEED, intro)
        self.assertIn("3 public projects", block)
        self.assertNotIn("Tool 4", block)
        self.assertLess(block.index("[Tool 3]"), block.index("[Tool 1]"))
        self.assertLess(block.index("Tool 1 v1"), block.index("Tool 2 v1"))
        self.assertNotIn("Tool 3 v1", block)
        self.assertIn("| Videos | [Tool 3](https://youtu.be/abc12345673)", block)
        self.assertNotIn("abc12345671", block)
        self.assertIn(r"A new \[post\] \| &lt;tag&gt;", block)
        self.assertNotIn("Selected", block)
        before = f"{intro}\n{refresh.START}\nold\n{refresh.END}\nfooter"
        after = refresh.replace(before, block)
        self.assertEqual(after, before.replace("old", block))
        self.assertEqual(refresh.replace(after, block), after)

    def test_invalid_inputs_cannot_overwrite_readme(self):
        for text in ["no markers", refresh.END + refresh.START, refresh.START * 2 + refresh.END]:
            with self.assertRaises(ValueError):
                refresh.replace(text, "changed")
        with self.assertRaises(ValueError):
            refresh.posts(FEED.replace("nheer.com", "elsewhere.example"))
        with self.assertRaises(ValueError):
            refresh.render({}, {}, FEED, "")


if __name__ == "__main__":
    unittest.main()
