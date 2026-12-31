"""Within-comparison instrument sensitivity. Metapsy, ODC-By, same snapshot as control.py."""
import hashlib, sys
from io import BytesIO
from pathlib import Path
from statistics import NormalDist
import pandas as pd

raw = Path(sys.argv[1]).read_bytes()
if hashlib.sha256(raw).hexdigest() != "4695dcf3fb9e8852411ac53aedf592d697743b9bc081569abbe59eefd587d98d":
    raise ValueError("Check release")
d=pd.read_csv(BytesIO(raw),sep=";",decimal=",")
assert d.time.eq("post").all()
d=d[d.outcome_type.eq("msd")].copy()
d["z"]=d[".g"]/d[".g_se"]
keys=["study","condition_arm1","condition_arm2","multi_arm1","multi_arm2",
      "time_weeks","n_arm1","n_arm2"]
assert d[".g_se"].gt(0).all()
print("rows",len(d),"missing timing or Ns",d[keys[-3:]].isna().any(axis=1).sum())
d=d.dropna(subset=keys[-3:])
crit=NormalDist().inv_cdf(.975)

def audit(label,cols):
    records=[]
    for _,g in d.groupby(cols,dropna=False):
        k=len(g)
        if k<2 or g.instrument.nunique()!=k:
            continue
        z=g.z
        records.append(dict(study=g.study.iloc[0],k=k,allpos=int(z.min()>crit),
            anypos=int(z.max()>crit),frac=(z>crit).mean(),
            mixed=int(z.min()<=crit<z.max()),
            strong=int(z.min()<=crit and z.max()>NormalDist().inv_cdf(1-.025/k)),
            reverse=int(z.min() < -crit and z.max()>crit),
            gmax=g[".g"].max(),gmin=g[".g"].min()))
        if label=="main" and g.study.iloc[0]=="Baumeister, 2021":
            print(g[["instrument","n_arm1","n_arm2","time_weeks","z"]].to_string(index=False))
    t=pd.DataFrame(records)
    for sub in [t,t[t.k.eq(2)]]:
        s=sub.groupby("study").mean()
        print(label,len(sub),len(s),sub[["allpos","anypos","mixed","strong","reverse"]].sum().to_dict(),
              "studies any mixed",int(s.mixed.gt(0).sum()),"any strong",int(s.strong.gt(0).sum()))
        print(s[["allpos","frac","anypos","gmin","gmax"]].mean().round(5).to_dict())
audit("main",keys)
audit("same rater type",keys+["rating"])

# Hypothetical visibility model. Select one instrument per cell with relative
# weights w for estimates above the cutoff and 1 for the rest.
from fractions import Fraction as F
from collections import defaultdict
for w in (1,2,5,10):
    studies=defaultdict(list)
    for _,g in d.groupby(keys,dropna=False):
        k=len(g)
        if k<2 or g.instrument.nunique()!=k:
            continue
        m=int(g.z.gt(crit).sum())
        studies[g.study.iloc[0]].append(F(w*m,w*m+k-m))
    rate=sum(sum(v)/len(v) for v in studies.values())/len(studies)
    print("weight, exact expected fraction",w,rate,float(rate))
