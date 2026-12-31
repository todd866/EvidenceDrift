from unittest import TestCase
from falls import AGE, FALL, REST, DEAD, SCALE, F, tables, report, score, reversals


class FallTests(TestCase):
    def test_independent(self):
        # Independent loop over oldest and middle bands, direct rational rates.
        count=mono=first=0
        gap=F(1)
        for z in range(140):
            for y in range(165):
                x=207-z-y
                if not 0<=x<=127:
                    continue
                count+=1
                v=(x,y,z)
                f=[F(i,n) for i,n in zip(v,FALL)]
                r=[F(d-i,n) for d,i,n in zip(DEAD,v,REST)]
                delta=sum(n*(a-b) for n,a,b in zip(AGE,f,r))
                self.assertEqual(delta*SCALE,score(v))
                if f[0]<=f[1]:
                    self.assertLess(delta,0)
                    first+=1
                if sorted(f)==f and sorted(r)==r:
                    mono+=1
                if delta>=0:
                    gap=min(gap,max(f[0]-f[1],f[1]-f[2],r[0]-r[1],r[1]-r[2]))
        self.assertEqual((count,mono,first),(15204,985,6667))
        self.assertEqual(gap,F(4765,138736))
        self.assertEqual(reversals((47,57,103)),gap)

    def test_repairs(self):
        for i in range(3):
            d=tuple(v+(j==i) for j,v in enumerate(DEAD))
            for k in [207,208]:
                _,mono,_,first=report(d,k)
                self.assertLess(mono[1][1][0],0)
                self.assertEqual(first[1][1][0]>0,k==208)

    def test_disclosure(self):
        from disclosure import project, rank
        from falls import queries
        with self.assertRaises(ValueError):
            project([],int,{'a':int})
        groups=queries()
        self.assertEqual([i for i,w in rank(groups)],[1,0,2])
        self.assertEqual([v.sign for _,v in sorted(groups[1].items())],
                         [1]*41+[0]*66+[-1]*58)
        self.assertTrue(all(v.sign==0 for v in groups[2].values()))
        for i in range(3):
            d=tuple(v+(j==i) for j,v in enumerate(DEAD))
            for k in [207,208]:
                self.assertEqual(rank(queries(d,k))[0][0],1)
