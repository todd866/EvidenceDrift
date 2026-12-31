"""PMID 30043065. Reconstruct rounded counts, not survival-model estimates."""
from math import comb


def unique(n, tenths):
    k, = [i for i in range(n+1) if abs(2000*i-2*n*tenths) <= n]
    return k


def fisher(a, b, n=149, m=151):
    total = a+b
    weights = [comb(n, i)*comb(m, total-i) for i in range(total+1)]
    return sum(w for w in weights if w <= weights[a])/comb(n+m, total)


for name, left, right in [('composite',409,536), ('death',208,245)]:
    a, b = unique(149, left), unique(151, right)
    print(name, a, b, 'crude difference pp', round(100*(a/149-b/151),2),
          'two-sided Fisher', round(fisher(a,b),4))

# PMID 31633746. Agreement, not verified treatment exposure.
assert 4+14+10 == 28 <= 38 <= 494 <= 499
print('agreed per 100 assigned', round(100*28/499,2))
