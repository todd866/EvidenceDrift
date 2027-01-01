import os
from itertools import product
from pathlib import Path
import unittest
from contextlib import redirect_stdout
from io import StringIO
from buriedshore import compare, oldest, difference, read, HEARTH


class Endpoints(unittest.TestCase):
    def test_corner_enumeration(self):
        x = [(1, 3), (2, 5)]
        y = [(0, 7), (4, 6)]
        diffs = [max(a) - max(b) for a in product(*x) for b in product(*y)]
        self.assertEqual(difference(oldest(x), oldest(y)), (min(diffs), max(diffs)))

    def test_sources(self):
        with redirect_stdout(StringIO()):
            data, table = read(Path(os.environ["SHORE_INPUT"]))
        self.assertEqual(len(set(x[0] for x in table.values())), 15)
        self.assertEqual(compare(table)[2], (1020, 1460))
        self.assertEqual(compare(data)[2], (-840, -290))
        selected = {**table, HEARTH: data[HEARTH]}
        self.assertEqual(compare(selected)[2], (524, 1065))
        self.assertEqual(compare(selected, "JW1705")[2], (-216, 295))
        self.assertEqual({x[0] for x in selected.values() if x[4] > 6600}, {"JW1705"})
