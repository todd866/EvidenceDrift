import os
import unittest
import pymupdf
from witness import extract, patterns


class Witness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with pymupdf.open(os.environ['SOURCE_PDF']) as pdf:
            cls.attention = extract(''.join(p.get_text() for p in pdf))
        cls.rows = list(patterns())

    def test_scoring(self):
        # Manually checked against the two donor panels of Table 2.
        self.assertEqual([''.join(map(str, r)) for r in self.attention],
                         ['33333033', '33121233', '03203033', '33333332'])

    def test_choices(self):
        self.assertEqual(len(set(self.rows)), 4**7)
        for row in self.rows:
            self.assertEqual(len(row), 17)
            self.assertEqual([sum((i,j) in row for j in range(4)) for i in range(4)],
                             [3,3,3,1])
            self.assertEqual([sum((i,j) in row for j in range(4,8)) for i in range(4)],
                             [1,1,1,4])

    def test_sharp(self):
        both = {(i,j) for i in range(4) for j in range(8) if self.attention[i][j] == 3}
        self.assertEqual({len(r & both) for r in self.rows}, set(range(8,14)))
        self.assertTrue(all((2,0) in r or (2,3) in r for r in self.rows))
        early = {(i,j) for i,j in both if i < 3 and j < 4}
        late = {(i,j) for i,j in both if i < 3 and j >= 4}
        self.assertEqual((len(early),len(late)), (7,8))
        self.assertEqual(min(8*len(r & early)-7*len(r & late) for r in self.rows), 11)
