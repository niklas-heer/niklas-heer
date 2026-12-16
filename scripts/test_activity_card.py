from datetime import date
import unittest

from activity_card import KINDS, caption, chart, summarize

START = date(2026, 1, 1)
END = date(2026, 3, 25)


def group(visibility, day, n=1, owner="other"):
    return {
        "repository": {"id": owner, "owner": {"login": owner}, "visibility": visibility},
        "contributions": {
            "pageInfo": {"hasNextPage": False},
            "nodes": [{"occurredAt": day + "T12:00:00Z", "commitCount": n}],
        },
    }


def user():
    return {"login": "niklas-heer", "followers": {"totalCount": 0},
            "contributionsCollection": {key: [] for key in KINDS}}


class PublicChart(unittest.TestCase):
    def test_only_public_groups_inside_the_window_count(self):
        account = user()
        data = account["contributionsCollection"]
        data["commits"] = [
            group("PRIVATE", "2026-01-03", 91234, "secret"),
            group("INTERNAL", "2026-01-07", 99),
            group("PUBLIC", "2025-12-31", 99),
            group("PUBLIC", "2026-01-01", 3, "Niklas-Heer"),
            group("PUBLIC", "2026-03-26", 99),
            {"repository": None},
        ]
        data["issues"] = [group("PUBLIC", "2026-03-25")]
        data["reviews"] = [group("PUBLIC", "2026-01-08")]
        stats = summarize(account, START)
        self.assertEqual(stats["weeks"], [3, 1] + [0] * 9 + [1])
        self.assertEqual((stats["projects"], stats["outside"]), (2, 1))
        for output in (chart(stats, START, END, "dark"), caption(stats, START, END)):
            self.assertNotIn("secret", output)
            self.assertNotIn("91234", output)

    def test_empty_and_incomplete_data(self):
        account = user()
        self.assertIn("0 total", chart(summarize(account, START), START, END, "light"))
        event = group("PUBLIC", "2026-01-01")
        account["contributionsCollection"]["prs"] = [event]
        event["contributions"]["pageInfo"]["hasNextPage"] = True
        with self.assertRaises(ValueError):
            summarize(account, START)
        account["contributionsCollection"]["prs"] = [event] * 100
        with self.assertRaises(ValueError):
            summarize(account, START)
        with self.assertRaises(ValueError):
            summarize(dict(user(), followers={"totalCount": None}), START)
