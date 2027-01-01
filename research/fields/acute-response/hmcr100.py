"""Manual forest plot rows in duloxetine-first order. See HMCR100.md for sources."""
from math import exp, log, sqrt
from scipy.stats import norm, t

# Khan, Nierenberg, Wade: events / total in each arm.
side = [(17,138,3,140), (20,273,14,274), (26,151,13,144)]
early = [(17,138,3,140), (20,273,14,174), (26,151,13,144)]
rem09 = [(90,138,80,140), (176,273,189,274), (99,151,85,144)]
rem12 = [(94,138,84,140), (172,273,186,274), (89,151,75,144)]


def pool(rows):
    # RevMan-style MH centering of Q, DL tau^2, inverse-variance random effects.
    cells = [(a,n-a,c,m-c) for a,n,c,m in rows]
    ys = [log(a*d/(b*c)) for a,b,c,d in cells]
    w = [1/(1/a+1/b+1/c+1/d) for a,b,c,d in cells]
    mh = log(sum(a*d/(a+b+c+d) for a,b,c,d in cells) /
             sum(b*c/(a+b+c+d) for a,b,c,d in cells))
    q = sum(v*(y-mh)**2 for v,y in zip(w,ys))
    df = len(rows)-1
    tau = max(0,(q-df)/(sum(w)-sum(v*v for v in w)/sum(w)))
    weights = [1/(1/v+tau) for v in w]
    mu = sum(v*y for v,y in zip(weights,ys))/sum(weights)
    se = 1/sqrt(sum(weights))
    h = sqrt(sum(v*(y-mu)**2 for v,y in zip(weights,ys))/df)
    def interval(width):
        return tuple(exp(mu+z*width*se) for z in (0,-1,1))
    return interval(1.96), 2*norm.sf(abs(mu)/se), interval(t.ppf(.975,df)*max(1,h)), q


def flip(rows):
    return [(c,m,a,n) for a,n,c,m in rows]


for label, rows, expected in [
    ("withdrawal 2009",flip(early),(.49,.18,1.29)),
    ("withdrawal 2012",side,(2.31,1.15,4.65)),
    ("remission failure 2009",flip(rem09),(.90,.62,1.29)),
    ("remission failure 2012",rem12,(1.11,.76,1.62))]:
    ci,p,guard,q = pool(rows)
    print(label,ci,p,guard,q)
    assert tuple(round(x,2) for x in ci)==expected
    reverse = pool(flip(rows))[0]
    assert max(abs(a*b-1) for a,b in zip(ci,(reverse[0],reverse[2],reverse[1])))<1e-8

print("corrected in 2009 orientation",pool(flip(side)))
assert sum(n+m for _,n,_,m in early)==1020
assert sum(n+m for _,n,_,m in side)==1120
for i in range(3):
    print("omit",i,pool(side[:i]+side[i+1:])[0])
print("risk differences", [a/n-c/m for a,n,c,m in side])
