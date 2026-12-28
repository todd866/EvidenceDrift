import unittest

from evaluation.notice_links import inventory


def link(doi, kind="retraction"):
    return {"DOI": doi, "type": kind, "source": "publisher"}


class NoticeLinks(unittest.TestCase):
    def test_notice_and_article_point_to_the_same_target(self):
        notice = {"DOI": "10.9999/notice", "update-to": [link("10.9999/A")]}
        article = {
            "DOI": "10.9999/a",
            "title": ["RETRACTED: Study A"],
            "updated-by": [link("10.9999/notice")],
        }
        found = inventory([notice, article, notice])
        self.assertEqual(found["targets"], ["10.9999/a"])
        self.assertEqual(found["both"], found["targets"])
        for key in ("self_linked", "title_only", "without_retracted_title"):
            self.assertEqual(found[key], [])

    def test_one_way_and_self_links(self):
        records = [
            {"DOI": "10.9999/Z", "update-to": [link("10.9999/b")]},
            {
                "DOI": "10.9999/c",
                "title": ["Unchanged title"],
                "updated-by": [link("10.9999/C")],
            },
            {"DOI": "10.9999/a", "update-to": [link("10.9999/a")]},
        ]
        found = inventory(records)
        self.assertEqual(found["targets"], ["10.9999/a", "10.9999/b", "10.9999/c"])
        self.assertEqual(found["outgoing_only"], ["10.9999/a", "10.9999/b"])
        self.assertEqual(found["incoming_only"], ["10.9999/c"])
        self.assertEqual(found["both"], [])
        self.assertEqual(found["self_linked"], ["10.9999/a", "10.9999/c"])
        self.assertEqual(found["without_retracted_title"], ["10.9999/c"])

    def test_title_and_other_notices_do_not_establish_retraction(self):
        found = inventory(
            [
                {"DOI": "10.9999/a", "title": ["RETRACTED: Study A"]},
                {"DOI": "10.9999/b", "updated-by": [link("10.9999/d", "erratum")]},
                {"DOI": "10.9999/c", "update-to": [link("10.9999/e", "withdrawal")]},
            ]
        )
        self.assertEqual(found["title_only"], ["10.9999/a"])
        self.assertEqual(found["targets"], [])

    def test_invalid_identifiers(self):
        for row in ({}, {"DOI": "10.9999/a", "update-to": [link("bad")]}):
            with self.subTest(row=row), self.assertRaises(ValueError):
                inventory([row])

    def test_normalize_without_treating_missing_titles_as_unmarked(self):
        case = inventory(
            [{"DOI": "https://doi.org/10.9999/A", "update-to": [link("doi:10.9999/a")]}]
        )
        self.assertEqual(case["without_title_record"], ["10.9999/a"])
        self.assertEqual(case["without_retracted_title"], [])
        with self.assertRaises(TypeError):
            inventory([{"DOI": "10.9999/a", "updated-by": "bad"}])
