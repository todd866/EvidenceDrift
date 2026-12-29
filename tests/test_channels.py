import unittest
from decimal import Decimal

from evaluation.channel_fetch import parse_pubmed
from evaluation.channel_primary import comparisons, numeric, side
from evaluation.channel_selection import frozen, index, outcomes, report


def trial(industry=True, k="NCT00000001", posted=True, phase="PHASE2"):
    return {
        "protocolSection": {
            "identificationModule": {"nctId": k},
            "designModule": {
                "designInfo": {
                    "allocation": "RANDOMIZED",
                    "primaryPurpose": "TREATMENT",
                },
                "phases": [phase],
            },
            "statusModule": {
                "overallStatus": "COMPLETED",
                "primaryCompletionDateStruct": {"date": "2022-02"},
            },
            "sponsorCollaboratorsModule": {
                "leadSponsor": {"class": "INDUSTRY" if industry else "OTHER"}
            },
            "referencesModule": {
                "references": [
                    {"type": "DERIVED", "pmid": "11"},
                    {"type": "RESULT", "pmid": "11"},
                    {"type": "BACKGROUND", "pmid": "12"},
                ]
            },
        },
        "hasResults": posted,
    }


def citations():
    return parse_pubmed(b"""<PubmedArticleSet><PubmedArticle><MedlineCitation><PMID>11</PMID><Article>
<ArticleTitle>Test</ArticleTitle><Abstract><AbstractText>Trial NCT00000001</AbstractText></Abstract>
<PublicationTypeList><PublicationType>Randomized Controlled Trial</PublicationType></PublicationTypeList>
</Article></MedlineCitation></PubmedArticle></PubmedArticleSet>""")


class Channels(unittest.TestCase):
    def test_citation_identity(self):
        p = citations()
        self.assertTrue(outcomes(trial(), p)["single"])
        p["11"]["nct"] = ["NCT00000002"]
        flags = outcomes(trial(), p)
        self.assertTrue(flags["tagged"])
        self.assertFalse(flags["single"])
        p["11"]["protocol"] = True
        self.assertFalse(outcomes(trial(), p)["tagged"])
        self.assertFalse(outcomes(trial(), {"12": citations()["11"]})["linked"])

    def test_standard(self):
        data = [
            trial(),
            trial(False, "NCT00000002", False),
            trial(False, "NCT00000003", True, "PHASE1"),
        ]
        a = report(data, citations())
        self.assertEqual(a["rows"]["posted"], [1, 0, 100, 0, 100])
        self.assertEqual(a["input_pmids"]["links"], 3)
        self.assertEqual(a["input_pmids"]["multiple"], 1)
        self.assertEqual(
            report(data, citations(), depth=0)["rows"]["posted"], [1, 1, 100, 50, 50]
        )
        with self.assertRaises(ValueError):
            index(data + data)

    def test_merged(self):
        old = trial(posted=False)
        old["protocolSection"].pop("referencesModule")
        (record,) = frozen([old], [], [trial()])
        self.assertTrue(outcomes(record, citations())["single"])
        self.assertFalse(record["hasResults"])
        self.assertNotIn("referencesModule", old["protocolSection"])

    def test_threshold(self):
        cut = Decimal(".05")
        for raw, label in [
            (".05", "equal"),
            ("5e-2", "equal"),
            ("<.05", "low"),
            ("≤0.05", "ambiguous"),
            (">0.05", "high"),
            ("≈0.03", "invalid"),
            ("1.4", "invalid"),
            (None, "missing"),
        ]:
            self.assertEqual(side(raw, cut), label)
        self.assertEqual(numeric("0.01")[1], Decimal(".01"))

    def test_multiplicity(self):
        x = trial()
        row = lambda v: {"pValue": v, "nonInferiorityType": "SUPERIORITY"}

        def check(measures):
            return comparisons([x], {"NCT00000001": measures}, citations())

        self.assertEqual(
            check([[row(".04"), row(".06")]])["flow"]["within_measure_straddle"], 1
        )
        c = check([[row(".04")], [row(".06")]])
        self.assertFalse(c["tests"])
        self.assertEqual(c["flow"]["straddle"], 1)
        self.assertEqual(c["flow"]["within_measure_straddle"], 0)
        self.assertEqual(
            check([[row(".04")]])["tests"]["exact/industry/low"]["single"], 1
        )
        self.assertNotIn("exact/industry/low", check([[row("<.01")]])["tests"])

    def test_same_endpoint_is_not_same_contrast(self):
        from evaluation.channel_groups import roles

        x = {
            "pValue": "0.02",
            "groupIds": ["a", "b"],
            "statisticalMethod": "Cox",
            "nonInferiorityType": "SUPERIORITY",
        }
        y = dict(x, pValue="0.15", groupIds=["b", "c"])
        self.assertEqual(roles([[x, y]]), {"different groups", "same measure"})
        self.assertIn("two groups", roles([[x, dict(y, groupIds=["b", "a"])]]))
        self.assertNotIn(
            "two groups",
            roles([[x, dict(y, groupIds=["a", "b"], statisticalMethod="other")]]),
        )
        self.assertEqual(roles([[x], [y]]), set())

    def test_recombination(self):
        from evaluation.mortality_model import diagnostic

        upper, p = diagnostic(0.728, 0.476, 0.955)
        self.assertGreater(upper, 1)
        self.assertAlmostEqual(p, 0.07391, 5)
        upper, p = diagnostic(0.674, 0.502, 1.056)
        self.assertLess(upper, 1)
        self.assertAlmostEqual(p, 0.03756, 5)

    def test_case_mix(self):
        from evaluation.channel_conditioning import contrast

        rows = [
            (Decimal(p), (cell,), {"single": True, "background": False, "candidate": True})
            for p, cell in [(".01", 1), (".9", 1), (".9", 2)]
        ]
        self.assertEqual(contrast(rows, 1)["n"], [1, 1])
        self.assertEqual(contrast(rows, 0)["n"], [1, 2])
        self.assertIsNone(contrast(rows[:1], 1))
