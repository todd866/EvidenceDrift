"""Enumerate feasible remission tables. Percentages are integers in units of 1/scale %."""
from itertools import product
from fractions import Fraction


def counts(n, rate, scale):
    # Include both rounding ties to avoid rejecting a tie-breaking convention.
    return [k for k in range(n+1) if 2*abs(100*scale*k-rate*n) <= n]


def tables(n, rates, scale):
    for s,f,b in product(*(counts(n,r,scale) for r in rates)):
        cells = (b,s-b,f-b,n-s-f+b)
        if min(cells) >= 0:
            yield cells


def audit():
    cn = (617,592,481)
    feasible = [(n,t) for n in range(1,262) for t in tables(n,cn,10)]
    assert feasible == [(206,(99,28,23,56))]
    print('PMID 30147321 common denominator candidates and cells', feasible)
    for n in (208,219,240,241):
        print(n,[counts(n,r,10) for r in cn])
    assert [counts(241,r,10) for r in cn] == [[],[],[116]]
    # Alternative convention: endpoint-specific missingness on a common cohort.
    assert [counts(240,r,10) for r in cn[:2]] == [[148],[142]]
    # PMID 21102344. Guard against assuming the exact reported N is the joint N.
    for population,rates,n in [("MDD",(38,32,23),1419), ("GAD",(30,45,25),1847)]:
        feasible = list(tables(n,rates,1))
        assert feasible
        for label, fn in [('discordant',lambda b,s,f,z: Fraction(s+f,n)),
                          ('symptom only among symptom remitters',lambda b,s,f,z: Fraction(s,b+s))]:
            values = [fn(*t) for t in feasible]
            print(population,n,len(values),label, min(values),max(values),
                  float(min(values)),float(max(values)))


if __name__ == '__main__':
    audit()
