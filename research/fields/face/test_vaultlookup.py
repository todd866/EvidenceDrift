import gzip
import struct
import unittest
from pathlib import Path
from vaultlookup import linear


class Lookup(unittest.TestCase):
    def test_two_references(self):
        names = b"1\x0021\x00"
        blob = b"TBI\x01" + struct.pack("<8i", 2, 0, 1, 2, 2, 0, 1, len(names)) + names
        for offset in (73, 89):
            blob += struct.pack("<iIiQQiQQ", 1, 5, 1, 7, 9, 2, offset, offset + 1)
        self.assertEqual(linear(gzip.compress(blob)), {"1": (73, 74), "21": (89, 90)})

    def test_printed_results(self):
        raw = Path("vaultlookup.txt").read_text().splitlines()
        head = next(i for i, s in enumerate(raw) if s.startswith("segment accession"))
        rows = [s.split() for s in raw[head + 1 : head + 16]]
        self.assertEqual([int(row[0]) for row in rows], list(range(1, 16)))
        self.assertEqual(len(set(row[1] for row in rows)), 15)
        for j, key in enumerate(raw[head].split()[2:], 2):
            p = [float(row[j]) for row in rows]
            self.assertTrue(all(0 < x <= 1 for x in p))
            expected = {
                "rs10923781": 11,
                "rs11757185": 2,
                "rs9557284": 1,
                "rs2247822": 1,
            }
            self.assertEqual(p.index(min(p)) + 1, expected[key])
            strict = [i for i, x in enumerate(p, 1) if x * 2527 * 15 < 0.05]
            self.assertEqual(
                strict, [1, 2, 5, 11] if key in ("rs10923781", "rs11757185") else []
            )
