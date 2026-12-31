"""Aggregate checks only. The table margins are manual inputs."""
from fractions import Fraction
from itertools import product
from math import comb

# 2014 Tables 3-5. Adults, affected people, observable counts and affected
# elements ordered left radius, right radius, left ulna, right ulna.
GROUPS = [(17, 4, (14,11,12,11), (1,0,3,2)),
          (21, 3, (13,13,15,15), (0,1,0,3))]
# 2015 Table 1, oldest endpoints of reported 95.4% ranges by mound.
OLD = ((279,460), (281,280,284))


def fisher(a, n, b, m):
    k = a+b
    weights = {x: comb(n,x)*comb(m,k-x)
               for x in range(max(0,k-m),min(n,k)+1)}
    denom = comb(n+m,k)
    return (Fraction(sum(w for x,w in weights.items() if x >= a),denom),
            Fraction(sum(w for w in weights.values() if w <= weights[a]),denom))


def pattern_counts(people, affected):
    # Rows are abstract affected slots. Collapsing permutations has no effect on bounds.
    choices = [[v for v in range(1 << people) if v.bit_count() == k] for k in affected]
    for lr,rr,lu,ru in product(*choices):
        if lr | rr | lu | ru == (1 << people)-1:
            yield ((lr & lu).bit_count() + (rr & ru).bit_count(),
                   (lu & ru).bit_count(), (lu | ru).bit_count())


def observed(group):
    # For any feasible affected pattern, fill each element independently with
    # unfractured observations. Nested sets attain the lower bound. Spread
    # observations to cover everyone else for the upper bound.
    n, cases, totals, affected = group
    return max(cases,max(totals)), min(n,cases+sum(t-k for t,k in zip(totals,affected)))


def interaction():
    # Table 8, fixed fractures per site (10,32) and 30 fractured ulnae.
    # Given equal ulna:radius fracture odds ratios, the common odds term cancels.
    return {x: comb(53,x)*comb(51,10-x)*comb(406,30-x)*comb(476,2+x)
            for x in range(11)}


if __name__ == '__main__':
    print("Oldest endpoints by mound, cal BP", OLD)
    for drop in (False, True):
        ages = sorted(sum(OLD,()))
        if drop:
            ages.pop()
        print("dates, oldest endpoint, nominal gap to 700 BP", len(ages),max(ages),700-max(ages))
    print("same-side double involvement, bilateral ulnae, people with affected ulnae")
    for group in GROUPS:
        print(group[0], "adults", observed(group), "observable",
              sorted(set(pattern_counts(group[1],group[3]))))
    print("people with observed forearm fractures among observable adults",
          *[f"{7/sum(observed(g)[i] for g in GROUPS):.2%}" for i in (1,0)])
    for args in [(8,53,2,51),(2,9,1,14),(4,17,3,21)]:
        print(args, "Fisher upper and probability-ordered two-sided",
              *[f"{float(x):.6f}" for x in fisher(*args)])
    print("forearm prevalence ratio", (10/104)/(32/882))
    print("ulna versus radius odds ratios", (8*49)/(45*2), (22*466)/(384*10))
    w = interaction()
    print("interaction upper and probability-ordered two-sided",
          sum(w[x] for x in w if x>=8)/sum(w.values()),
          sum(v for v in w.values() if v<=w[8])/sum(w.values()))
