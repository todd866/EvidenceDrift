import unittest
from kilifi import contexts, assess, delta, read, P, L


class Models(unittest.TestCase):
    def test_domain_and_fit(self):
        for p, b, se, expect in [
            (0.5, None, None, "one source"),
            (0.01, 0.3, 0.01, "low fit p"),
            (0.5, -0.001, 0.03, "outside"),
            (0.5, 0.02, 0.02, "includes zero"),
            (0.5, 0.2, 0.04, "positive lower limit"),
        ]:
            self.assertEqual(assess((0, p, b, se)), expect)

    def test_se(self):
        self.assertEqual(
            delta((1, 0.2, 0.108, 0.029), (2, 0.4, 0.031, 0.02)), (0.077, 0.009, 0.049)
        )

    def test_columns(self):
        row = (P, 2, 0.34, "-", L, "Dinka", 0, 0.1, 0.9, 0, 0.03, 0.03)
        self.assertEqual(read([()] * 4 + [row])[P, (L, "Dinka")], (5, 0.34, 0.1, 0.03))
        with self.assertRaises(AssertionError):
            read([()] * 4 + [row, row])

    def test_context_prefix(self):
        self.assertEqual(contexts([(4, 403), (4, " 403b"), (4, 402), (4, "1403")]), 2)
