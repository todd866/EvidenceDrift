import unittest

from evaluation.percentage_plot import PLOT, TABLE, compare_row

# Verified table event count, denominator, unrelated percentage and plotted triple.
# PMC7723763, acute kidney injury. PMC8814312, ventricular arrhythmia.
CONTROLS = (
    (6, 1099, 7.4, (0.01, 0.00, 0.01)),
    (76, 1305, 78.3, (0.06, 0.05, 0.07)),
    (28, 191, 28.0, (0.15, 0.10, 0.20)),
    (27, 4526, 29.4, (0.01, 0.00, 0.01)),
    (13, 324, 11.4, (0.04, 0.02, 0.06)),
    (86, 455, 85.9, (0.19, 0.15, 0.22)),
    (14, 414, 14.0, (0.03, 0.02, 0.05)),
)


class UnitControls(unittest.TestCase):
    def test_numerical_matches_with_wrong_endpoint(self):
        for x, n, percent, printed in CONTROLS:
            with self.subTest(events=x, n=n):
                args = {"sample": n, "percent": percent, "events": x}
                both = compare_row(printed, same_endpoint=True, **args)
                self.assertIn("reported_events", both)
                self.assertIn("percent_as_count", both)
                self.assertEqual(
                    compare_row(printed, same_endpoint=False, **args),
                    ("reported_events",),
                )

    def test_known_plot_and_masked_rows(self):
        for (pct, n), row in zip(TABLE, PLOT, strict=True):
            matches = compare_row(row[:3], sample=n, percent=pct, same_endpoint=True)
            self.assertIn("percent_as_count", matches)
            self.assertEqual("rate" in matches, n == 100)
            self.assertEqual(
                compare_row(row[:3], sample=n, percent=pct, same_endpoint=False), ()
            )

    def test_invalid_counts(self):
        for sample, events in [(0, 0), (15, 16), (10, 2.1)]:
            with self.assertRaises(ValueError):
                compare_row(
                    (0.01, 0, 0.02),
                    sample=sample,
                    events=events,
                    percent=10,
                    same_endpoint=True,
                )
