"""Original five-marker index on GSE73002. See FIVEBREAST.md."""
import gzip,csv,io,zipfile,re,sys,hashlib
from collections import Counter,defaultdict
from decimal import Decimal
for path,pin in zip(sys.argv[1:],[
"17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f",
"822c58065e22a5f463d6efc50abc05b8c8e8d977365c38744c9b6bbe0d4ad483",
"ff31378e5cdde4fb28a5ee801ee0f0091872f5673676a660abf9aaa749881da7",
"e464d908b9abb37c62234587b220e1aabed6d3e97b6d9b94445232702d2c18af"],strict=True):
    with open(path,"rb") as f:assert hashlib.file_digest(f,"sha256").hexdigest()==pin
z=zipfile.ZipFile(sys.argv[3])
def data(path,i):
    m={k:(Decimal(p),int(c=="cancer")) for k,p,q,c,t in list(csv.reader(io.StringIO(z.read(f"ST{i}.csv").decode())))[1:]}
    with gzip.open(path,"rt") as f:
        for line in f:
            v=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_geo_accession"):ids=v
            if line.startswith("!Sample_title"):title=v
            if line.startswith("!Sample_characteristics") and v[0].startswith(('diagnosis:','disease state:')):labels=[x.split(": ")[1] for x in v]
            if line.startswith("!Sample_supplementary_file"):
                d={}
                for a,u,l,t in zip(ids,v,labels,title,strict=True):
                    if a not in m:continue
                    k=re.search(r"_(SH[A-Z0-9]+_Cell[1-4])_",u)[1]
                    assert k not in d
                    d[k]=(l,*m[a],t.split(':')[0],u.split(k)[1].split('_1Color')[0])
                return d
a,b=data(sys.argv[1],2),data(sys.argv[2],3)

assert len(a)==16190 and len(b)==4016
names=['1246','1307-3p','4634','6875-5p','6861-5p']
lookup={l.split("\t")[0]:l.strip().split("\t")[2][8:] for l in open(sys.argv[4]) if l.startswith("MIMAT") and l.strip().split("\t")[2][8:] in names}
assert len(lookup)==5
values={}
with gzip.open(sys.argv[2],"rt") as f:
    for line in f:
        if line.startswith("!Sample_title"):tags=[v.split(":")[0] for v in line.strip().replace('"','').split("\t")[1:]]
        if line.startswith("!Sample_geo_accession"):ids=line.strip().replace('"','').split("\t")[1:]
        if line.startswith("!Sample_supplementary_file"):
            keys=[re.search(r"_(SH[A-Z0-9]+_Cell[1-4])_",u)[1] for u in line.split("\t")[1:]]
        if line.startswith("!series_matrix_table_begin"):
            assert next(f).strip().replace('"','').split("\t")[1:]==ids
        if not line.startswith('"MIMAT'):continue
        probe,_,row=line.partition("\t")
        if probe.strip('"') in lookup:
            values[lookup[probe.strip('"')]]=row.strip().split("\t")

import numpy as np
from scipy.stats import mannwhitneyu
tags=np.array(tags)
X=np.array([[float(v) if v!='null' else np.nan for v in values[n]] for n in names]+[[1.]*len(tags)]).T
coef=np.array([.25,.49,-1.06,1.89,.31,-13.94])
s=X@coef
w=.005*np.abs(X).sum(1)
shared=np.array([k in b for k in keys])
print(Counter(tags),np.isnan(s).sum())
for t in sorted(set(tags)):
    mask=(tags==t)&np.isfinite(s)
    print(t,sum(mask),sum(s[mask]>=0),sum((s-w)[mask]>=0),sum((s+w)[mask]>=0),X[mask].mean(0).round(2))
def auc(v,u):return mannwhitneyu(v,u).statistic/(len(v)*len(u))
for t in ['TR_B','TS_B']:
    mask=(tags==t)&np.isfinite(s)
    for c in ['TR_N','TS_N','TS_G']:
        print(t,c,round(auc(s[mask],s[tags==c]),5))

shared &= np.isfinite(s)
for t in ('TR_B','TS_B','TR_N','TS_N','TS_G'):
    ix=(tags==t)&shared
    print(t,Counter((int(s[j]>=0),b[keys[j]][2]) for j in np.flatnonzero(ix)))
for t in ('TR_B','TS_B'):
    ix=(tags==t)&shared
    for ctrl in [('TS_N','TR_N'),('TS_G',)]:
        c=shared&np.isin(tags,ctrl)
        print(t,ctrl,auc(s[ix],s[c]))

from scipy.spatial.distance import cdist
P=X[(tags=='TS_B')&np.isfinite(s)]
N=X[tags=='TS_N']
gap=(P@coef)[:,None]-(N@coef)
radius=.005*cdist(P,N,metric="cityblock")
print("auc bounds",np.sum(gap>radius+1e-10)/(1206*1343),(np.sum(gap>=-radius-1e-10)+1343)/(1206*1343))

B=X[tags=='TS_G']
print("AUC with benign",auc(P@coef,np.r_[N@coef,B@coef]))
print("reported confusion counts",1173/1206,1113/1343,(1173+1113)/(1206+1343))
# Constructed witnesses found by mixed-integer search. Neither estimates the original weights.
assert len(P)==1205 and len(N)==1343 and len(B)==54
assert np.sum((tags=='TS_B') & ~np.isfinite(s))==1
for trial,expected in [
    ([.2548,.4948,-1.0626601409142058,1.8948,.3052,-13.937323054232133],1172),
    ([.25465123423409186,.4948,-1.0621763434223452,1.8899981095066922,.31084547432549836,-13.9352],1173)]:
    assert np.max(abs(np.array(trial)-coef))<.005
    hits=[int(np.sum((tags==g)&(X@trial>=0))) for g in ['TR_B','TS_B','TS_N','TS_G']]
    assert hits==[65,expected,230,49]
    print('witness',hits,auc(P@trial,np.r_[N@trial,B@trial]))
