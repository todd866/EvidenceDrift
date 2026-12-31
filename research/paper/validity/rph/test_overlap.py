from fractions import Fraction as F
from unittest import TestCase
from overlap import TRIALS,margins,interval,witness,crossover,replay


class Overlap(TestCase):
    def test_replay(self):
        self.assertEqual(tuple(round(x,2) for x in replay(2)),(.79,.64,.97))
        self.assertEqual(tuple(round(x,2) for x in replay(1)),(.76,.60,.97))

    def test_joint_tables(self):
        for arms in TRIALS.values():
            n,a,b,x,y=margins(arms)
            for w in (max(1,a+b-n),min(a,b),crossover(arms)):
                if w is None:
                    continue
                for upper,d in enumerate(interval(arms,w)):
                    t=witness(arms,w,upper)
                    self.assertGreaterEqual(min(map(min,t)),0)
                    self.assertEqual(tuple(map(sum,t)),(n-a,a-x,x))
                    self.assertEqual(tuple(map(sum,zip(*t))),(n-b,b-y,y))
                    self.assertEqual(sum(row[1]+row[2] for row in t[1:]),w)
                    self.assertEqual(F(t[2][1]-t[1][2],w),d)

    def test_cap(self):
        # Exhaust every small nested set of margins and loss assignment.
        for a in range(1,6):
            for b in range(1,6):
                for x in range(a+1):
                    for y in range(x,b+1):
                        arms=((x,a,5),(y,b,5))
                        for k in (1,2,4):
                            feasible=[w for w in range(max(1,2*(a+b-5)),2*min(a,b)+1)
                                      for i in range(w+1) for j in range(i+1)
                                      if 0<=2*x-i<=2*a-w and 0<=k*(2*y-j)<=2*b-w]
                            self.assertEqual(crossover(arms,k),max(feasible,default=None))

    def test_limits(self):
        for key in ("COMPETE","PnROVE"):
            arms=TRIALS[key]
            n,a,b,*_=margins(arms)
            self.assertLess(interval(arms,n//2)[0],0)
            self.assertGreater(interval(arms,n//2)[1],0)
            self.assertLess(interval(arms,min(a,b))[1],0)
            with self.assertRaises(ValueError):
                interval(arms,0)
