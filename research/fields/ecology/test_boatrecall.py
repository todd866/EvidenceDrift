from unittest import TestCase
from boatrecall import A,B,C,N,U,R,F,fit,trace,product


def answers(p,q,w):
    # Joint responses to the two prompts in one household.
    k = (1-w)*p*q+w*min(p,q)
    return {(1,1):k,(1,0):p-k,(0,1):q-k,(0,0):1-p-q+k}


class Recall(TestCase):
    def test_full_report_table(self):
        for i,j,k in [(2,2,0),(4,4,0),(6,6,5),(6,6,8),(6,6,10),(5,3,5)]:
            x,y,w = F(i,1000),F(j,1000),F(k,10)
            t,a,b,m,loss = fit(x,y,w)
            self.assertTrue(0<m<t)
            totals = [0]*12
            for u,v,count in [(1,1,m),(0,1,t-m),(1,0,t-m),(0,0,N-2*t+m)]:
                left = answers(a if u else x,b if v else y,w)
                right = answers(a if v else x,b if u else y,w)
                for ((g,h),p),((r,s),q) in product(left.items(),right.items()):
                    self.assertGreaterEqual(min(p,q),0)
                    z = g or s
                    indicators = (g,s,g*s,z,z*(r or h),g*h,g*r,h*s,
                                  z!=u,g!=u,s!=u,(g*s)!=u)
                    for n,val in enumerate(indicators):
                        totals[n] += count*p*q*val
            self.assertEqual(tuple(totals),(A,B,C,U,R,*trace(x,y,w),*loss))

    def test_infeasible(self):
        f = F(6,1000)
        t,_,_,m,_ = fit(f,f,0)
        self.assertGreater(m,t)

    def test_rule_reversal(self):
        for f,w,idx in [(2,0,0),(6,8,3)]:
            losses = fit(F(f,1000),F(f,1000),F(w,10))[-1]
            self.assertEqual(losses.index(min(losses)),idx)
