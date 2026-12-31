"""Approximate digitisation of Figure 1A, paired with Table 1 counts."""
from itertools import permutations
from math import factorial
from statistics import mean, stdev
from fractions import Fraction as Q

# domain, success mentions, teaching y pixel on the embedded 842 x 595 panel
DATA = [("farm",65,279),("weave",53,240),("cook",51,288),("dive",23,296),
        ("build",19,300),("reef",8,330),("medicine",0,292),("pilot",0,347)]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y,strict=True))


def centered(x):
    return [len(x)*v-sum(x) for v in x]


def fit(rows):
    x = centered([r[1] for r in rows])
    y = centered([-r[2] for r in rows])
    cross = dot(x,y)
    slope = cross/dot(x,x)/237
    r2 = cross**2/(dot(x,x)*dot(y,y))
    # perturb each digitised y coordinate independently by at most 1 pixel
    delta = len(x)*sum(map(abs,x))/dot(x,x)/237
    return slope,r2,slope-delta,slope+delta


def reference(rows):
    # For each permutation compare signed covariance with both +/- observed.
    # An L1 bound on each linear contrast covers all ±1 pixel errors.
    x = centered([r[1] for r in rows])
    y = [-r[2] for r in rows]
    assert dot(x,y)>sum(map(abs,x))
    certain = actual = possible = 0
    for p in permutations(x):
        a,b = dot(p,y),dot(x,y)
        d = sum(abs(i-j) for i,j in zip(p,x))
        s = sum(abs(i+j) for i,j in zip(p,x))
        actual += abs(a)>=b
        certain += (a-b>=d or -a-b>=s)
        possible += (a-b>=-d or -a-b>=-s)
    return certain,actual,possible,factorial(len(rows))


def chance(n,p):
    return 1-(1-p)**n, 1-(1-p)**n-n*p*(1-p)**(n-1)


def crew(n):
    return (*[x/2 for x in chance(n,Q(1,4))],*chance(n,Q(1,8)))


if __name__=="__main__":
    counts = [row[1] for row in DATA]
    print("mentions mean SD SD/sqrt(8)",*(f"{x:.4f}" for x in
          (mean(counts),stdev(counts),stdev(counts)/8**.5)))
    print("approximate mean",round(mean((397-y)/237 for _,_,y in DATA),5))
    print("sample slope R2 slope_low slope_high | certain actual possible permutations")
    for label,rows in [("all",DATA),("listed",DATA[:6]),("omit_pilot",DATA[:-1]),
                       ("omit_medicine",DATA[:6]+DATA[-1:])]:
        print(label,*(f"{v:.6f}" for v in fit(rows)),*reference(rows))
    print("trips fixed_one fixed_two fresh_one fresh_two")
    for n in (1,2,4,8,10,11,12,16,24):
        print(n,*(f"{float(x):.5f}" for x in crew(n)))
