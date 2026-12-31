import math
import unittest
from horizon_pool import FIRST, CUM, pool, compare, scenarios


class HorizonPool(unittest.TestCase):
    def test_direction(self):
        a=[FIRST,CUM]
        b=[(c,d,x,y) for x,y,c,d in a]
        m,v,q=pool(a)
        n,w,r=pool(b)
        self.assertAlmostEqual(m,-n)
        self.assertAlmostEqual(v,w)
        self.assertAlmostEqual(q,r)
        self.assertEqual(compare(a,a)[4],1)
        self.assertAlmostEqual(pool([FIRST,FIRST])[0],math.log(382*594/(576*369)))

    def test_paths(self):
        a=[CUM,CUM,FIRST,CUM]
        b=[CUM,CUM]
        runs=list(scenarios(a,b))
        self.assertEqual([(len(x),len(y)) for _,x,y in runs],[(4,2),(3,2),(3,3),(4,2)])
        for _,x,y in runs[1:]:
            self.assertNotIn(FIRST,x)
        self.assertEqual(runs[2][2].count(FIRST),1)
        self.assertEqual(runs[3][1].count(CUM),4)

    def test_bad_inputs(self):
        for a in ([],[FIRST],[FIRST,(1,1,1,1)],[FIRST,(0,1,1,2)]):
            with self.assertRaises(ValueError):
                pool(a)
