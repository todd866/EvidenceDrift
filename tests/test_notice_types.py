import unittest
from types import SimpleNamespace

from evaluation.notice_frame import pairs
from evaluation.notice_types import classify, evaluate, screen_article
from evaluation.pubmed_pairs import RETRACTION

N = "10.1016/j.notice.42"
A = "10.1016/j.test.23"
B = "10.1016/j.test.24"


def entry(rid="1", target=A, kind="Retraction", day="1/10/2026"):
    return {
        "Record ID": rid,
        "RetractionNature": kind,
        "Subject": "(HSC) Medicine",
        "RetractionDate": day,
        "RetractionDOI": N,
        "OriginalPaperDOI": target,
        "OriginalPaperPubMedID": "2",
        "RetractionPubMedID": "1",
    }


def edge(key, kind, source="publisher"):
    return {"DOI": key, "type": kind, "source": source}


class NoticeTypes(unittest.TestCase):
    def setUp(self):
        self.row = pairs([entry()])[1][0]
        self.works = {
            N: {
                "DOI": N,
                "title": ["Retraction notice to a paper"],
                "update-to": [
                    edge(A, "erratum"),
                    edge(A, "retraction", "retraction-watch"),
                    edge(B, "retraction"),
                ],
            },
            A: {
                "DOI": A,
                "updated-by": [
                    edge(N, "erratum"),
                    edge(N, "retraction", "retraction-watch"),
                ],
            },
        }

    def test_provenance_and_exact_partner(self):
        result = classify(self.row, self.works, {})
        self.assertTrue(result["split_type"])
        self.assertTrue(result["combined_forward"])
        self.assertFalse(result["publisher_forward"])
        self.assertFalse(result["with_title"])
        self.assertTrue(result["notice_type_or_title_lead"])
        self.works[A]["updated-by"].append(edge(B, "retraction"))
        result = classify(self.row, self.works, {})
        self.assertFalse(result["publisher_either"])
        self.assertTrue(result["original_only_publisher"])
        self.assertTrue(result["original_only_exact_or_self"])
        self.works[A]["updated-by"] = [edge(B, "retraction")]
        self.assertFalse(
            classify(self.row, self.works, {})["original_only_exact_or_self"]
        )
        self.works[A]["updated-by"].append(edge(N, "retraction"))
        self.assertTrue(classify(self.row, self.works, {})["publisher_either"])

    def test_unavailable_is_distinct_from_no_incoming_link(self):
        self.assertEqual(screen_article(A, {})["status"], "record_missing")
        self.assertEqual(
            screen_article(A, {A: {"DOI": A}})["status"], "no_incoming_retraction_link"
        )
        report = screen_article(A, self.works)
        self.assertEqual(report["status"], "inspect_notice")
        self.assertEqual(report["links"], {"retraction-watch": [N]})
        with self.assertRaises(ValueError):
            screen_article(A, {A: {"DOI": B}})

    def test_missing_and_self_links(self):
        out = classify(self.row, {}, {})
        self.assertTrue(out["missing_notice"] and out["missing_target"])
        self.works[A]["title"] = ["WITHDRAWN: example"]
        self.assertFalse(classify(self.row, self.works, {})["with_title"])
        self.works[A]["title"] = ["RETRACTED: example"]
        self.assertTrue(classify(self.row, self.works, {})["with_title"])
        self.works[A]["update-to"] = [edge(A, "retraction")]
        out = classify(self.row, self.works, {})
        self.assertFalse(out["publisher_either"])
        self.assertTrue(out["with_self"])

    def test_registry_denominator(self):
        counts, rows = pairs(
            [
                entry(),
                entry("2"),
                entry("3", B),
                entry("4", N),
                entry("5", "unknown"),
                entry("6", day="12/25/2026"),
                entry("7", kind="Correction"),
            ]
        )
        self.assertEqual(len(rows), 3)
        self.assertEqual(counts["Retraction_input"], 5)
        report, _ = evaluate(rows, self.works, {})
        self.assertEqual(report["Retraction_1016_health"]["pairs"], 2)
        self.assertEqual(report["Retraction_1016_health"]["notices"], 1)
        self.assertEqual(report["Correction_all"]["targets"], 1)
        self.assertEqual(report["Retraction_all"]["missing_target"], 1)
        with self.assertRaises(ValueError):
            evaluate(rows * 2, {}, {})
        with self.assertRaises(ValueError):
            pairs([entry(), entry()])

    def test_correction_target_can_also_have_an_old_retraction(self):
        counts, rows = pairs([entry(day="01/01/2024"), entry("2", kind="Correction")])
        self.assertEqual(counts, {"Correction_input": 1})
        self.assertTrue(rows[0]["also_retracted"])
        self.works[A]["title"] = ["RETRACTED: example"]
        report, _ = evaluate(rows, self.works, {})
        self.assertEqual(report["Correction_all"]["correction_retracted_flagged"], 1)

    def test_medline_needs_both_identities_and_link(self):
        med = {
            1: SimpleNamespace(doi=N, types={RETRACTION}, links={("RetractionOf", 2)}),
            2: SimpleNamespace(doi=A, pmid=2),
        }
        self.assertTrue(classify(self.row, self.works, med)["med_pair_split"])
        report, _ = evaluate([{**self.row, "health": False}], self.works, med)
        self.assertEqual(report["Retraction_all"]["med_verified"], 0)
        self.assertEqual(report["Retraction_all"]["med_pair"], 0)
        self.works[A]["title"] = ["REMOVED: sample"]
        self.assertTrue(
            classify(self.row, self.works, med)["med_pair_unmarked_removed"]
        )
        med[2].doi = B
        self.assertFalse(classify(self.row, self.works, med)["med_pair"])
        med[2].doi = A
        med[1].links = {("RetractionIn", 2)}
        self.assertFalse(classify(self.row, self.works, med)["med_pair"])
