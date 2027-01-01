"""Malmberg Figure 1, supplement S4/S5. Each tuple gives OR and upper 95% limit."""
from math import exp, log, sqrt
from itertools import product

UK = [(0.66, .89), (.96, 1.51)]
DK = [(.92, 1.03), (.85, 1.02)]
SE = [(.97, 1.25), (1.07, 1.40), (.99, 1.36), (.72, 1.10)]
SE_ANY = [(.96, 1.14)]
UK_ALT = [(.59, .81), UK[1]]
DK_ALT = [(.95, 1.06), (.89, 1.06)]


def pool(rows, rho=0):
    y = [log(x) for x,h in rows]
    v = [(log(h/x)/1.96)**2 for x,h in rows]

    def fit(t):
        w = [1/(s+t) for s in v]
        m = sum(a*b for a,b in zip(w,y))/sum(w)
        q = sum(a*(b-m)**2 for a,b in zip(w,y))
        loss = log(sum(w))-sum(map(log,w))+q
        return loss, w, m

    # Numerical REML profile on a grid followed by local refinement.
    k = min(range(1001), key=lambda i: fit(i/1000)[0])
    assert k < 1000
    lo, hi = max(0,(k-1)/1000), (k+1)/1000
    for _ in range(65):
        a,b = (2*lo+hi)/3, (lo+2*hi)/3
        if fit(a)[0] < fit(b)[0]:
            hi = b
        else:
            lo = a
    t = min([0, (lo+hi)/2], key=lambda x: fit(x)[0])
    _,w,m = fit(t)
    # Variance stress only. Keep fitted weights and heterogeneity fixed.
    # Adjacent pairs are UK, DK, then Swedish high and low grade.
    cov = sum(w[i]*w[i+1]*sqrt(v[i]*v[i+1]) for i in range(0,len(v)-1,2))
    se = sqrt(sum(w)+2*rho*cov)/sum(w)
    return tuple(round(x,5) for x in (exp(m),exp(m-1.96*se),exp(m+1.96*se),t))


if __name__ == '__main__':
    assert 83+73-126 == 30 and 52+27-68 == 11
    assert 426+344+263+183-1000 == 216
    assert 73+719 == 792 and 344+3616 == 3960
    primary = pool(UK+DK+SE)
    assert tuple(round(x,2) for x in primary) == (.90,.83,.97,0)
    for u,d,s in product((UK, UK_ALT), (DK, DK_ALT), (SE, SE_ANY)):
        print('UKalt', u == UK_ALT, 'DKalt', d == DK_ALT, 'SEany', s == SE_ANY,
              pool(u+d+s), 'rho=.25', pool(u+d+s,.25))
    for name,rows in [('no UK',DK+SE),('no DK',UK+SE),('no SE',UK+DK)]:
        print(name, pool(rows))
