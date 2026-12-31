from reference import load, lowest, score, split, F, Path
import os, unittest
from itertools import product


class Checks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows, cls.other = load(Path(os.environ["REFERENCE_DATA"]))

    def test_pairing(self):
        self.assertEqual(len(self.other), 41)
        self.assertEqual(score(*split(self.rows, 9)), F(39, 42))
        self.assertEqual(score(*split(self.rows, 8)), F(36, 42))
        self.assertEqual(score([3], [3]), F(1, 2))

    def test_extreme(self):
        a, b = [3, 6], [4]
        z = [2, 2, 4, 7, 9]
        for n in range(6):
            actual = min(
                score(
                    a + [v for v, k in zip(z, q) if k == 1],
                    b + [v for v, k in zip(z, q) if k == 2],
                )
                for q in product(range(3), repeat=5)
                if q.count(0) == 5 - n
            )
            self.assertEqual(actual, lowest(a, b, z, n)[0])

    def test_witness(self):
        z = [r[-2:] for r in self.rows] + self.other
        self.assertEqual(
            sorted(x for x, y in z if y > 50)[:8], [25, 38, 38, 47, 47, 50, 50, 50]
        )
        self.assertEqual(
            sorted(x for x, y in z if y <= 50)[-8:], [41, 44, 45, 48, 55, 58, 59, 61]
        )
        self.assertEqual(sum((x > 45) != (y > 50) for x, y in z), 8)

    def test_subset(self):
        sub = [r for r in self.rows if r[2] != "Tasmania" and not r[1]]
        self.assertEqual([len(x) for x in split(sub, 9)], [6, 2])
        self.assertEqual(score(*split(sub, 9)), F(3, 4))
