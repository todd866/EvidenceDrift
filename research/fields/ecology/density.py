"""Aggregate area, population and occupation summaries. See DENSITY.md."""
from pathlib import Path
import sys
import numpy as np
from locations import locations


def prepare(root):
    t,d = locations(root)
    a = d[d.Var_ID.isin(["B006","B007","B008"])].pivot(
        index="Soc_ID",columns="Var_ID",values="Value").astype(float)
    assert a.shape==(339,3) and (a>0).all().all()
    assert (abs(a.B006/a.B007-a.B008)<=.000051).all()
    t = t.join(a)
    t["density"] = t.B006/t.B007
    t["special"] = t.B034.ne("Absent")
    t["aquatic"] = t.B004.eq("Fishing (aquatic)")
    return t


def rate(g):
    return g.B006.sum()/g.B007.sum()


def spec(g):
    return g.loc[g.special,"B006"].sum()/g.B006.sum()


def describe(t,km):
    a,b = t[t.km<=km],t[t.km>km]
    return [len(a),a.B007.sum()/t.B007.sum(),a.B006.sum()/t.B006.sum(),
            a.density.median()/b.density.median(),rate(a)/rate(b),
            a.special.mean(),b.special.mean(),spec(a),spec(b)]


def paired(t,keys):
    for _,g in t.groupby(keys):
        a,b = g[g.km<=25],g[g.km>25]
        if len(a) and len(b):
            yield [len(a),len(b),rate(a)/rate(b),spec(a)-spec(b)]


def show(row):
    return " ".join(f"{float(x):.5f}" for x in row)


if __name__=="__main__":
    t = prepare(Path(sys.argv[1]))
    print("sample km rows near_rows area_share population_share median_ratio pooled_ratio specialist_near far person_weighted_near far")
    for label,g in [("all",t),("aquatic",t[t.aquatic]),("other",t[~t.aquatic]),("strict",t[t.B005=="Normal"]),
                    ("omitNW",t[~t.region.isin(["Western Canada","Northwestern U.S.A."])])]:
        for km in ((10,25,50,100) if label=="all" else (25,)):
            print(label,km,len(g),show(describe(g,km)))
    for label,g in [("near",t[t.km<=25]),("far",t[t.km>25])]:
        print(label,"population area median pooled specialised population",
              show([g.B006.sum(),g.B007.sum(),g.density.median(),rate(g),g.B006[g.special].sum()]))
    for keys in [["region"],["region","aquatic"]]:
        a,b,r,d = np.array(list(paired(t,keys))).T
        print(keys,"cells near far ratio_above_one median_ratio positive_specialist_gap mean_gap",
              len(a),int(sum(a)),int(sum(b)),int(sum(r>1)),show([np.median(r)]),
              int(sum(d>0)),show([d.mean()]),"ties",int(sum(d==0)))
    changes = [describe(t[t.region!=k],25) for k in sorted(set(t.region))]
    lo,hi = np.min(changes,0),np.max(changes,0)
    print("omit one region, column minima",show(lo))
    print("omit one region, column maxima",show(hi))
    print("omit one region person gap range",show(f(x[7]-x[8] for x in changes) for f in (min,max)))
    print("area required for population majority at pooled or median ratio",
          show(1/(1+x) for x in describe(t,25)[4:2:-1]))
    aq = t[t.aquatic]
    for col in ["B007","B006"]:
        x = aq.drop(aq[col].idxmax())
        print("aquatic omit largest",col,show(describe(x,25)))
    rr = [describe(aq[aq.region!=reg],25)[4] for reg in sorted(set(aq.region))]
    print("aquatic leave one region pooled range",show([min(rr),max(rr)]))
    print("coastal fraction of specialist population weight",show([t.B006[t.special & (t.km<=25)].sum()/t.B006[t.special].sum()]))
    print("coastal specialist group population share of total",show([t.B006[t.special & (t.km<=25)].sum()/t.B006.sum()]))
    print("relative per-person transmission for near specialist groups to match all others",
          show([t.B006.sum()/t.B006[t.special & (t.km<=25)].sum()-1]))
