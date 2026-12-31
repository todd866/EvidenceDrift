"""Two synthetic allocations, never patient data. Python 3.11+, standard library."""
from math import sqrt, isclose
from statistics import mean, stdev

# Arbitrary counts matching selected summaries in Schut et al. (2005), pp. 502-503.
counts = [39,21,18,22,34,12,12,26,30,36,13,18,38,29]
turns = [306,281,138,287,181,64,96,271,204,256,153,91,207,111]
specific = [0]*5 + [1]*2 + [2]*5 + [9,11]
baseline = [1,-1]*7


def dot(a, b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def unit(x, *basis):
    y = [v-mean(x) for v in x]
    for b in basis:
        scale = dot(y,b)/dot(b,b)
        y = [v-scale*w for v,w in zip(y,b,strict=True)]
    return [v/sqrt(dot(y,y)) for v in y]


def rates(x):
    return [v/n for v,n in zip(x,turns,strict=True)]


def construct():
    # Match both WISPI partial correlations by orthogonal projection.
    f = unit(counts, baseline)
    p = unit(rates(counts), baseline)
    g = unit(p, f)
    z = unit(range(14), baseline, f, g)
    a = .25
    b = (.62-a*dot(f,p))/dot(g,p)
    c = sqrt(1-a*a-b*b)
    y = [a*i+b*j+c*k for i,j,k in zip(f,g,z,strict=True)]
    order = sorted(range(14), key=lambda i:y[i]/turns[i])
    def assign(values):
        v = [0]*14
        for i,x in zip(order,values,strict=True):
            v[i] = x
        return v
    return y, assign(specific), assign(reversed(specific))


def check():
    y,hi,lo = construct()
    assert mean(turns) == 189 and round(stdev(turns),2) == 82.01
    assert round(100*mean(rates(counts)),1) == 14.4
    def partial(x):
        return dot(unit(x,baseline),unit(y,baseline))
    assert (round(mean(counts),2),round(stdev(counts),2)) == (24.86,9.66)
    assert (round(mean(specific),2),round(stdev(specific),2)) == (2.29,3.41)
    assert round(100*(1-sum(specific)/sum(counts)),1) == 90.8
    assert all(0 < n <= t for n,t in zip(counts,turns,strict=True))
    for v in [hi,lo]:
        assert sorted(v) == specific
        assert all(0 <= k <= n for k,n in zip(v,counts,strict=True))
    assert isclose(partial(counts),.25) and isclose(partial(rates(counts)),.62)
    assert partial(rates(lo)) < 0 < partial(rates(hi))
    print('Synthetic partial correlations, pooled count and proportion, then two specific proportions')
    print(*(round(partial(x),4) for x in [counts,rates(counts),rates(lo),rates(hi)]))


if __name__ == '__main__':
    check()
