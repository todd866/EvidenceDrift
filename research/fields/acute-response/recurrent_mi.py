"""Wan et al., Figs 5C and 6C. Diagnostics on printed rows, not corrected estimates."""
from math import exp, log, sqrt
from itertools import product

mi = dict(Kim=(54,27,96), MIND=(79,69,96), Taylor=(53,32,90),
          Berkman=(90,71,114), Glassman=(70,23,216))
pci = dict(Kim=(58,33,104), MIND=(82,68,98), Berkman=(94,78,114))


def pool(rows):
    w = [(3.92/log(u/l))**2 for h,l,u in rows]
    mu = sum(v*log(h/100) for v,(h,l,u) in zip(w,rows))/sum(w)
    width = 1.96/sqrt(sum(w))
    return exp(mu), exp(mu-width), exp(mu+width), [v/sum(w) for v in w]


def bounds(rows):
    # Each log HR and inverse variance can range independently.
    # Bound the weighted mean by its extrema over the weight box.
    # Bound the SE separately so the envelope is conservative.
    limits = [[(3.92/log((u+d)/(l-d)))**2 for d in (.5,-.5)] for _,l,u in rows]
    weights = list(product(*limits))
    def mean(w, d):
        return sum(v*log((r[0]+d)/100) for v,r in zip(w,rows))/sum(w)
    lo = min(mean(w,-.5) for w in weights)+1.96/sqrt(max(map(sum,weights)))
    hi = max(mean(w,.5) for w in weights)+1.96/sqrt(min(map(sum,weights)))
    return exp(lo),exp(hi)


for outcome, data, drops in [
    ('MI',mi,[(),('Kim',),('Taylor',),('MIND',),('MIND','Taylor'),('MIND','Berkman')]),
    ('PCI',pci,[(),('MIND',)])]:
    for drop in drops:
        rows = [v for k,v in data.items() if k not in drop]
        hr,l,u,w = pool(rows)
        print(outcome,drop,*(round(v,4) for v in (hr,l,u)), 'upper envelope',
              *(round(v,4) for v in bounds(rows)))
        if not drop:
            print('weights', [round(100*v,2) for v in w])
        if drop == ('MIND','Taylor') or (outcome == 'PCI' and drop):
            assert bounds(rows)[0] > 1
        if not drop:
            assert bounds(rows)[1] < 1
