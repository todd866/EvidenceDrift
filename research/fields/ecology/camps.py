"""Aggregate settlement and specialisation comparisons. See CAMPS.md."""
from fractions import Fraction as Q
from pathlib import Path
from statistics import median
import sys
import pandas as pd
from locations import locations


def bounds(values):
    seen = [x for x in values if pd.notna(x)]
    missing = len(values)-len(seen)
    return (len(seen),median(seen),median(seen+[0]*missing),
            median(seen+[float("inf")]*missing))


def prepare(root):
    t,d = locations(root)
    for k in ("B006","B010","B011","B012"):
        s = d[d.Var_ID==k].set_index("Soc_ID").Value.astype(float)
        t[k] = s.groupby(level=0).median()
        if k=="B011":
            t["lo"] = s.groupby(level=0).min()
            t["hi"] = s.groupby(level=0).max()
    t["near"] = t.km<=25
    t["spec"] = t.B034.ne("Absent")
    t["aq"] = t.B004.eq("Fishing (aquatic)")
    t["one"] = 1
    assert set(t.B009)=={"Mobile","Sedentary"} and (t.B006>0).all()
    return t


def partition(t,keys,w):
    # Symmetric two-part difference, in proportions.
    totals = t.groupby("near")[w].sum()
    shares = []
    for _,g in t.groupby(keys):
        n = g.groupby("near")[w].sum()
        if len(n)!=2:
            raise ValueError("Empty stratum")
        rate = g[g.spec].groupby("near")[w].sum().reindex(n.index,fill_value=0)/n
        shares.append((n/totals,rate))
    mix = sum((a[True]-a[False])*b.mean() for a,b in shares)
    within = sum((b[True]-b[False])*a.mean() for a,b in shares)
    actual = t[t.spec].groupby("near")[w].sum()/totals
    assert abs(mix+within-(actual[True]-actual[False]))<1e-10
    return mix,within


def contacts(peers,repeat,p):
    assert 0<=repeat<=peers and 0<=p<=1
    return 1-(1-p)**(2*peers-repeat),1-(1-p)**repeat


def links(n,inside,outside,within,between):
    assert within+between==n*(n-1)//2 and inside<=within and outside<=between
    return (Q(inside,within),Q(outside,between),Q(2*inside,n),
            Q(2*outside,n),Q(2*(inside+outside),n))


def show(xs):
    return " ".join(f"{float(x):.4f}" for x in xs)


if __name__=="__main__":
    t = prepare(Path(sys.argv[1]))
    print("near mobility n spec spec_pop_share | for B010 B011 B012: observed median lower upper")
    for (near,mob),g in t.groupby(["near","B009"]):
        print(near,mob,len(g),int(g.spec.sum()),show([g.B006[g.spec].sum()/g.B006.sum()]),
              *(show(bounds(g[k])) for k in ("B010","B011","B012")))
    print("mobile B011 near n lowest highest median including subcase choice")
    for km in (10,25,50,100):
        m = t[t.B009=="Mobile"]
        for near,g in m.groupby(m.km<=km):
            print(km,near,len(g),bounds(g.lo)[2],bounds(g.hi)[3])
    print("near mobility aquatic count spec")
    for key,g in t.groupby(["near","B009","aq"]):
        print(*key,len(g),int(g.spec.sum()))
    print("sample weighting strata composition within (percentage points)")
    for name,g in [("all",t),("strict",t[t.B005=="Normal"]),
                   ("omitNW",t[~t.region.isin(["Western Canada","Northwestern U.S.A."])])]:
        for w in ("one","B006"):
            for keys in (["B009"],["aq"],["B009","aq"]):
                print(name,w,"+".join(keys),show(100*x for x in partition(g,keys,w)))
    print("two visits peers returners at_least_once same_teacher_twice")
    for n,r in [(34,0),(34,17),(34,34),(79,17),(79,79)]:
        print(n,r,show(contacts(n,r,Q(1,50))))
    print("network fraction_inside outside degree_inside outside total")
    for label,counts in [("forest",(53,181,296,309,1069)),("coast",(37,257,201,304,362))]:
        print(label,show(links(*counts)))
