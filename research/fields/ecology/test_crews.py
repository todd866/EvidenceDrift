import unittest
from crews import CLUSTER, CORE, pools, mix, frontline


class Fleet(unittest.TestCase):
    def test_cells(self):
        self.assertEqual(sum(CLUSTER), 189)
        self.assertEqual(sum(CORE), 96)
        self.assertEqual(mix(), (832, 237, 595))
        self.assertTrue(all(x <= y for x, y in zip(CORE, CLUSTER)))

    def test_independent(self):
        # Marginal requirements rise with each additional boat from one pool.
        for n in (2, 4):
            for size in range(8, 15):
                costs = []
                for men, boats in pools(n):
                    for j in range(boats):
                        used = min(size, max(0, men - size * j))
                        costs.append(size - used)
                self.assertEqual(
                    frontline(n, size), [sum(sorted(costs)[:k]) for k in range(21)]
                )

    def test_peak(self):
        for n in (2, 4):
            f = frontline(n)
            self.assertEqual((f[9], f[10], f[20]), (0, 1, 43 - n))
            self.assertLessEqual(f[20], 189 - sum(x for x, _ in pools(n)))
