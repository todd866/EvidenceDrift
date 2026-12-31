from unittest import TestCase
from horizon import LIVE, LOSS, PE, NEW_LIVE, replace_ho, pool, mkh


class Horizon(TestCase):
    def test_guideline(self):
        for rows,expected in [(LIVE,[1.15,.90,1.47,27.64]),
                              (LOSS,[.86,.73,1.02,7.10]),
                              (PE,[1.84,.77,4.37,.06])]:
            self.assertEqual([round(n,2) for n in pool(rows)[:4]],expected)
        self.assertEqual(tuple(map(sum,zip(*LIVE))),(936,3027,750,2541))
        self.assertEqual(tuple(map(sum,zip(*LOSS))),(312,3354,324,2869))

    def test_horizon(self):
        self.assertEqual([n for n in range(244,334) if pool(replace_ho(n))[1]>1],
                         list(range(294,334)))
        r = replace_ho(174+159)
        self.assertEqual(r[:3]+r[4:],LIVE[:3]+LIVE[4:])
        self.assertTrue(all(pool(r[:i]+r[i+1:])[1]>1 for i in range(8)))
        self.assertLess(mkh(LIVE)[0],1)
        self.assertGreater(mkh(r)[0],1)
        self.assertGreater(mkh(r+(NEW_LIVE,))[0],1)
