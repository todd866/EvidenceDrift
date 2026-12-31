import io
import unittest

from bajau import extract, fisher, MARKERS


class Checks(unittest.TestCase):
    def test_rounding(self):
        self.assertGreater(fisher(.000425, .064925), .000317264)
        self.assertLess(fisher(.000435, .064935), .000324118)
        self.assertAlmostEqual(fisher(.00043, .06493), .000320692742, places=12)
        self.assertEqual(fisher(1, 1), 1)
        with self.assertRaises(ValueError):
            fisher(-1, .2)

    def test_rows(self):
        header = b"variant_id chromosome effect_allele\n"
        rows = [f"{rs}\t6\tT\n".encode() for rs in sorted(MARKERS)]
        self.assertEqual(extract(io.BytesIO(header + b"".join(rows))).keys(), MARKERS)
        for bad in (rows[:-1], rows + rows, [r.replace(b"T", b"C") for r in rows]):
            with self.assertRaises(ValueError):
                extract(io.BytesIO(header + b"".join(bad)))
