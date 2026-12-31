"""Cross-check the reported aggregates by direct enumeration."""
import itertools
import unittest
import south as s


class CalendarAndSites(unittest.TestCase):
    def test_calendar(self):
        for keep,expected in [(lambda v: True,[1,1,2,2]),
                              (lambda v:v[18]=="Yes",[0,0,0,1])]:
            for offset,target in zip((0,200,400,600),expected):
                shore,rest=([s.age(v) for v in s.rows if keep(v) and
                             (s.site(v) in s.coast)==flag] for flag in (True,False))
                links=[(i,j) for i,(a,b) in enumerate(shore) for j,(c,d) in enumerate(rest)
                       if max(a-offset,c)<=min(b-offset,d)]
                def possible(n):
                    return any(len({x for x,y in group})==len({y for x,y in group})==n
                               for group in itertools.combinations(links,n))
                self.assertTrue(possible(target))
                self.assertFalse(possible(target+1))

    def test_single_site(self):
        self.assertEqual(len(s.refs),19)
        self.assertEqual(len(s.groups[s.focal]),1)
        self.assertEqual(len(s.single),3)
        self.assertGreater(min(s.single),0)
        self.assertAlmostEqual(s.mean(s.single),s.balanced(s.groups,s.focal))

    def test_four_way(self):
        for drop,positive in [(None,15),("Matjes River",8)]:
            units={i:k for i,k in s.groups.items() if i!=drop}
            others=set(units)-{s.focal}
            results=[]
            for ref in s.refs:
                terms=[]
                for j,k in itertools.permutations(others,2):
                    terms.append(s.mean(s.edge(a,b)+s.edge(c,ref)-s.edge(b,c)-s.edge(a,ref)
                                        for a,b,c in itertools.product(units[s.focal],units[j],units[k])))
                self.assertAlmostEqual(s.mean(terms),s.balanced(units,s.focal,ref))
                results.append(s.mean(terms))
            self.assertEqual(sum(r>0 for r in results),positive)

    def test_panels(self):
        self.assertEqual([len(p) for p in s.panels],[11]*6)
        self.assertEqual([sum(p[-1][0]>0 for p in part)
                          for part in (s.panels[:3],s.panels[3:])],[3,0])
