"""Wan 2025 Fig 3B. DerSimonian-Laird diagnostic using displayed ratios."""
from math import exp, log, sqrt

# Name, estimate, lower and upper limits, printed weight (%).
rows = [
    ('Fehr',1.67,1.17,2.40,18.70),
    ('Kim',.82,.51,1.33,15.71),
    ('Smolderen',1.75,.83,3.72,10.28),
    ('Zuidersma',.74,.41,1.33,13.26),
    ('Taylor',.59,.37,.96,15.77),
    ('Berkman',.98,.79,1.21,22.20),
    ('Glassman',.39,.08,1.39,4.06),
]


def pool(data, align=False):
    x = [log(h)*(-1 if align and name == 'Smolderen' else 1)
         for name,h,_,_,_ in data]
    w = [(3.92/log(u/l))**2 for _,_,l,u,_ in data]

    def mean(weights):
        return sum(a*b for a,b in zip(weights,x))/sum(weights)

    fixed = mean(w)
    q = sum(a*(b-fixed)**2 for a,b in zip(w,x))
    df = len(data)-1
    tau2 = max(0,(q-df)/(sum(w)-sum(a*a for a in w)/sum(w)))
    v = [1/(1/a+tau2) for a in w]
    mu = mean(v)
    ci = tuple(round(exp(mu+z/sqrt(sum(v))),3) for z in (0,-1.96,1.96))
    print(ci, 'Q',round(q,5),'I2 percent',round(100*max(0,1-df/q),1))
    if df == 6:
        # Exact chi-square survival function for six degrees of freedom.
        p = exp(-q/2)*(1+q/2+q*q/8)
        print('heterogeneity p',round(p,6))
        if not align:
            assert round(p,3) == .006
            assert [round(100*a/sum(v),2) for a in v] == [r[-1] for r in data]
    return ci


assert pool(rows) == (.957,.699,1.311)
assert pool(rows,True) == (.854,.626,1.167)
print('omit registry with reverse coding')
pool([r for r in rows if r[0] != 'Smolderen'])
print('omit observational exposure analysis, keep strategy, align')
pool([r for r in rows if r[0] != 'Taylor'], True)
