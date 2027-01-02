"""See EIGHT.md for matrix order."""
import sys, gzip, hashlib, re
from collections import Counter,defaultdict
from datetime import datetime
hashes=["58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2",
        "c88fec98d3fd64cb0c8f4981be42c864c282354ee5a9f8a05b9214f7306be2b1",
        "0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d",
        "e177b8f599763b990137576fbb1a089551f46c228087bfa01b337cd795837708"]
hashes += ["d120b775aa4f52b6af04e00694a66430dfd06ca8283ae9912bc262532ea4dbbe",
           "a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e",
           "d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91",
           "72f6f5722e28e6e7ccc8244abffcd54d666f9e5bdd3567f3f766d0e00137e3e4"]
def read(path,index):
    with open(path,"rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==hashes[index]
    with gzip.open(path,"rt") as f:
        for l in f:
            if l.startswith("!series_matrix_table_begin"):break
            k=l.partition("\t")[0]
            v=l.strip().replace('"','').split("\t")[1:]
            if index==0 and k=="!Sample_description" and "Ovarian Cancer" in v: y=v
            if index==1 and k=="!Sample_characteristics_ch1" and "disease status:" in l:
                y=[x.split(": ")[-1] for x in v]
            if index==2 and k=="!Sample_title":
                y=[x.split(" [")[0] if " [" in x else "extra" for x in v]
            if index==3 and k=="!Sample_characteristics_ch1" and "disease state:" in l:
                y=[x.split()[-1] for x in v]
            if index in (4,5,6) and k=="!Sample_characteristics_ch1" and v[0].startswith("disease "):
                y=[x.split(": ")[-1] for x in v]
            if index==7 and k=="!Sample_description" and "Glioma" in v: y=v
            if k=="!Sample_supplementary_file" and "_Cell" in l:
                keys=[re.search(r"_(SH[A-Z0-9]+)_Cell([1-4])(?:_(\d{8})_\d{4}_1Color_IntegratedResult)?\.txt\.gz$",x).groups() for x in v]
    dates=[x[2] for x in keys]
    keys=[x[:2] for x in keys]
    assert len(keys)==len(set(keys))==len(y)
    return keys,y,dates

cases=["Ovarian Cancer","Bladder Cancer","HCC","pre-operation","Esophageal cancer",
       "Gastric Cancer","Prostate Cancer","Glioma"]
refs=[["non-Cancer"],["Non-cancer control"],["Non-cancer 1","Non-cancer 2","Non-cancer 3"],
      ["control"],["Non-cancer 1","Non-cancer 2","Non-cancer 3"],
      ["Non-cancer A","Non-cancer B","Non-cancer C"],["Negative prostate biopsy"],["Non-cancer control"]]
def sample(i,p):
    keys,y,dates=read(p,i)
    return [(k,int(t==cases[i]),d) for k,t,d in zip(keys,y,dates) if t==cases[i] or t in refs[i]]
assert len(sys.argv)==10
datasets=[sample(i,p) for i,p in enumerate(sys.argv[1:9])]

from collections import defaultdict
import math

def _audit_blocks(blocks, x):
    counts = defaultdict(lambda: [0, 0])
    for b, xi in zip(blocks, x):
        counts[b][xi] += 1

    n = len(x)
    n1 = sum(x)
    n0 = n - n1
    mixed = sum(c0 > 0 and c1 > 0 for c0, c1 in counts.values())

    if n1 == 0 or n0 == 0:
        same_pair_frac = info_frac = resid_info_frac = float("nan")
    else:
        same_pair_frac = sum(c1 * c0 for c0, c1 in counts.values()) / (n1 * n0)
        block_info = math.fsum(c1 * c0 / (c0 + c1) for c0, c1 in counts.values())
        overall_info = (n1 * n0) / n
        info_frac = block_info / overall_info

        x_bar = n1 / n
        r0 = [xi - x_bar for xi in x]
        b_mean = {b: c1 / (c0 + c1) for b, (c0, c1) in counts.items()}
        rb = [xi - b_mean[b] for b, xi in zip(blocks, x)]

        b_resids = defaultdict(list)
        for b, r in zip(blocks, rb):
            b_resids[b].append(r)
        assert all(abs(math.fsum(rs)) <= 1e-12 * len(rs) for rs in b_resids.values())

        resid_info_frac = math.fsum(r * r for r in rb) / math.fsum(r * r for r in r0)
        assert math.isclose(info_frac, resid_info_frac, rel_tol=1e-12, abs_tol=1e-12)

    return {
        "n_blocks": len(counts),
        "mixed_blocks": mixed,
        "same_block_pair_frac": same_pair_frac,
        "residual_info_frac": info_frac,
        "residualized_check": resid_info_frac,
    }

def report(name,rows):
    keys,y,dates=zip(*rows)
    assert len(set(keys))==len(keys)
    print(name,len(rows),sum(y))
    for k in (4,5,7):
        result=_audit_blocks([r[:k] for r,c in keys],y)
        print(k,result["mixed_blocks"],result["n_blocks"],round(result["residual_info_frac"],6))
    if all(dates):
        for t in set(dates): datetime.strptime(t,"%Y%m%d")
        print("date",_audit_blocks(dates,y))
        for label in (0,1):
            ts=[t for t,v in zip(dates,y) if v==label]
            print(label,len(set(ts)),min(ts),max(ts),Counter(t[:4] for t in ts))

for i,rows in enumerate(datasets):
    report(i,rows)
pool=defaultdict(set)
for rows in datasets:
    for k,y,t in rows:pool[k].add(y)
assert all(len(v)==1 for v in pool.values())
print("pooled keys",len(pool),"conflicting",sum(len(v)>1 for v in pool.values()))
report("pooled",[(k,next(iter(v)),None) for k,v in pool.items() if len(v)==1])
block=defaultdict(set)
for (r,c),v in pool.items(): block[r].update(v)
mixed={k:next(iter(v)) for k,v in pool.items() if len(block[k[0]])==2}
print("mixed labels",Counter(mixed.values()))
import numpy as np
from pathlib import Path

assert hashlib.sha256(Path(sys.argv[9]).read_bytes()).hexdigest()=="7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"
probe={}
for l in Path(sys.argv[9]).read_text().splitlines():
    if l.startswith("MIMAT"):
        mid,_,name=l.split("\t")[:3]
        probe[name.removeprefix("hsa-miR-")]=mid

ov={"320a":.581,"665":.691,"3184-5p":-.704,"6717-5p":-.313,"4459":-1.302,
    "6076":.729,"3195":.676,"1275":.716,"3185":.672,"4640-5p":-.384}

def profiles(i):
    p=sys.argv[i+1]
    keys,labels,_=read(p,i)
    print("linked",i,Counter((y,mixed[k]) for k,y in zip(keys,labels) if k in mixed))
    ix=[j for j,k in enumerate(keys) if k in mixed]
    vals={}
    with gzip.open(p,"rt") as f:
        for line in f:
            name=line.partition("\t")[0].strip('"')
            if name.startswith("MIMAT"):
                vals[name]=np.fromstring(line.partition("\t")[2],sep="\t")[ix]
    assert len(vals)==2565
    return [keys[j] for j in ix],vals
keys,a=profiles(0)
other,b=profiles(5)
assert len(keys)==len(mixed) and set(other)=={k for k in mixed if mixed[k]==0}
assert a.keys()==b.keys()
ix=[keys.index(k) for k in other]
diff=np.stack([abs(a[k][ix]-b[k]) for k in a])
assert np.sum(diff>.000501,axis=0).max()<=25
print("probe exceptions",np.sum(diff>.000501,axis=0).max(),np.median(diff),diff.max())
score=sum(w*a[probe[k]] for k,w in ov.items())-9.375
panel=a["MIMAT0022259"]-a["MIMAT0005582"]+a["MIMAT0031000"]+a["MIMAT0003326"]
for s in [score,panel]:
    for y in [0,1]:
        v=[x for k,x in zip(keys,s) if mixed[k]==y]
        print(y,len(v),sum(x>=0 for x in v))
    for within in [False,True]:
        d=np.array([s[i]-s[j] for i,k in enumerate(keys) for j,l in enumerate(keys)
                    if mixed[k] and not mixed[l] and (not within or k[0]==l[0])])
        print(within,len(d),sum(d>0),sum(d==0))
