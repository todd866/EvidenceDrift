"""Control-source replay. GSE113740, GPL21263, GSE106817, in that order."""
import gzip,hashlib,sys,re
from pathlib import Path
import numpy as np
from scipy.stats import rankdata

assert hashlib.sha256(Path(sys.argv[2]).read_bytes()).hexdigest()=="7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"
probe={}
for l in Path(sys.argv[2]).read_text().splitlines():
    if l.startswith("MIMAT"):
        mid,_,name=l.split("\t")[:3]
        probe[name.removeprefix("hsa-miR-")]=mid
hcc={"320b":.200683,"6724-5p":1.83536,"6877-5p":.917188,"4448":-.180267,
     "4749-5p":-1.06578,"663a":.81661,"4651":-1.2972,"6885-5p":.400051}
ov={"320a":.581,"665":.691,"3184-5p":-.704,"6717-5p":-.313,"4459":-1.302,
    "6076":.729,"3195":.676,"1275":.716,"3185":.672,"4640-5p":-.384}
wanted={probe[k] for k in list(hcc)+list(ov)}
def auc(pos,neg):
    p,n=len(pos),len(neg)
    return (rankdata(np.r_[pos,neg])[:p].sum()-p*(p+1)/2)/(p*n)
assert hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest()=="0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d"
four=["MIMAT0022259","MIMAT0005582","MIMAT0031000","MIMAT0003326"]
values={}
with gzip.open(sys.argv[1],"rt") as f:
    for l in f:
        k=l.partition("\t")[0].strip('"')
        if k in wanted or k in four:
            values[k]=np.fromstring(l.partition("\t")[2],sep="\t")
        if k.startswith("!Sample"):
            v=l.strip().replace('"','').split("\t")[1:]
            if k=="!Sample_title": label=np.array([x.split(" [")[0] for x in v])
            if k=="!Sample_characteristics_ch1" and "Sex:" in l:
                female=np.array([x in ("Sex: F","Sex: Female") for x in v])
            if k=="!Sample_characteristics_ch1" and any(x.startswith('age: ') for x in v):
                age=np.array([int(x[5:]) if x.startswith('age: ') and x[5:].isdigit() else -1 for x in v])
Z=np.stack([values[k] for k in four],1)*[1,-1,1,1]
def score(w,b):
    return sum(v*values[probe[k]] for k,v in w.items())+b
nc=["Non-cancer "+str(i) for i in range(1,4)]
source=Path(__file__).with_name("serumlinks.py").read_bytes()
assert hashlib.sha256(source).hexdigest()=="5976da67d536ff6de4b6d047fdd4ea6ca36e9e3c9c0b5ce119a36ba16016be72"
exec(source.decode().split("from pathlib import Path")[0])
a,la,_,_,_,ka=read(sys.argv[3],0)
c,_,_,_,_,kc=read(sys.argv[1],2)
assert ka==kc
overlap=match(a,c)
fresh=~np.isin(np.arange(len(c)),[j for i,j in overlap])
assert len(overlap)==328
print("A labels for linked female NC1, by ovarian call",Counter((str(la[i]),bool(score(ov,-9.375)[j]>=0)) for i,j in overlap if female[j] and label[j]==nc[0]))
for g in nc:
    ix=female&(label==g)&fresh
    print("unmatched",g,ix.sum(),(score(ov,-9.375)[ix]>=0).sum())
for name,y in [("Ovarian Cancer",score(ov,-9.375)),("HCC",score(hcc,-17.7924))]:
    for g in [name]+nc:
        ix=female&(label==g)
        assert min(age[ix])>=0
        print(g,ix.sum(),(y[ix]>=0).sum())
    for g in [name,nc[0]]:
        for h in nc:
            if g==h: continue
            p=female&(label==g)
            n=female&(label==h)
            same=age[p,None]==age[n]
            d=y[p,None]-y[n]
            print(g,h,round(float(auc(y[p],y[n])),4),same.sum(),round(float(((d[same]>0)+.5*(d[same]==0)).mean()),4))
for g in ["HCC",nc[0]]:
    for h in nc:
        if g==h:continue
        p=label==g
        n=label==h
        D=Z[p,None]-Z[n]
        assert min(age[p|n])>=0
        matched=(age[p,None]==age[n])&(female[p,None]==female[n])
        for x in [D.reshape(-1,4),D[matched]]:
            assert not (x==0).all(1).any()
            print(g,h,len(x),(x>0).all(1).mean().round(4),(x.sum(1)>0).mean().round(4),(x>0).mean(0).round(4))
