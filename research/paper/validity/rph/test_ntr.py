import unittest
from ntr import load, panels, rate, recover, standard, total


class NTRTests(unittest.TestCase):
    def test_rounding(self):
        self.assertEqual(recover(37,'16.2'),6)
        for n,v in [(10000,'22.0'),(3,'40.0'),(0,'0.0')]:
            with self.assertRaises(ValueError):
                recover(n,v)

    def test_annual(self):
        r=load()
        self.assertEqual(sum(int(x['miss22']) for x in r.values()),258)
        self.assertEqual(sum(int(x['severe22']) for x in r.values()),1343)
        self.assertEqual([total(g) for g in panels(r)],[(233,1025),(264,1102),(229,1042)])
        self.assertEqual(sum(int(x['team23'] or 0) for x in r.values()),830)

    def test_common(self):
        a,b,c=panels(load())
        s=b.keys()&c.keys()
        early=a.keys()&b.keys()
        self.assertEqual((len(early),total(a,early),total(b,early)),(23,(223,988),(194,936)))
        k=s&a.keys()
        self.assertEqual((len(k),len(s)),(20,23))
        self.assertEqual([total(g,k) for g in (a,b,c)],[(208,946),(185,904),(177,906)])
        self.assertEqual([total(g,s) for g in (b,c)],[(226,1013),(224,1032)])
        for w in (b,c):
            self.assertLess(standard(c,w,s),standard(b,w,s))
        self.assertEqual({i for i in s if rate(c,s-{i})>=rate(b,s-{i})},{'Ålesund'})

    def test_figures(self):
        r=load()
        # Figure 2.3.4.1 hospital rows sum to one more than the narrative.
        for name,percent,n,k in [('all24','severe_pct24',9714,1331),('team24','low_pct24',8767,7704)]:
            v=[(int(x[name]),x[percent]) for x in r.values() if x[name]]
            self.assertEqual(len(v),38)
            self.assertEqual(sum(i for i,p in v),n)
            self.assertEqual(sum(recover(i,p) for i,p in v),k)
        _,_,new=panels(r)
        for site,(_,n) in new.items():
            self.assertEqual(recover(int(r[site]['all24']),r[site]['severe_pct24']),n)
