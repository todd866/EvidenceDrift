from fractions import Fraction
from itertools import combinations
from pathlib import Path
import unittest


class Shells(unittest.TestCase):
    def test_exact(self):
        record = Path(__file__).with_name("qafzeh.txt").read_text().splitlines()
        tails = [Fraction(line.split()[-1]) for line in record if line.startswith("tiny")]
        expected = []
        for m in [4, 3]:
            for tiny in (0, 1):
                pool = [1]*(7+tiny)+[0]*(m-tiny)
                samples = list(combinations(pool, 7))
                expected.append(Fraction(sum(map(all, samples)), len(samples)))
        self.assertEqual(tails, expected)

    def test_cluster(self):
        self.assertLess(Fraction(415, 1000)**7, Fraction(1, 20))
        self.assertGreater(Fraction(415, 1000)**3, Fraction(1, 20))
