from unittest import TestCase
from members import count, pair, retained, LIVE, LOSS, BIRTH, MISC, pool, change, mkh


class Members(TestCase):
    def test_partition(self):
        c = count([(0,1,0,1,1,0),(0,0,1,0,1,1),(1,1,1,1,1,0)])
        self.assertEqual(pair(c,1),(0,1,1,1))
        self.assertEqual(pair(c,1,all_assigned=True),(1,2,1,1))
        self.assertEqual(pair(c,2,3),(1,1,0,1))
        for x in [(0,0,0,0,0,0),(0,0,1,None,1,0)]:
            with self.assertRaises(ValueError):
                count([x])

    def test_screen(self):
        self.assertEqual(retained(LIVE,BIRTH),(7,7,13))
        self.assertEqual(retained(LOSS,MISC),(10,10,19))
        self.assertEqual(retained(LIVE,LIVE),(0,0,0))
        with self.assertRaises(ValueError):
            retained(BIRTH,LIVE)

    def test_pool(self):
        self.assertAlmostEqual(pool(BIRTH)[1],.995066,places=5)
        self.assertAlmostEqual(pool(MISC)[0],.91993,places=5)
        r=change(BIRTH,5,(198,343,172,410))
        self.assertLess(pool(r)[0],pool(BIRTH)[0])
        self.assertGreater(pool(r)[1],1)
        self.assertLess(mkh(r)[0],1)
