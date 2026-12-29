import gzip
import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from evaluation.forest_pair import MACE, NAILS, refit
from evaluation.review_frame import QUERY, audit, records


class TestYear(unittest.TestCase):
    def setUp(self):
        t = TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.root = Path(t.name)
        self.r = {"id": "123", "source": "MED", "firstIndexDate": "2025-04-14"}

    def page(self, hits, total=None):
        page = {
            "query": QUERY,
            "hits": hits,
            "cursor": "*",
            "total": total or len(hits),
            "next": "next",
        }
        (self.root / "page-0000.json.gz").write_bytes(
            gzip.compress(json.dumps(page).encode())
        )

    def test_integrity(self):
        for h in [
            [self.r, self.r],
            [dict(self.r, firstIndexDate="2024-12-31")],
            [dict(self.r, source="PMC")],
        ]:
            self.page(h)
            with self.assertRaises(ValueError):
                list(records(self.root))
        self.page([self.r], 2)
        with self.assertRaisesRegex(ValueError, "incomplete"):
            list(records(self.root))

    def test_denominators(self):
        s = " <b>RR</b>: 0.72 (95% CI 0.51–1.01), <i>p</i>&lt;0.01. "
        self.page(
            [
                self.r,
                dict(self.r, id="134", abstractText=s * 2),
                dict(self.r, id="135", abstractText="no match"),
            ]
        )
        a = audit(records(self.root), self.root)
        self.assertEqual(
            a["papers"],
            {
                "records": 3,
                "abstracts": 2,
                "matched": 1,
                "paired": 1,
                "flagged": 1,
                "inside_significant": 1,
            },
        )
        self.assertEqual(
            (a["statements"], a["distinct_in_paper"], a["proofs"]), (2, 1, 2)
        )

    def test_method_switch(self):
        d, r = [refit(MACE, "RR", m) for m in ("DL", "REML")]
        self.assertAlmostEqual(d["q"], 13.64874, 4)
        self.assertAlmostEqual(d["p"], 0.059584, 5)
        self.assertAlmostEqual(r["p"], 0.048079, 5)
        self.assertLess(r["hi"], 1)
        self.assertGreater(r["hk_hi"], 1)
        self.assertGreater(d["hi"], 1)

    def test_stable_direction(self):
        for m in ("DL", "REML"):
            o = refit(NAILS, "OR", m)
            self.assertEqual(
                [round(o[k], 2) for k in ("estimate", "lo", "hi")], [0.53, 0.40, 0.71]
            )
            self.assertLess(o["hk_hi"], 1)

    def test_signal_separation(self):
        from evaluation.signal_map import matrix, tabulate

        articles = [
            dict(self.r, doi="10.1111/AB"),
            dict(self.r, id="456", doi="10.1111/CD"),
        ]
        graph = {"Duped": {"123": [456, 456], "780": [456]}}
        notes = [
            {
                "OriginalPaperPubMedID": "123",
                "OriginalPaperDOI": "10.1111/ab",
                "RetractionNature": "Correction",
            },
            {
                "OriginalPaperPubMedID": "456",
                "OriginalPaperDOI": "10.1111/ab",
                "RetractionNature": "Retraction",
            },
        ]
        m = matrix(articles, graph, notes)
        self.assertEqual(m["Duped citing several"], {"456"})
        self.assertEqual(m["Correction"], {"123"})
        self.assertEqual(m["ambiguous"], {"123", "456"})
        self.assertNotIn("Retraction", m)
        self.assertEqual(tabulate(m)["Duped source"]["parsed"], 0)

    def test_weekly_repair(self):
        from unittest.mock import patch

        from evaluation.review_frame import reconcile

        def fetch(cursor, query=QUERY, result_type="core", page_size=250):
            if query == QUERY:
                data = [self.r] if cursor == "*" else []
                return {"query": query, "cursor": cursor, "hits": data, "total": 2, "next": "next"}
            hits = []
            if "EXT_ID" in query:
                hits = [dict(self.r, id="124")]
            elif "2025-04-09 TO" in query:
                hits = [self.r, dict(self.r, id="124")]
            return {"query": query, "cursor": cursor, "hits": hits, "total": len(hits)}

        with patch("evaluation.review_frame.fetch_page", fetch):
            self.assertEqual(len(reconcile(self.root, True)), 2)
        self.assertEqual([x["id"] for x in reconcile(self.root)], ["123", "124"])
