"""Linked-profile stress test using the inputs of gastric.py. GSE164174, GSE211692, processed matrix, GPL21263, JATS."""
import gzip, hashlib, re, sys
from collections import Counter
from pathlib import Path
import xml.etree.ElementTree as ET
import numpy as np

small,large,processed,platform,article=sys.argv[1:]
for path,pin in zip(sys.argv[1:],[
"a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e",
"17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f",
"5c3445626c426129c6d98eacabaacadd649325925ccc2e8ebd1337e9fef9b70e",
"7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f",
"b742bec0d88ef60e86f8f51dfa807fdf37508f698a4af03bf7c6ba6f11b7fae0"],strict=True):
    with open(path,"rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==pin

body=" ".join(" ".join(ET.parse(article).find("body").itertext()).split())
assert "Gastric Cancer 25 1417 1418 0 2860" in body
assert "no sample overlap was detected" in body

def metadata(path):
    with gzip.open(path,"rt") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"): break
            v=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_title"): titles=v
            if line.startswith("!Sample_geo_accession"): ids=v
            if line.startswith("!Sample_characteristics") and v[0].startswith(("disease state:","diagnosis:")):
                labels=[x.split(": ")[1].lower() for x in v]
            if line.startswith("!Sample_supplementary_file") and "_Cell" in line:
                keys=[re.search(r'_(SH[A-Z0-9]+_Cell[1-4])[._]',x)[1] for x in v]
    assert len(ids)==len(set(keys))==len(keys)==len(labels)==len(titles)
    return ids,titles,{k:i for i,k in enumerate(keys)},np.asarray(labels)

a,_,x,labels=metadata(small)
b,titles,y,other=metadata(large)
assert x.keys()<=y.keys() and not set(a)&set(b)
annotation={l.split("\t")[0]:l.split("\t")[2].strip() for l in open(platform) if l.startswith("MIMAT")}
def profiles(path,keys):
    pos=[keys[k] for k in x]
    d={}
    with gzip.open(path,"rt") as f:
        if path==processed: assert next(f).strip().split("\t")[1:]==titles
        for line in f:
            if path==small and line.startswith("!series_matrix_table_begin"):
                assert next(f).strip().replace('"','').split("\t")[1:]==a
            if path==small and not line.startswith('"MIMAT'):continue
            probe,_,row=line.partition("\t")
            marker=annotation[probe.strip('"')] if path==small else probe
            if marker in marker_names:
                assert marker not in d
                d[marker]=np.fromstring(row,sep="\t")[pos]
    return d
marker_names=set(annotation.values())
u,v=profiles(small,x),profiles(processed,y)
markers=sorted(u.keys()&v.keys())
assert len(markers)==2550
X,Y=[np.stack([d[m] for m in markers],axis=1) for d in (u,v)]
assert np.isfinite(X).all() and np.isfinite(Y).all()

keep=(abs(X-Y)>0.000501).sum(axis=1)<=25
groups=labels.copy()
groups[np.isin(labels,['esophageal cancer','colorectal cancer'])]='other'
print('eligible',Counter(groups[keep]))

from collections import defaultdict
def auc(y,s):
    gap=s[y>0,None]-s[y<0]
    return ((gap>0).sum()+0.5*(gap==0).sum())/gap.size

def fit(train,test,L):
    mu=train.mean(0)
    scale=train.std(0)
    scale[scale<1e-8]=1
    Z=(train-mu)/scale
    W=(test-mu)/scale
    K=Z@Z.T
    C=W@Z.T
    nearest=(np.diag(K)[None,:]-2*C).argmin(1)
    penalty=np.trace(K)/len(K)
    assert penalty>0
    ridge=C@np.linalg.solve(K+penalty*np.eye(len(K)),L)
    return ridge,L[nearest]

def draw(g,n):
    return rng.choice(np.flatnonzero(keep & (labels==g)),n,replace=False).reshape(2,-1)

def noise(n):
    return rng.permutation(np.repeat([-1,1],n//2))

stats=defaultdict(list)
for rep in range(32):
    rng=np.random.default_rng(20270102+rep)
    cols=rng.permutation(X.shape[1])
    gastric=draw('gastric cancer',96)
    comparisons={g:draw('non-cancer '+g,96) for g in 'abc'}
    comparisons['other']=np.hstack([draw(g,48) for g in ('colorectal cancer','esophageal cancer')])
    for group,control in comparisons.items():
        rows=np.hstack([gastric,control])
        assert len(np.unique(rows))==192
        L=np.array([np.column_stack((np.repeat([1,-1],48),
                    np.r_[noise(48),noise(24),noise(24)])) for _ in range(2)])
        for d in (8,64,512,2550):
            both=X[rows.ravel()][:,cols[:d]]
            scores=np.array([fit(Y[rows[i]][:,cols[:d]],both,L[i]) for i in (0,1)])
            for i in (0,1):
                for model in (0,1):
                    for target in (0,1):
                        stats[group,d,model,target].append([
                            auc(L[i,:,target],scores[j,model,i*96:(i+1)*96,target])
                            for j in (i,1-i)])
for group in comparisons:
    for d in (8,64,512,2550):
        out=[]
        for model in (0,1):
            for target in (0,1):
                a,b=np.mean(stats[group,d,model,target],axis=0)
                out.append(f'{a:.4f}/{b:.4f}')
        print(group,d,*out)
# Vary exposure while keeping diagnosis and noise margins fixed.
curve=defaultdict(list)
for rep in range(32):
    rng=np.random.default_rng(20270102+rep)
    cols=rng.permutation(2550)
    rows=np.hstack([draw(g,n) for g,n in [('gastric cancer',96),('colorectal cancer',48),('esophageal cancer',48)]])
    # Within each stratum shuffle the keys, then assign balanced signs in blocks.
    L=np.column_stack((np.repeat([1,-1],48),np.tile([-1,1],48)))
    for i in (0,1):
        for j in range(5):
            use=np.concatenate([np.arange(n)<j*n//4 for n in (48,24,24)])
            train=np.where(use,rows[i],rows[1-i])
            assert len(set(train)&set(rows[i]))==24*j
            for d in (64,2550):
                R,N=fit(Y[train][:,cols[:d]],X[rows[i]][:,cols[:d]],L)
                curve[d,j].append([auc(L[:,t],S[:,t]) for S in (R,N) for t in (0,1)])
for k in sorted(curve):
    print('curve',k,np.round(np.mean(curve[k],axis=0),5))
