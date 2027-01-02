"""Two published serum equations on the same samples. Aggregate output only."""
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
def replay(path):
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()=="0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d"
    values={}
    with gzip.open(path,"rt") as f:
        for l in f:
            k=l.partition("\t")[0].strip('"')
            if k in wanted:
                values[k]=np.fromstring(l.partition("\t")[2],sep="\t")
            if k=="!Sample_title":
                titles=l.strip().replace('"','').split("\t")[1:]
                labels=np.array([re.sub(r"Non-cancer \d+","Non-cancer",t.split(" [")[0])
                                 if " [" in t else "extra" for t in titles])
            if k=="!Sample_characteristics_ch1" and "Sex:" in l:
                female=np.array([s.split(": ")[1] in ("Female","F") for s in l.strip().replace('"','').split("\t")[1:]])
    assert len(values)==18
    def index(w,intercept):
        return sum(v*values[probe[k]] for k,v in w.items())+intercept
    liver=index(hcc,-17.7924)
    ovarian=index(ov,-9.375)
    print("label, total, female, liver+, ovarian+, both+, medians")
    for g in sorted(set(labels)):
        ix=labels==g
        print(g,ix.sum(),female[ix].sum(),(liver[ix]>=0).sum(),(ovarian[ix]>=0).sum(),
              ((liver[ix]>=0)&(ovarian[ix]>=0)).sum(),np.median(liver[ix]).round(3),np.median(ovarian[ix]).round(3))
    risk=np.isin(labels,["Chronic hepatitis","Liver Cirrhosis"])
    assert all(re.fullmatch(r"X[AB]\d+",s) for s in titles if " [" not in s)
    general=np.isin(labels,["Non-cancer","Non-cancer control","extra"])
    cases=np.isin(labels,["HCC","Hepatocellular Carcinoma"])
    ovar=labels=="Ovarian Cancer"
    other=np.isin(labels,[g for g in set(labels) if (labels==g).sum()==25])
    assert (cases.sum(),risk.sum(),general.sum(),other.sum())==(345,139,1033,300)
    assert np.isfinite(liver).all() and np.isfinite(ovarian).all()
    code=2*(liver>=0).astype(int)+(ovarian>=0).astype(int)
    def counts(mask):
        return np.bincount(code[mask],minlength=4)
    for name,mask in [("noncancer",general),("risk",risk),("liver",cases),
                      ("other",other),("women other nonovarian",female&other&~ovar)]:
        print(name,counts(mask))
    for target in (cases,ovar):
        for score in (liver,ovarian):
            print("auc",*[round(auc(score[target],score[z]),4) for z in (general,risk,other&~target)])
    for i,(pos,neg,z) in enumerate([(cases,other,liver),(cases&female,other&female,liver),
            (ovar,female&((other&~ovar)|cases),ovarian),(cases&female,ovar,liver)]):
        p,n=counts(pos),counts(neg)
        # Best possible ordering of the four codes on these same data.
        twice=sum(int(p[j]*n[j]) for j in range(4))
        for j in range(4):
            for k in range(j):
                twice+=2*max(int(p[j]*n[k]),int(p[k]*n[j]))
        same=p@n
        print("contrast",i,p,n,"shared pairs",same,"of",p.sum()*n.sum(),
              "best code",twice/(2*p.sum()*n.sum()),"continuous",auc(z[pos],z[neg]),
              "among ++",auc(z[pos&(code==3)],z[neg&(code==3)]))
        if i==3:
            print("female ovarian score reversed",auc(ovarian[neg],ovarian[pos]),
                  auc(ovarian[neg&(code==3)],ovarian[pos&(code==3)]))
replay(sys.argv[1])
