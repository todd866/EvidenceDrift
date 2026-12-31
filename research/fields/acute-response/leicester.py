"""Brandon 1984 pp.23–24, Mutz 2019 supplement p.91. Counts transcribed."""
from math import exp, log, sqrt
from scipy.stats import fisher_exact
from itertools import product

def triple(a,b,c,d):
    r=a*d/(b*c)
    half=1.95996398454*sqrt(1/a+1/b+1/c+1/d)
    return r,r*exp(-half),r*exp(half)

def rounded(vals):
    return tuple(round(v,2) for v in vals)

def matches(n,m):
    return [(a,c) for a,c in product(range(1,n),range(1,m))
            if rounded(triple(a,n-a,c,m-c))==(5.50,1.13,26.82)]
assert matches(43,34)==[(11,2)]
assert matches(53,42)==[]
print('stop for improvement',triple(11,32,2,32),fisher_exact([[11,32],[2,32]]).pvalue)

# Inverse variance, tau squared set to zero as in the original direct comparison.
assert [(b,l,s) for b,l,s in product(range(1,23), repeat=3)
        if rounded(triple(b,23-b,s,23-s))==(.52,.14,1.93)
        and rounded(triple(l,23-l,s,23-s))==(.66,.19,2.35)
        and rounded(triple(b,23-b,l,23-l))==(.79,.20,3.06)]==[(5,6,8)]
gregory=(5,18,8,15)
def pool(x):
    effects=[triple(*row)[0] for row in (x,gregory)]
    weights=[1/sum(1/i for i in row) for row in (x,gregory)]
    mu=sum(w*log(r) for w,r in zip(weights,effects))/sum(weights)
    delta=1.95996398454/sqrt(sum(weights))
    return rounded([exp(mu+i) for i in (0,-delta,delta)])
for name,row in [('withdrawals',(6,47,10,32)),('plus exclusions',(6,47,12,30)),
                 ('completion complement',(10,43,8,34))]:
    print(name,triple(*row),'pooled',pool(row))
print('Rosa',triple(5,15,2,20))
