"""Knekt et al. 2016 Table 5 SCL-90-DEP. Aggregate compatibility only."""
from itertools import product
from fractions import Fraction as F

def decode(n, pct):
    bins = [[k for k in range(n+1) if abs(200*k-2*n*p) <= n] for p in pct]
    return [t for t in product(*bins) if sum(t) == n]

# no symptom remission, symptom remission with substantial extra care, without
arms = [(97,49,(37,16,47)), (101,57,(49,19,32)), (128,85,(29,19,52))]
cells = [decode(n,p) for _,n,p in arms]
assert all(len(row) == 1 for row in cells)
counts = [row[0] for row in cells]
assert tuple(map(sum,zip(*counts))) == (71,35,85)
assert (71,35,85) in decode(191,(37,18,45))
for (N,n,_), (fail,extra,alone) in zip(arms,counts):
    print(N, n, (fail,extra,alone))
    for k in (alone, alone+extra):
        print('observed %, full range %',*(round(100*x,2) for x in (k/n,k/N,(k+N-n)/N)))
# Count all possible missing cells per arm, without probabilistic weights.
# x = extra-free symptom successes, y = successes with substantial extra treatment.
def possible(m):
    return [(x,y) for x in range(m+1) for y in range(m-x+1)]
def order(s,l):
    return (s*128>l*97)-(s*128<l*97)
patterns = {(order(23+x,44+u),order(31+x+y,60+u+v))
            for x,y in possible(48) for u,v in possible(43)}
assert patterns == set(product((-1,1), repeat=2))
print('possible signs (solution minus long)', sorted(patterns))
for s,l in [(23+26,44+20),(31+26+4,60+20+4)]:
    print('witness, solution minus long pp',round(100*float(F(s,97)-F(l,128)),3))
