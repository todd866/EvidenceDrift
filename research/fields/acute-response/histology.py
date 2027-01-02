"""Tumour label audit. Same seven inputs as braincheck.py."""
import gzip,sys,re,hashlib
from collections import Counter,defaultdict
import numpy as np
pins=["d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91",
"c88fec98d3fd64cb0c8f4981be42c864c282354ee5a9f8a05b9214f7306be2b1",
"0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d",
"72f6f5722e28e6e7ccc8244abffcd54d666f9e5bdd3567f3f766d0e00137e3e4",
"17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f"]
assert len(sys.argv)==8
series=[]
for i,p in enumerate(sys.argv[1:6]):
    with open(p,"rb") as f: assert hashlib.file_digest(f,"sha256").hexdigest()==pins[i]
    with gzip.open(p,"rt") as f:
        for l in f:
            if l.startswith('!series_matrix_table_begin'):break
            v=l.strip().replace('"','').split("\t")[1:]
            if l.startswith("!Sample_characteristics") and v[0].startswith(("disease state:","disease status:")):
                labels=[x.split(": ")[-1] for x in v]
            if i==2 and l.startswith("!Sample_title"): labels=[x.split(' [')[0] for x in v]
            if i==3 and l.startswith("!Sample_description") and "Glioma" in v: labels=v
            if i==4 and l.startswith("!Sample_characteristics") and v[0].startswith("grade for glioma:"): grade=v
            if l.startswith("!Sample_geo_accession"): acc=v
            if l.startswith("!Sample_supplementary_file") and "_Cell" in l:
                keys=[re.search(r"_(SH[A-Z0-9]+_Cell[1-4])[_.]",u)[1] for u in v]
        if i<4:assert next(f).strip().replace('"','').split("\t")[1:]==acc
        assert len(set(keys))==len(keys)==len(labels)
        series.append(dict(zip(keys,labels)))
        if i==4: print("grades",Counter(x for x,y in zip(grade,labels) if y=="intraparenchymal brain tumors"))
def select(i,y):
    if i==4:return {"intraparenchymal brain tumors":"G","no cancer":"C"}.get(y)
    if y=="Glioma":return "G"
    if y=="Non-cancer control" and i in (1,2,3):return "C"
    if y=="Meningioma" and i==3:return "M"
dev=defaultdict(list)
for i,d in enumerate(series[:4]):
    for k,y in d.items():
        if select(i,y): dev[k].append((i,select(i,y)))

tumour={k for k,y in series[4].items() if select(4,y)=="G"}
assert len(tumour)==241 and len(dev)==451
grades=dict(zip(series[4],grade,strict=True))
print(Counter((k in dev,series[3].get(k),grades[k].endswith("NA")) for k in tumour))
assert len(tumour.intersection(series[3]))==240
for path,pin in zip(sys.argv[6:],["5c3445626c426129c6d98eacabaacadd649325925ccc2e8ebd1337e9fef9b70e","7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"]):
    with open(path,"rb") as fp:assert hashlib.file_digest(fp,"sha256").hexdigest()==pin
annotation={l.split("\t")[0]:l.split("\t")[2].strip() for l in open(sys.argv[7]) if l.startswith("MIMAT")}
def extract(i,path):
    keys=list(series[i])
    ix=[j for j,k in enumerate(keys) if i==3 or k in tumour]
    M={}
    with gzip.open(path,"rt") as f:
        if i==4:
            with gzip.open(sys.argv[5],"rt") as meta:
                ids=next(l for l in meta if l.startswith("!Sample_title")).strip().replace('"','').split("\t")[1:]
            assert next(f).strip().split("\t")[1:]==ids
        for line in f:
            if i==3 and not line.startswith('"MIMAT'): continue
            name,_,s=line.partition("\t")
            if i==3:name=annotation[name.strip('"')]
            assert name not in M
            x=np.fromstring(s,sep="\t")
            assert len(x)==len(keys)
            M[name]=x[ix]
    return [keys[j] for j in ix],M
ka,A=extract(3,sys.argv[4])
kb,B=extract(4,sys.argv[6])
shared=sorted(A.keys()&B.keys())
print("shared names",len(shared))
X=np.stack([A[k] for k in shared],1)
Y=np.stack([B[k] for k in shared],1)
assert np.isfinite(X).all() and np.isfinite(Y).all()
# Search all cross-pairs, without using the assay key to choose the nearest row.
hits=defaultdict(list)
assert X.shape==(580,2550) and Y.shape==(241,2550)
for k,x in zip(kb,Y):
    dif=np.count_nonzero(abs(X-x)>.000501,axis=1)
    winner=dif.argmin()
    if k not in series[3]:
        print("unlinked minimum discrepancies",dif.min())
        assert dif.min()>25
        continue
    assert ka[winner]==k and (dif<=25).sum()==1
    hits[series[3][k]].append((int(dif[winner]),int(np.partition(dif,1)[1])))
for label,nums in hits.items():
    print(label,len(nums),max(v for v,w in nums),min(w for v,w in nums))
print("unmatched by evaluation",Counter(series[3].get(k) for k in tumour-dev.keys()))
# Table 8 logistic regression, no SMOTE. One pooled decision per record assumed.
assert Counter(series[3].get(k) for k in tumour-dev.keys())=={None:1,"PCNSL":31,"Brain meta":28}
assert Counter(series[3].get(k) for k in tumour)=={None:1,"PCNSL":42,"Brain meta":28,"Glioma":170}
assert {k for k in tumour if not grades[k].endswith("NA")}=={k for k in tumour if series[3].get(k) in ("Glioma",None)}
tp=[i for i in range(242) if round(100*i/241,2)==98.34]
tn=[i for i in range(5644) if round(100*i/5643,2)==99.36]
assert tp==[237] and tn==[5607]
calls=tp[0]+5643-tn[0]
assert round(100*tp[0]/calls,2)==86.81 and round(100*sum(tp+tn)/5884,2)==99.32
print("positive calls",calls,"glioma precision bounds if 171",167/calls,171/calls)
