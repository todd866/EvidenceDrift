"""Aggregate compatibility check for Arnison et al. Table 4. No individual records."""
from fractions import Fraction as F
from math import erfc, exp, log, sqrt

SETS, ACTIVE, CONTROLS = 97, 14, 35
EVENTS = ACTIVE + CONTROLS


def histograms():
    # n[k] counts sets with k premature births. Each mixed set can put
    # either zero or one of its events in the exposed position.
    for e in range(EVENTS//5+1):
        for d in range((EVENTS-5*e)//4+1):
            for c in range((EVENTS-5*e-4*d)//3+1):
                left = EVENTS-5*e-4*d-3*c
                for b in range(left//2+1):
                    a = left-2*b
                    z = SETS-a-b-c-d-e
                    if z >= 0 and e <= ACTIVE <= a+b+c+d+e:
                        yield (z, a, b, c, d, e)


def prob(k, r):
    return k*r/(5-k+k*r)


def score(n, r):
    return ACTIVE-sum(v*prob(k, r) for k, v in enumerate(n))


def check(n):
    low, high = 2.325, 2.335
    for _ in range(50):
        r = (low+high)/2
        if score(n, r) > 0:
            low = r
        else:
            high = r
    beta = log(r)
    info = sum(v*prob(k, r)*(1-prob(k, r)) for k,v in enumerate(n))
    null_info = sum(v*k*(5-k)/25 for k,v in enumerate(n))
    lr = 2*(ACTIVE*beta-sum(v*log((5-k+k*r)/5) for k,v in enumerate(n)))
    return (r, exp(beta-1.96/sqrt(info)), exp(beta+1.96/sqrt(info)),
            erfc(beta*sqrt(info/2)), erfc(score(n, 1)/sqrt(2*null_info)), erfc(sqrt(lr/2)))


if __name__ == '__main__':
    all_sets = list(histograms())
    assert len(set(all_sets)) == len(all_sets)
    fits = [n for n in all_sets if score(n, F('2.325')) >= 0 and score(n, F('2.335')) <= 0]
    print('feasible, rounding-compatible', len(all_sets), len(fits))
    for label, values in zip(('OR', 'lower', 'upper', 'Wald p', 'score p', 'LR p'),
                             zip(*(check(n) for n in fits))):
        print(label, min(values), max(values))
    print('example', fits[0], check(fits[0]))
    for controls, size in [(35, 388), (10, 92)]:
        print('crude OR, risk difference', (14/83)/(controls/(size-controls)), 14/97-controls/size)
    # Independent feasibility check. For each possible event histogram, the
    # number of controls in a set is k minus its exposed event indicator.
    assert all(sum(n) == SETS and sum(k*v for k,v in enumerate(n)) == EVENTS
               and n[5] <= ACTIVE <= SETS-n[0] for n in all_sets)
    assert (len(all_sets), len(fits)) == (3410, 15)
    results = [check(n) for n in fits]
    assert min(x[3] for x in results) < .05 < max(x[3] for x in results)
    assert all(x[1] < 1.145 and x[2] > 4.735 and min(x[3:]) > .0085 for x in results)
    # Positive control: equal-sized sets, at most one birth event per set.
    # With 14 exposed events and 35 controls, the exact MLE is 4*14/35.
    assert score((48,49,0,0,0,0), F(56,35)) == 0
    for n in (min(fits, key=lambda n: check(n)[3]), max(fits, key=lambda n: check(n)[3])):
        print('Wald witness', n, check(n))
