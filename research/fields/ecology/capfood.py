"""Partial identification from Wheeler 2009, Table 1, Figure 1 and Results."""
from fractions import Fraction as F
from itertools import product

# Follows in four banana quantity bands, grouped by the figure's platform pairs.
FOLLOWS = ((12,58,77,0), (5,58,117,60), (0,13,66,33))
CALLS = (14,9,2)
OUTCOMES = (4,3,3,15)  # gained entry, continued feeding, blocked, no escape


def allocations(n, caps):
    if len(caps) == 1:
        if 0 <= n <= caps[0]:
            yield (n,)
        return
    for x in range(max(0, n-sum(caps[1:])), min(n,caps[0])+1):
        for rest in allocations(n-x, caps[1:]):
            yield (x, *rest)


def outcomes():
    for first in allocations(CALLS[0], OUTCOMES):
        left = tuple(x-y for x,y in zip(OUTCOMES, first))
        for middle in allocations(CALLS[1], left):
            yield first, middle, tuple(x-y for x,y in zip(left, middle))


def standard(row, group):
    # Pool the common quantity bands across the two extreme platform groups.
    weights = [F(FOLLOWS[0][j]+FOLLOWS[2][j],214) for j in (1,2)]
    return sum(w*F(row[j], FOLLOWS[group][j]) for w,j in zip(weights,(1,2)))


def differences():
    for a,b in product(allocations(14,FOLLOWS[0]), allocations(2,FOLLOWS[2])):
        yield standard(a,0)-standard(b,2), a, b


def main():
    for i,(row,n) in enumerate(zip(FOLLOWS,CALLS)):
        print(2*i+1,2*i+2,n,sum(row),f'{100*n/sum(row):.3f}%')
    possible = list(outcomes())
    print('outcome tables',len(possible))
    for k in (3,1,2):
        counts = sorted({sum(t[0][:k]) for t in possible})
        total = sum(OUTCOMES[:k])
        print('outcome',total,'range',min(counts),max(counts),
              'first higher per follow',min(x for x in counts if x*352>(total-x)*147),
              'first higher per call',min(x for x in counts if x*11>(total-x)*14))
    pairs = list(differences())
    print('quantity allocations',len(pairs))
    for extreme in (min,max):
        d,a,b = extreme(pairs)
        print(f'{float(100*d):.4f} points',a,b)
    print('fewest calls in smallest band for reversal',
          min(a[0] for d,a,b in pairs if d<0))
    for cap in (0,3,5,6):
        d,a,b = min(t for t in pairs if t[1][0]<=cap)
        print("cap",cap,f"{float(d*100):.4f} points",a,b)


if __name__ == '__main__':
    main()
