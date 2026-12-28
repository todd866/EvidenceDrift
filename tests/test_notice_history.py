import json
import unittest

from evaluation.notice_history import compare


def link(key, source="publisher"):
    return {"DOI": key, "source": source, "type": "retraction"}


def row(key, marked=False, incoming=False, outgoing=False):
    r = {"DOI": key, "title": ["RETRACTED: Trial" if marked else "Trial"]}
    if incoming:
        r["updated-by"] = [link(key)]
    if outgoing:
        r["update-to"] = [link(key)]
    return r


class NoticeHistory(unittest.TestCase):
    a, b, c = "10.9999/a", "10.9999/b", "10.9999/c"

    def test_unchanged_totals_mask_different_articles(self):
        old = [row(self.a, True, True, True), row(self.b)]
        new = [row(self.a, incoming=True), row(self.b.upper(), True, True, True)]
        result = compare(iter(old), iter(new))
        self.assertEqual(json.loads(json.dumps(result)), result)
        full = "title+incoming+outgoing"
        self.assertEqual(result["matrix"], {full: {"incoming": 1}, "none": {full: 1}})
        self.assertEqual(result["changed"][self.a], [full, "incoming"])
        self.assertEqual(result["gained"]["linked"], [self.b])
        self.assertEqual(result["lost"]["linked"], [])
        for f in ("title", "outgoing"):
            self.assertEqual(result["lost"][f], [self.a])
            self.assertEqual(result["gained"][f], [self.b])
            self.assertEqual(
                [result["totals"][s][f] for s in ("before", "after", "union")],
                [1, 1, 2],
            )

    def test_coverage_and_unknown_titles(self):
        a = row(self.a, True)
        notice = {"DOI": self.c, "update-to": [link(self.a), link("10.9999/out")]}
        result = compare([a, row(self.b), notice], [a, {"DOI": self.b, "title": [" "]}])
        self.assertEqual(result["shared"], 2)
        self.assertEqual(result["compared"], 1)
        self.assertEqual(result["only_before"], 1)
        self.assertEqual(result["missing_title"], 1)
        self.assertEqual(result["outside_targets"], {"before": 1, "after": 0})
        self.assertEqual(result["unmatched_notice_targets"], {"before": 1, "after": 0})
        self.assertEqual(result["matrix"], {"title": {"title": 1}})
        self.assertFalse(result["changed"])

    def test_separate_notice_and_source_changes(self):
        before = [row(self.a), {"DOI": self.b, "update-to": [link(self.a)]}]
        after = [
            {**row(self.a), "updated-by": [link(self.c, "index")]},
            {"DOI": self.b},
        ]
        result = compare(before, after)
        self.assertEqual(result["matrix"], {"outgoing": {"incoming": 1}})
        self.assertEqual(result["by_source"]["publisher"]["lost"], [self.a])
        self.assertEqual(result["by_source"]["index"]["gained"], [self.a])
        self.assertEqual(result["gained"]["linked"], [])
        self.assertEqual(result["lost"]["linked"], [])

    def test_duplicate_and_invalid_unmatched_work(self):
        for bad in (
            [row(self.a), row("doi:" + self.a.upper())],
            [{"DOI": self.b, "title": "bad"}],
        ):
            with self.assertRaises(ValueError):
                compare([], bad)
        self.assertEqual(compare([row(self.a)], [row(self.b)])["matrix"], {})
