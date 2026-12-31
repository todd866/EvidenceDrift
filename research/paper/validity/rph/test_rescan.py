from unittest import TestCase
from scipy.stats import fisher_exact
from rescan import Screen, bounds, fisher


class RescanTest(TestCase):
    def test_sharp(self):
        screens=[Screen(n,t,p) for n in range(1,6) for t in range(n+1) for p in range(t+1)]
        for s in screens:
            for flag in [False,True]:
                possible=[h for h in range(s.n-s.tested+1)
                          if not flag or h*s.tested<=s.positive*(s.n-s.tested)]
                self.assertEqual(possible,list(range(s.cap(flag)+1)))
                other=Screen(7,4,2)
                ds=[other.rate(j)-s.rate(h) for h in possible for j in range(other.cap(flag)+1)]
                self.assertEqual((min(ds),max(ds)),bounds(s,other,flag))

    def test_two_denominators(self):
        a,b=Screen(62,56,3),Screen(83,46,4)
        for flag,n,m in [(False,62,83),(True,56,46)]:
            self.assertAlmostEqual(float(fisher(a,b,flag)),fisher_exact([[3,n-3],[4,m-4]])[1])
        self.assertEqual((a.cap(True),b.cap(True)),(0,3))
        self.assertLess(b.rate(),a.rate())
        self.assertGreater(b.rate(1),a.rate())

    def test_impossible(self):
        with self.assertRaises(ValueError):
            Screen(5,2,3)
        with self.assertRaises(ValueError):
            Screen(5,4,3).rate(2)

    def test_monthly(self):
        from rescan_months import solve, use, acc, rounds
        for jan in (False,True):
            out=solve('used',jan)
            self.assertEqual(set(out),{(461,n,13) for n in range(381,385)})
            self.assertFalse(solve('all',jan))
            for key,path in out.items():
                self.assertEqual(tuple(map(sum,zip(*path))),key)
                self.assertEqual(len(path),17+int(jan))
                for (n,j,k),u,v in zip(path,use,acc):
                    self.assertTrue(0<=k<=j<=n)
                    self.assertEqual((200*j+n)//(2*n),u)
                    self.assertEqual((200*(j-k)+j)//(2*j),v)
        self.assertTrue(rounds(7,8,88))
        self.assertFalse(rounds(7,8,87))
