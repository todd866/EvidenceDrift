import unittest
from datetime import date
from io import StringIO

from evaluation.adjacent_notices import select, targets, transitions
from evaluation.retraction_history import parse


class Adjacent(unittest.TestCase):
    def test_joint_change_is_not_a_pair_of_final_ids(self):
        blank = [set(), set()]
        w = {("5", date(2024, 5, 5))}
        y = {("6", date(2025, 5, 5))}
        edited = {("7", date(2025, 5, 6))}
        first = {"a": blank, "b": blank, "c": blank, "d": [w, set()]}
        final = {x: [w, y] for x in first}
        middle = {"a": [w, edited], "b": [w, y], "c": [set(), y], "d": [w, y]}
        sample = [("r2", "r1", middle), ("r1", "r0", first), ("r5", "r4", final)]
        z = transitions(final, sample)
        self.assertEqual((z["joint_addition"], z["joint_exact_ids_and_dates"]), (2, 1))
        self.assertEqual(z["retraction_alone"], 1)
        self.assertEqual(z["joint_final_dates_gap_days"], [365, 365, 365])
        self.assertEqual(z["no_addition_observed"], 1)
        self.assertEqual(z["adjacent_pairs"], 1)
        for bad in (
            sample[:1],
            sample + [sample[0]],
            sample + [("r", "r", first)],
            sample + [("r3", "r2", {})],
        ):
            with self.assertRaises(ValueError):
                transitions(final, bad)

    def test_edition_headers_and_cohort(self):
        header = "RecordID,RetractionNature,RetractionDate,OriginalPaperDOI,OriginalPaperPubMedID,Subject\n"
        body = (
            "12,Expression of concern,4/1/2024,10.9999/X,,\n"
            "17,Retraction,6/2/2025,10.9999/x,,\n"
            "18,Retraction,6/2/2025,10.9999/y,,\n"
        )
        f = parse(date(2026, 12, 24), StringIO(header + body))
        self.assertEqual(targets(f), {"10.9999/x"})
        self.assertEqual(
            select(f, targets(f))["10.9999/x"],
            [{("12", date(2024, 4, 1))}, {("17", date(2025, 6, 2))}],
        )
        extra = body + "66,Retraction,5/2/2025,10.9999/x,,\n"
        again = parse(date(2026, 12, 24), StringIO(header + extra), focus={"10.9999/x"})
        self.assertEqual(set(again.records), {"10.9999/x"})
        self.assertEqual(
            select(again, targets(f))["10.9999/x"][1],
            {("17", date(2025, 6, 2)), ("66", date(2025, 5, 2))},
        )
        empty = parse(
            date(2026, 12, 24), StringIO(header + body), focus={"10.9999/unseen"}
        )
        self.assertEqual(empty.earliest, {})
        with self.assertRaises(ValueError):
            parse(date(2026, 12, 24), StringIO("Record ID," + header + "1," + body))
