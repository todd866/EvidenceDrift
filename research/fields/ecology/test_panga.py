import unittest
from panga import pair, choices, work, BLOCK, table, ET


class Shell(unittest.TestCase):
    def test_combinations(self):
        d = {(1, "a"): (9, 2, 1, 3), (3, "a"): (10, 2, 0, 2)}
        self.assertEqual(pair(d, BLOCK), (2, 2))
        self.assertEqual(
            dict(choices(d, 1, (9, 10))), dict(first=10, second=10, tie=5, neither=10)
        )

    def test_context(self):
        header = (
            (None,) * 3
            + ("Ostreidae",)
            + (None,) * 3
            + ("Conidae",)
            + (None,) * 19
            + ("NISP",)
        )
        row = (3, "abc", 9, 2, None, None, None, 1) + (None,) * 19 + (3,)
        self.assertEqual(work([header, row]), {(3, "abc"): (9, 1, 2, 3)})
        with self.assertRaises(AssertionError):
            work([header, row, row])
        with self.assertRaises(AssertionError):
            work([header, row[:-1] + (2,)])

    def test_table(self):
        node = ET.Element("table")
        for cells in [
            [],
            ["", "", "", "9", "Total"],
            ["", "A", "", "1", "1"],
            ["", "", "", "2", "2"],
            ["", "", "", "3", "3"],
            [],
            ["", "", "", "1.5", ""],
        ]:
            row = ET.SubElement(node, "tr")
            for c in cells:
                ET.SubElement(row, "td").text = c
        counts, vol = table(node)
        self.assertEqual(counts[9, "A"], 3)
        self.assertEqual(vol[9], 1.5)
