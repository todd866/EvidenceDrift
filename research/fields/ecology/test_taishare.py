import os
import unittest
from html import unescape
from pathlib import Path
import re
from taishare import compatible, metrics, tables


class TaiTest(unittest.TestCase):
    def test_rounding(self):
        self.assertTrue(compatible(159, 200, 80, 1))
        self.assertFalse(compatible(161, 200, 80, 1))

    def test_reconstruction(self):
        for n, count in [(303, 26), (331, 28)]:
            rows = list(tables(n))
            self.assertEqual(len(set(rows)), count)
            for x, u, y, v in rows:
                self.assertEqual(x+u+y+v, n)
                self.assertTrue(x < y < 2*x and 9*u < v)
                self.assertNotEqual(x+y, 246)
                self.assertEqual(metrics((x,u,y,v))['weighted loss saved at 2:1 per observation']*n,
                                 min(2*x-y, v-2*u))

    def test_sensitivity(self):
        for n in (303, 331):
            rows = list(tables(n, 2))
            self.assertTrue(any(x > y for x,u,y,v in rows))
            self.assertTrue(all(y < 2*x and 9*u < v for x,u,y,v in rows))

    @unittest.skipUnless(os.getenv('TAI_HTML'), 'source checked in replay')
    def test_paper(self):
        raw = Path(os.environ['TAI_HTML']).read_text()
        text = ' '.join(unescape(re.sub('<[^>]+>', '', raw)).split())
        for phrase in ('303 data points of 32 individuals', '331 data points',
                       '80% of all adult beggars', '97% of hunters and 70% of non-hunters',
                       '246/251', '3 out of the 7 hunters and 54 out of the 71 bystanders'):
            self.assertTrue(phrase in text, phrase)
