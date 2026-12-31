import math
import unittest
from plot_links import F3,F4,match,mh,summary


class Links(unittest.TestCase):
    def test_collisions(self):
        row=(3,7,4,5)
        self.assertEqual(match({'k':row,'r':(4,5,3,7)},{'a':row,'b':row}),
                         {'k':['a','b'],'r':[]})

    def test_single(self):
        m,v=mh([(3,7,4,5)])
        self.assertAlmostEqual(m,math.log(28/15))
        self.assertAlmostEqual(v,1/3-1/7+1/4-1/5)

    def test_replay(self):
        for fig,expected in [(F3,(1.08,1.01,1.16)),(F4,(1.08,1.00,1.16))]:
            estimate=summary(*mh(fig.values()))
            self.assertEqual(tuple(round(v,2) for v in estimate[:3]),expected)
        fixed=dict(F4)
        fixed['Pilot'],fixed['STAR']=fixed['STAR'],fixed['Pilot']
        self.assertEqual(summary(*mh(fixed.values())),summary(*mh(F4.values())))

    def test_attribution(self):
        from plot_links import ledger,DONOR
        from collections import Counter
        data=list(ledger())
        self.assertEqual(Counter(flag for _,_,flag in data),
                         {():3,('source',):2,('endpoint',):1})
        for r,counts,_ in data:
            if r['matched_source']=='PMC5330984':
                self.assertEqual(counts,DONOR['birth' if r['matched_endpoint']=='live_birth' else 'ongoing'])
            elif r['matched_source']=='31551155':
                self.assertEqual(counts,F3['STAR'])
            else:
                self.assertEqual(counts,(20,48,38,55))
        self.assertEqual([v for r,v,_ in data if r['location']=='fig4-upper'],
                         [F4['STAR'], F4['Pilot']])
