"""Exploratory post-test comparisons. Metapsy data-depression-psyctr, ODC-By."""
from pathlib import Path
from io import BytesIO
import hashlib,sys
import pandas as pd
import numpy as np

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != "4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d":
    raise ValueError("Changed data version")
d = pd.read_csv(BytesIO(raw),sep=";",decimal=",").rename(columns={".g":"g","condition_arm2":"arm"})
assert d.time.eq("post").all() and d.groupby("study").recruitment.nunique().max()==1
print(len(d),d.study.nunique(),d.year.min(),d.year.max())
rng = np.random.default_rng(273)
def meanboot(v):
    return rng.choice(v,(10000,len(v))).mean(axis=1)
def ci(v):
    return np.round(np.quantile(v,[.025,.975]),4)
# No shared study between arms in this analysis.
s=d.groupby("study").agg(g=("g","mean"),rec=("recruitment","first"),
    low=("rob","min"),arm=("arm","first"),n=("arm","nunique"))
s=s[s.n.eq(1)&s.arm.isin(["wl","cau"])].copy()
s["low"]=s.low.eq(4)
print(s.groupby("arm").g.agg(["size","mean","median"]))
for by in [["rec"],["rec","low"]]:
    for clip in [False,True]:
        num=total=draw=0
        for key,t in s.groupby(by):
            x,y=[t.loc[t.arm.eq(k),"g"].to_numpy() for k in ["wl","cau"]]
            if not clip: print(key,len(x),len(y),round(x.mean()-y.mean(),4) if min(len(x),len(y)) else "-")
            if min(len(x),len(y))<5: continue
            if clip: x,y=[np.clip(v,-2,2) for v in (x,y)]
            num+=len(t)*(x.mean()-y.mean())
            draw+=len(t)*(meanboot(x)-meanboot(y))
            total+=len(t)
        print(by,clip,total,round(num/total,4),ci(draw/total))
# Pair within study and comparator, then average paired gaps per study.
for keys in [["study","arm"],["study","arm","condition_arm1","multi_arm1","multi_arm2"]]:
    pairs=d.groupby(keys+["rating"],dropna=False).g.mean().unstack().dropna()
    gap=(pairs["self-report"]-pairs["clinician"]).groupby(level=0).mean()
    print("self minus clinician",len(pairs),len(gap),gap.mean(),ci(meanboot(gap.to_numpy())))
# An independent check on the meaning of the highest published score.
high=d[d.rob.eq(4)]
print("score four",len(high),high.ba.value_counts().to_dict())
fail=high[(high.sg+high.ac+high.itt)<3]
print("score four despite zero",len(fail),fail.study.nunique())

def paired_control(keys):
    p=d.groupby(["study",*keys,"arm"],dropna=False).g.mean().unstack().dropna(subset=["wl","cau"])
    v=(p.wl-p.cau).groupby(level=0).mean()
    print("comparator pairs",keys,len(p),v.round(6).to_list(),v.mean(),v.drop(v.idxmax()).mean())
    return v

v=paired_control([])
assert np.rint(v.sort_values().to_numpy()*1000).tolist()==[-109,7,51,797]
paired_control(["condition_arm1","multi_arm1","instrument","rating"])
for lim in [False,True]:
    z=d[d.rating.eq("self-report") | d.ba.eq("1")] if lim else d
    p=z.groupby(["study","arm","rating"]).g.mean().unstack().dropna()
    v=(p["self-report"]-p.clinician).groupby(level=0).mean()
    print("clinician ba=1 only",lim,len(v),int((v<0).sum()),v.median(),v.mean(),ci(meanboot(v.to_numpy())))
