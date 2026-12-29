import unittest

from evaluation.within_pair import candidates, mask
from evaluation.within_score import combine, report, tally, votes
from evaluation.within_tokens import choices, tokens


def measure(p, t="week 2", counts=(7, 8)):
    return {
        "groups": [{"id": i, "title": i} for i in "AB"],
        "timeFrame": t,
        "denoms": [
            {
                "units": "People",
                "counts": [
                    {"groupId": i, "value": str(n)} for i, n in zip("AB", counts)
                ],
            }
        ],
        "analyses": [
            {
                "pValue": p,
                "groupIds": ["A", "B"],
                "statisticalMethod": "t",
                "nonInferiorityType": "SUPERIORITY",
            }
        ],
    }


class Within(unittest.TestCase):
    def test_match(self):
        a, b, c = measure("<.05"), measure(".2", "week 1"), measure(".6", counts=(8, 7))
        c["analyses"][0]["groupIds"].reverse()
        options = sorted(candidates("trial", [a, b, c, measure(".05")]))
        self.assertEqual(len(options), 2)
        self.assertEqual(options[0][1]["indices"], [0, 2])
        self.assertFalse(options[0][1]["same_counts"])
        self.assertTrue(options[1][1]["same_counts"])
        b["groups"][0]["title"] = "something else"
        c["analyses"][0]["nonInferiorityType"] = "NON_INFERIORITY"
        self.assertFalse(list(candidates("trial", [a, b, c])))

    def test_tokens(self):
        s = "NCT12345678 P<.05, p=0.003, p value was .10 and P ≥ 0.6"
        self.assertEqual(mask(s).count("[test]"), 4)
        self.assertNotIn("12345678", mask(s))
        self.assertEqual(list(map(str, tokens(s))), ["0.003", "0.10"])
        a = measure(".3")
        a["analyses"] += measure("<.001")["analyses"]
        self.assertFalse(list(choices("a", [a])))
        a["analyses"][1]["pValue"] = ".02"
        self.assertEqual(len(list(choices("a", [a]))), 1)

    def test_readings(self):
        r = {
            "papers": {"p": "Rates 8% vs 4%"},
            "aliases": {"a": ["p", 0, 0], "b": ["p", 1, 1]},
        }
        data = ["a|Y|N|8% vs 4%|-", "b|N|Y|-|8% vs 5%"]
        v, bad = votes({"t": r}, data)
        self.assertEqual(bad, ["b"])
        self.assertEqual(combine(r, v, None), "UN")
        self.assertEqual(combine(r, v, 0), "YN")
        for lines in (data[:1], data * 2):
            with self.assertRaises(ValueError):
                votes({"t": r}, lines)

    def test_one_trial(self):
        r = {
            "papers": {"p": "", "q": ""},
            "aliases": {
                "a": ["p", 0, 0],
                "b": ["p", 1, 1],
                "c": ["q", 0, 0],
                "d": ["q", 1, 1],
            },
            "first": "high",
            "industry": True,
            "common_time": True,
            "common_method": True,
            "superiority": True,
            "same_counts": True,
        }
        v = {"a": "YN", "b": "YN", "c": "NN", "d": "NN"}
        self.assertEqual(
            report({"r": r}, {"r": combine(r, v, None)})["all"][2:4], [0, 1]
        )
        self.assertEqual(tally(["YN"] * 9 + ["NY"] * 2 + ["UN"])[6:], [7, 8, 0.06543])
        self.assertEqual(tally(["YN"] * 10 + ["NY"] * 2)[-1], 0.038574)

    def test_window_rounding(self):
        for rate, expected in [
            (30.9, 56),
            (21.5, 39),
            (30.4, 55),
            (27.1, 49),
            (29.3, 53),
            (18.8, 34),
        ]:
            self.assertEqual(
                [x for x in range(182) if round(100 * x / 181, 1) == rate], [expected]
            )
