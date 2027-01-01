import unittest
from itertools import combinations
from mosaic import empty, guild


class Sampling(unittest.TestCase):
    def test_exact(self):
        for h in range(8):
            samples = list(combinations(range(7), 4))
            self.assertEqual(
                empty(7, h, 4), sum(min(x) >= h for x in samples) / len(samples)
            )
        with self.assertRaises(ValueError):
            empty(7, 1, 8)

    def test_boundary(self):
        r = dict(Terrestrial="1", Marine="0")
        r.update(
            {
                "Binomial.1.2": "example",
                "Family.1.2": "example",
                "Mass.g": "30000",
                "Diet.Vertebrate": "70",
            }
        )
        self.assertEqual(guild(r), "hunter")
        r["Mass.g"] = "29999"
        self.assertIsNone(guild(r))
