import os
import unittest
from hubtools import Path,read,arc,span,gap,pace,inf


class Audit(unittest.TestCase):
    def test_intervals(self):
        self.assertEqual(span('~45-40'),(40,45))
        self.assertAlmostEqual(gap(span('>45'),(37.95,41.86)),3.14)
        self.assertEqual(gap(span('<41'),span('~40')),0)

    def test_clock(self):
        self.assertEqual(pace(1000,45,45),inf)
        self.assertEqual(pace(1000,45,44),25)
        self.assertEqual(arc((30,45),(30,45)),0)

    def test_data(self):
        rows,dates,loc,start=read(Path(os.environ['TOOLS_DIR']))
        self.assertEqual(rows[25][1],rows[27][1])
        self.assertEqual(round(arc(rows[25][1],loc['ZlatyKun'])),200)
        self.assertEqual(dates['Oase1'],(37.95,41.86))
        self.assertEqual(round(arc(start,loc['Ust_Ishim'])),4068)
