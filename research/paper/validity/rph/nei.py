"""Infer compatible activation counts from PMC11086287, Tables 1, 3, 4 and Appendix 3."""
from itertools import product
from typing import NamedTuple

from capacity import interval


class Matrix(NamedTuple):
    tp: int
    fp: int
    fn: int
    tn: int

    @property
    def events(self):
        return self.tp+self.fn

    @property
    def calls(self):
        return self.tp+self.fp

    def errors(self):
        return ((self.fn,self.fn+self.tn), (self.fp,self.calls))

    def cost(self, weight=4):
        return weight*self.fn+self.fp


def pooled(*matrices):
    return Matrix(*map(sum,zip(*matrices)))


# n, undertriage, overtriage, sensitivity, specificity (tenths of one percent)
STRATA = {
    "overall":(2476,91,537,830,637),
    "blunt":(1961,88,579,733,732),
    "penetrating":(515,312,477,981,44),
    "younger":(1893,95,541,866,556),
    "older":(583,84,504,635,860),
    "white":(1252,98,545,746,725),
    "black":(763,77,539,936,410),
    "other":(422,114,535,852,539),
}

# Total, then (UT, OT, UT lower/upper, OT lower/upper). Last row is Table 4.
DATA=[
('all',2476,(131,504,114,149,472,536),(91,537,76,109,509,565)),
('WI',1748,(178,524,153,205,488,559),(116,541,93,143,509,572)),
('KS',254,(71,0,41,112,0,123),(81,574,46,130,448,693)),
('KY',269,(51,463,26,90,326,624),(54,391,28,92,251,546)),
('FL',82,(83,587,18,225,432,730),(42,412,5,143,246,593)),
('OH',223,(80,459,43,133,331,592),(62,591,27,118,485,692)),
('univ',2476,(130,488,113,148,456,521))]

def candidates(n, row, events=None):
    u,o = row[:2]
    for calls in range(1,n):
        for fp in interval(calls,o):
            tp = calls-fp
            for fn in interval(n-calls,u):
                m = Matrix(tp,fp,fn,n-calls-fn)
                if events is None or m.events == events:
                    yield m


def compatible(key):
    n,u,o,se,sp = STRATA[key]
    return [m for m in candidates(n,(u,o)) if m.tp in interval(m.events,se)
            and m.tn in interval(n-m.events,sp)]


def joint():
    by_mechanism = {pooled(a,b) for a,b in product(compatible("blunt"),compatible("penetrating"))}
    by_age = {pooled(a,b) for a,b in product(compatible("younger"),compatible("older"))}
    [one] = by_mechanism & by_age & set(compatible("overall"))
    return one


def fitted_ci(m, row):
    """Sensitivity check only. Assume exact equal-tail binomial intervals."""
    from scipy.stats import binomtest
    out = []
    for (k,n),limits in zip(m.errors(),(row[2:4],row[4:6])):
        ci = binomtest(k,n).proportion_ci(method="exact")
        out.extend(abs(v*1000-bound)<=.50000001 for v,bound in zip(ci,limits))
    return tuple(out)


def site_pairs(n, before, after):
    """Same unknown event total for both policies at each site."""
    from collections import defaultdict
    base = defaultdict(list)
    for m in candidates(n,before):
        base[m.events].append(m)
    for alt in candidates(n,after):
        for usual in base[alt.events]:
            yield usual,alt


def reconstructions():
    # Sensitivity scenario with the four smaller sites retained as printed.
    # Compute the largest site by subtraction, never assume it was a typo.
    n = DATA[0][1]
    optimum = joint()
    for small in product(*(site_pairs(*r[1:]) for r in DATA[2:6])):
        usual,alt = (pooled(*g) for g in zip(*small))
        if alt.events >= optimum.events:
            continue
        largest = Matrix(*(a-b for a,b in zip(optimum,alt)))
        if min(largest)<0:
            continue
        good = lambda m,r: all(k in interval(d,v) for (k,d),v in zip(m.errors(),r))
        if not good(largest,DATA[1][3]):
            continue
        for base in candidates(n,DATA[0][2],optimum.events):
            old = Matrix(*(a-b for a,b in zip(base,usual)))
            if min(old)>=0 and good(old,DATA[1][2]):
                yield ((old,largest),*small)


if __name__=="__main__":
    target = joint()
    print("site-tuned",target)
    for k in STRATA:
        print(k, compatible(k))
    for site,n,row,*rest in (DATA[0],DATA[-1]):
        print(site,list(candidates(n,row,target.events)))
    for solution in reconstructions():
        print(solution)
