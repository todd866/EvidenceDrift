"""Check processed serum profiles across three public GEO series. Print only counts."""
import gzip,sys,hashlib
from collections import Counter
import numpy as np
from scipy.spatial import cKDTree

hashes = ["58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2",
          "c88fec98d3fd64cb0c8f4981be42c864c282354ee5a9f8a05b9214f7306be2b1",
          "0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d"]
def read(path,index):
    with open(path,"rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==hashes[index]
    rows={}
    sex=None
    with gzip.open(path,"rt") as f:
        for l in f:
            key=l.split("\t",1)[0].strip('"')
            if key.startswith("MIMAT"):
                rows[key]=np.fromstring(l.split("\t",1)[1],sep="\t")
                continue
            if key not in ("!Sample_title","!Sample_geo_accession","!Sample_description",
                           "!Sample_characteristics_ch1","ID_REF"):
                continue
            vs=l.strip().replace('"','').split("\t")[1:]
            if key=="!Sample_title":
                title=vs
                codes=[v.split()[-1].strip("[]") for v in vs]
            if key=="!Sample_geo_accession":
                ids=vs
            if key=="ID_REF":
                assert ids==vs and len(ids)==len(set(ids))
            if key=="!Sample_description" and "Ovarian Cancer" in l:
                label=vs
            if key=="!Sample_characteristics_ch1" and "disease status:" in l:
                label=[x.split(": ")[-1] for x in vs]
            if key=="!Sample_characteristics_ch1" and "Sex:" in l:
                sex=[x.split(": ")[-1] for x in vs]
    if index==2:
        label=[x.split(" [")[0] if " [" in x else "Other" for x in title]
        label=[s if s=="Ovarian Cancer" else "other" for s in label]
    X=np.array([rows[r] for r in sorted(rows)]).T.copy()
    assert X.shape==(len(ids),2565) and np.isfinite(X).all()
    return X,np.array(label),codes,ids,np.array(sex),sorted(rows)

def match(a,b):
    # Any pair with <=25 exceptions must agree throughout at least one of
    # these 26 disjoint four-coordinate blocks. Verify candidates on all probes.
    tol=.000501
    candidates=set()
    for k in range(26):
        idx=np.arange(4)*600+21*k
        hits=cKDTree(a[:,idx]).query_ball_tree(cKDTree(b[:,idx]),tol,p=np.inf)
        candidates.update((i,j) for i,js in enumerate(hits) for j in js)
    m={}
    for i,j in sorted(candidates):
        d=np.count_nonzero(abs(a[i]-b[j])>tol)
        if d<=25:
            m[i,j]=int(d)
    assert len(m)==len(set(i for i,j in m))==len(set(j for i,j in m))
    return m
from pathlib import Path
import xml.etree.ElementTree as ET
from scipy.stats import rankdata

a,la,ca,ia,_,ka=read(sys.argv[1],0)
b,lb,cb,ib,sb,kb=read(sys.argv[2],1)
c,lc,cc,ic,sc,kc=read(sys.argv[3],2)
assert ka==kb==kc and not (set(ia)&(set(ib)|set(ic)))
print("B/C shared GSMs",len(set(ib)&set(ic)),len({s for s,t in zip(ib,lb) if t=='Ovarian Cancer'}&{s for s,t in zip(ic,lc) if t=='Ovarian Cancer'}))
assert (a.shape[0],b.shape[0],c.shape[0])==(4046,972,1817)
mb=match(a,b)
mc=match(a,c)
for dic,labels in [(mb,lb),(mc,lc)]:
    print("matched",len(dic),Counter(dic.values()))
    for cutoff in (0,25):
        print("ovarian",cutoff,Counter(str(la[i]) for (i,j),d in dic.items()
                                         if d<=cutoff and labels[j]=="Ovarian Cancer"))
assert all(ca[i]==cb[j] for i,j in mb)
assert len(set(ca)&set(cb))==len(mb)
for limit in (0,25):
    print("female reference",limit,sum(d<=limit and la[i]=="non-Cancer" and
          lb[j]=="Non-cancer control" and sb[j]=="Female" for (i,j),d in mb.items()))
print("shared ovarian matches between both external series",
      len({i for i,j in mb if lb[j]=="Ovarian Cancer"} & {i for i,j in mc if lc[j]=="Ovarian Cancer"}))

xml=Path(sys.argv[4]).read_bytes()
assert hashlib.sha256(xml).hexdigest()=="700c28549f45b99b96b3ef07ae8b154bedd5b5e9c9316fd658b7ccf8f1346c80"
tables=ET.fromstring(xml)
probes={}
assert hashlib.sha256(Path(sys.argv[5]).read_bytes()).hexdigest()=="7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"
for line in Path(sys.argv[5]).read_text().splitlines():
    if line.startswith("MIMAT"):
        acc,_,name=line.split("\t")[:3]
        probes[name.removeprefix("hsa-")]=ka.index(acc)
def vote(matrix,table):
    rows=tables.find(".//table-wrap[@id='"+table+"']").findall(".//tr")[1:]
    pairs=[[probes["".join(y.itertext()).strip()] for y in row[:2]] for row in rows]
    assert len(pairs)==(13 if table=="T2" else 17)
    return sum((matrix[:,i]<matrix[:,j]).astype(int) for i,j in pairs)

def stats(s,y,z,cut):
    p,n=sum(y),sum(z)
    assert not np.any(y&z) and p*n>0
    ranks=rankdata(s[y|z])
    u=ranks[y[y|z]].sum()-p*(p+1)/2
    print("pos,neg,tp,tn,auc",int(p),int(n),int(sum(s[y]>=cut)),int(sum(s[z]<cut)),round(u/(p*n),5))
o=la=="Ovarian Cancer"
r=la=="non-Cancer"
others=~np.isin(la,["Ovarian Cancer","non-Cancer","OV_others","Benign Ovarian Disease","Borderline Ovarian Tumor"])
ov=lb=="Ovarian Cancer"
ref=lb=="Non-cancer control"
other=~(ov|ref|(lb=="Bladder Cancer"))
assert (sum(others),sum(other))==(859,440)
for table,cut,negative,target in (("T2",7,r,ref),("T5",9,others,other)):
    print(table)
    s=vote(a,table)
    stats(s,o,negative,cut)
    stats(s,o,la=="Benign Ovarian Disease",cut)
    stats(s,o,la=="Borderline Ovarian Tumor",cut)
    v=vote(b,table)
    stats(v,ov,target,cut)
    if table=="T5":
        for bladder in (np.sort(v[lb=="Bladder Cancer"])[:40],np.sort(v[lb=="Bladder Cancer"])[-40:]):
            q=np.r_[v,bladder]
            stats(q,np.r_[ov,np.zeros(40,bool)],np.r_[target,np.ones(40,bool)],cut)
    for limit in (0,25):
        linked=np.zeros(len(b),bool)
        for (i,j),d in mb.items():
            linked[j]=d<=limit and (o[i] or negative[i])
        stats(v,ov&~linked,target&~linked,cut)
    anymatch=np.isin(np.arange(len(b)),[j for i,j in mb])
    stats(v,ov&~anymatch,target&~anymatch,cut)
# Training concordance and sensitivity to alternate vote thresholds.
t5=tables.find(".//table-wrap[@id='T5']").findall(".//tr")[1:]
for index,row in enumerate(t5):
    i,j=[probes["".join(y.itertext()).strip()] for y in row[:2]]
    observed=[np.mean(a[mask,i]>a[mask,j]) for mask in (others,o)]
    listed=[float("".join(y.itertext()).strip()) for y in row[2:4]]
    if max(abs(np.array(observed)-listed))>0.000051:
        print("T5 proportion discrepancy",index+1,observed,listed)
for threshold in (8,9,10):
    print("T5 threshold",threshold)
    stats(s,o,others,threshold)
    stats(v,ov,other,threshold)
for left,right in [(b[ov],c[lc=="Ovarian Cancer"]),(a[o],b[ov])]:
    links=match(left,right)
    print("direct overlap",len(links),Counter(links.values()))
for kx in (0,25):
    print("linked validation correctness",kx)
    for mask in (o,la=="Borderline Ovarian Tumor",la=="OV_others"):
        jj=[j for (i,j),d in mb.items() if d<=kx and mask[i] and ov[j]]
        print(len(jj),int(sum(v[jj]>=9)))
# Hamidi 2021 Table 2. Preserve discovery orientation, with no fitting.
def auc(values,y,z):
    p,n=int(y.sum()),int(z.sum())
    return (rankdata(values[y|z])[y[y|z]].sum()-p*(p+1)/2)/(p*n)
female=ref&(np.array(sb)=="Female")
assert sum(female)==52
discovery=np.zeros(len(b),bool)
for i,j in mb:
    discovery[j]=o[i] or r[i]
print("marker, validation, disjoint from analytic subset, benign, borderline")
for marker in "5100 1290 320b 1233-5p 4783-3p 6800-5p 4532 3184-5p 4787-3p 1228-5p".split():
    sign=-1 if marker in ("6800-5p","3184-5p","1228-5p") else 1
    col=probes["miR-"+marker]
    u,w=sign*a[:,col],sign*b[:,col]
    print(marker,*[round(float(x),4) for x in (auc(w,ov,female),
          auc(w,ov&~discovery,female&~discovery),auc(u,o,la=="Benign Ovarian Disease"),
          auc(u,o,la=="Borderline Ovarian Tumor"))])

ic_ov=[j for j,x in enumerate(lc) if x=="Ovarian Cancer"]
assert len(ic_ov)==25 and int(ov.sum())==40
for j in ic_ov:
    i=ib.index(ic[j])
    assert ov[i] and np.max(abs(b[i]-c[j]))<=.000501
assert not any(female[j] and not r[i] for i,j in mb)
for table in ("T2","T5"):
    rows=tables.find(".//table-wrap[@id='"+table+"']").findall(".//tr")[1:]
    for matrix in (a,b):
        print("ties",table,sum(int(np.sum(matrix[:,probes[row[0].text]]==matrix[:,probes[row[1].text]])) for row in rows))

# Alternative convention: an equal pair votes for the positive class.
for matrix,y,z in [(a,o,others),(b,ov,other)]:
    ties=sum((matrix[:,probes[row[0].text]]==matrix[:,probes[row[1].text]]).astype(int) for row in t5)
    stats(vote(matrix,"T5")+ties,y,z,9)
    if matrix is b:
        vv=vote(b,"T5")+ties
        for mask in (o,la=="Borderline Ovarian Tumor",la=="OV_others"):
            jj=[j for i,j in mb if mask[i] and ov[j]]
            print("alternative",len(jj),int(sum(vv[jj]>=9)))
    else:
        print("alternative benign",int(sum((vote(a,"T5")+ties)[la=="Benign Ovarian Disease"]>=9)))
