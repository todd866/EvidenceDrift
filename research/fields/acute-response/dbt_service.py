"""Table 2, doi 10.1017/S1754470X23000211. Sensitivity, no individual records."""
from math import comb
from fractions import Fraction as F

def tables(n, pre, post):
    for both in range(max(0, pre+post-n),min(pre,post)+1):
        loss, gain = pre-both, post-both
        discord = loss+gain
        diff = abs(gain-loss)
        p = F(2*sum(comb(discord,k) for k in range(min(loss,gain)+1)),2**discord)
        yield loss, gain, F(diff**2,discord), F((diff-1)**2,discord), min(1,p)

def denominators(x,pct):
    return [n for n in range(x,156) if (2*pct-1)*n <= 200*x < (2*pct+1)*n]

print('nearest percent',denominators(124,80),denominators(137,89))
for n,x,y in [(155,124,137),(154,124,137),(154,123,137)]:
    t=list(tables(n,x,y))
    assert all(not (13635 <= v*1000 < 13645) for row in t for v in row[2:4])
    print(n,x,y,len(t),'tables','extremes',[[float(z) for z in r] for r in (t[0],t[-1])])
    print('p below .05 at losses', [r[0] for r in t if r[-1]<F(1,20)])
