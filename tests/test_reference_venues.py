import unittest
from collections import Counter

from evaluation.reference_venues import FRAME, PREFIX, census, classify


class VersionChecks(unittest.TestCase):
    def test_title_or_doi_is_insufficient(self):
        self.assertEqual(
            classify({"DOI": PREFIX + "457", "year": "2025", "article-title": "CHECK"}),
            "unresolved",
        )
        self.assertEqual(
            classify({"unstructured": "CHECK. arXiv:2506.11129."}), "other_venue"
        )
        self.assertEqual(
            classify({"journal-title": "Adv Sci (Weinh)", "volume": "12"}),
            "other_venue",
        )
        self.assertEqual(
            classify(
                {
                    "journal-title": "Ann Oncol",
                    "unstructured": "arXiv",
                    "volume": "36",
                    "article-title": "23P Sample",
                    "first-page": "S216",
                }
            ),
            "unresolved",
        )
        self.assertEqual(
            classify(
                {
                    "journal-title": "Ann Oncol",
                    "volume": "36",
                    "article-title": "23P Sample",
                    "first-page": "S216",
                }
            ),
            "abstract_corroborated",
        )

    def test_no_silent_coverage_loss(self):
        items = [line.split() for line in FRAME.splitlines()]
        counts = Counter(PREFIX + s for s, _, _ in items)
        articles = [
            {"DOI": key, "is-referenced-by-count": value}
            for key, value in counts.items()
        ]
        articles.extend(
            {"DOI": PREFIX + str(10000 + i), "is-referenced-by-count": 0}
            for i in range(374 - len(articles))
        )
        for x in articles:
            x["title"] = ["WITHDRAWN: 23P Sample"]
            x["update-to"] = [
                {"DOI": x["DOI"], "type": "retraction", "source": "publisher"}
            ]
        citing = [
            {"DOI": d, "reference": [{"key": k, "DOI": PREFIX + s}]}
            for s, d, k in items
        ]
        self.assertEqual(len(census(articles, citing)), 12)
        with self.assertRaises(ValueError):
            census(
                [{**articles[0], "title": ["ordinary title"]}] + articles[1:], citing
            )
        with self.assertRaises(ValueError):
            census([{**articles[0], "update-to": []}] + articles[1:], citing)
        key = (items[0][1], items[0][2])
        ref = citing[0]["reference"][0]
        ref.update(
            {
                "journal-title": "Ann Oncol",
                "first-page": "S216",
                "volume": "36",
                "article-title": "20P Unrelated",
            }
        )
        self.assertEqual(census(articles, citing)[key][2], "unresolved")
        ref["article-title"] = "23P Sample"
        self.assertEqual(census(articles, citing)[key][2], "abstract_corroborated")
        with self.assertRaises(ValueError):
            census(articles, citing[1:])
        with self.assertRaises(ValueError):
            census(articles, citing + citing[:1])
        with self.assertRaises(ValueError):
            census(articles[:-1], citing)
        citing[1]["reference"][0]["key"] = "changed"
        with self.assertRaises(ValueError):
            census(articles, citing)
