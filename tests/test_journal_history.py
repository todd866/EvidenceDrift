import unittest

from evaluation.journal_history import Journal, budget, standardize


def row(name, prior, recent, papers, events, iso="J"):
    return Journal(name, iso, prior, recent, papers, events, events)


class JournalHistory(unittest.TestCase):
    def test_metrics_choose_different_journals_and_partial_articles(self):
        rows = [
            row("A", 500, 4, 10, 1),
            row("B", 1000, 5, 10, 3),
            row("C", 2000, 0, 10, 8),
        ]
        for metric, expected in (("rate", 0.5), ("count", 1.5), ("output", 4)):
            with self.subTest(metric=metric):
                result = budget(rows, 5, metric)
                self.assertAlmostEqual(result["expected"], expected)
                self.assertAlmostEqual(result["alphabetical"], expected)

    def test_tie_at_boundary_is_weighted_by_articles(self):
        rows = [
            row("First", 500, 8, 2, 1),
            row("Same", 1000, 2, 6, 0, "Z"),
            row("Same", 500, 1, 2, 2, "A"),
            row("Later", 500, 0, 10, 9),
        ]
        for ordered in (rows, rows[::-1]):
            # Two papers from First, then three of eight in the rate tie.
            result = budget(ordered, 5, "rate")
            self.assertAlmostEqual(result["expected"], 1 + 3 * 2 / 8)
            self.assertAlmostEqual(result["alphabetical"], 3)

    def test_budget_endpoints_and_out_of_range(self):
        rows = [row("A", 500, 0, 3, 1), row("B", 500, 0, 7, 2)]
        for k, expected in ((0, 0), (10, 3)):
            result = budget(rows, k, "count")
            for field in ("alphabetical", "expected"):
                self.assertEqual(result[field], expected)
        for k in (-1, 11):
            with self.assertRaises(ValueError):
                budget(rows, k, "count")

    def test_band_limits_and_exposed_article_weights(self):
        rows = []
        for i, (low, high) in enumerate(
            [(500, 999), (1000, 1999), (2000, 3999), (4000, 7999), (8000, 30000)],
            start=1,
        ):
            rows.append(row(f"E{i}", low, 1, i * 4, 1))
            rows.append(row(f"C{i}", high, 0, 20, i))
        # First band controls have one event per 40 articles after pooling.
        rows.append(row("Extra", 950, 0, 20, 0))
        result = standardize(rows)
        self.assertEqual(result["exposed_papers"], 60)
        self.assertEqual(result["exposed_events"], 5)
        self.assertAlmostEqual(
            result["expected_at_control_rates"], 4 / 40 + (4 + 9 + 16 + 25) / 5
        )

    def test_unsupported_bands_cannot_supply_a_reference_rate(self):
        rows = [row("A", 999, 1, 4, 2), row("B", 1000, 0, 8, 7)]
        result = standardize(rows)
        self.assertEqual(result["exposed_papers"], 0)
        self.assertEqual(result["exposed_events"], 0)
        self.assertEqual(result["expected_at_control_rates"], 0)
        rows.extend([row("C", 2000, 1, 10, 6), row("D", 3999, 0, 20, 1)])
        supported = standardize(rows)
        self.assertEqual(supported["exposed_papers"], 10)
        self.assertEqual(supported["exposed_events"], 6)
        self.assertAlmostEqual(supported["expected_at_control_rates"], 0.5)
