"""Aggregate audit of Table 1. Matrices in table order, GSE211692 last."""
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
print("evaluation",Counter(x for v in dev.values() for x in v),len(dev))
for t in "GCM":
    ids={k for k,v in dev.items() if any(x==t for _,x in v)}
    print(t,len(ids),Counter(series[3].get(k) for k in ids),Counter(series[4].get(k) for k in ids))
print("conflict",Counter(tuple(sorted(set(x for _,x in v))) for v in dev.values()))
assert len(dev)==451 and sum(map(len,dev.values()))==569
external={k for k,y in series[4].items() if select(4,y)}
print("validation",Counter(select(4,series[4][k]) for k in external))
profiles=defaultdict(list)
for i,p in enumerate(sys.argv[1:6]):
    d=series[i]
    keep=[j for j,(k,y) in enumerate(d.items()) if k in dev and select(i,y)]
    values={}
    if i==4:
        for path,pin in zip(sys.argv[6:],["5c3445626c426129c6d98eacabaacadd649325925ccc2e8ebd1337e9fef9b70e","7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"]):
            with open(path,"rb") as fp:assert hashlib.file_digest(fp,"sha256").hexdigest()==pin
        names={l.split("\t")[2].strip():'"'+l.split("\t")[0]+'"' for l in open(sys.argv[7]) if l.startswith("MIMAT")}
        with gzip.open(p,"rt") as fp:
            titles=next(l for l in fp if l.startswith("!Sample_title")).strip().replace('"','').split("\t")[1:]
        with gzip.open(sys.argv[6],"rt") as fp:
            assert next(fp).strip().split("\t")[1:]==titles
            for line in fp:
                name,_,r=line.partition("\t")
                if name in names:
                    vec=np.fromstring(r,sep="\t")
                    assert len(vec)==len(d)
                    values[names[name]]=vec[keep]
        print("mapped",len(values),len(set(markers)&set(values)))
    with gzip.open(p,"rt") as f:
        for l in f:
            if not l.startswith('"MIMAT'):continue
            probe,_,row=l.partition("\t")
            vec=np.fromstring(row,sep="\t")
            assert len(vec)==len(d)
            values[probe]=vec[keep]
    if not i: markers=sorted(values)
    if i==4:
        shared=sorted(set(markers)&set(values))
        assert len(shared)==2550
        keepcols=[markers.index(k) for k in shared]
        markers=shared
    else: assert markers==sorted(values) and len(markers)==2565
    X=np.stack([values[k] for k in markers],1)
    assert np.isfinite(X).all()
    names=list(d)
    for j,x in zip(keep,X):profiles[names[j]].append((i,select(i,d[names[j]]),x))
from itertools import combinations
stats=defaultdict(list)
for k,v in profiles.items():
    for (i,x,a),(j,y,b) in combinations(v,2):
        if j==4:a=a[keepcols]
        e=abs(a-b)
        stats[i,j,x,y].append((int((e>.000501).sum()),np.corrcoef(a,b)[0,1]))
for group,rows in sorted(stats.items()):
    print(group,len(rows),sum(n==0 for n,c in rows),sum(n<=25 for n,c in rows),max(n for n,c in rows),round(min(c for n,c in rows),6))
for t in "GC":
    hits=[v for v in profiles.values() if v[-1][:2]==(4,t)]
    ex=[min(np.count_nonzero(abs(a[keepcols]-v[-1][2])>.000501) for _,_,a in v[:-1]) for v in hits]
    print(t,len(hits),sum(n==0 for n in ex),sum(n<=25 for n in ex),max(ex))
# Table 8 LR, no SMOTE. Interpret the printed percentages as one pooled confusion matrix.
fits=[(tp,tn) for tp in range(242) for tn in range(5644)
      if round(100*tp/241,2)==98.34 and round(100*tn/5643,2)==99.36
      and round(100*(tp+tn)/5884,2)==99.32]
assert fits==[(237,5607)]
print("conditional lower bounds", (237-181)/60, (5607-250)/5393)
