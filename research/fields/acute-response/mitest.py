"""miRBiT supplementary tables. Input order documented in MIRBIT.md."""
import sys,hashlib,gzip,io,csv,zipfile,re
from collections import Counter,defaultdict
import numpy as np
pins=["58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2","c88fec98d3fd64cb0c8f4981be42c864c282354ee5a9f8a05b9214f7306be2b1","0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d","e177b8f599763b990137576fbb1a089551f46c228087bfa01b337cd795837708","d120b775aa4f52b6af04e00694a66430dfd06ca8283ae9912bc262532ea4dbbe","a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e","d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91","72f6f5722e28e6e7ccc8244abffcd54d666f9e5bdd3567f3f766d0e00137e3e4"]
pins+=["17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f",
"5c3445626c426129c6d98eacabaacadd649325925ccc2e8ebd1337e9fef9b70e","7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f",
"822c58065e22a5f463d6efc50abc05b8c8e8d977365c38744c9b6bbe0d4ad483","ff31378e5cdde4fb28a5ee801ee0f0091872f5673676a660abf9aaa749881da7"]
for path,pin in zip(sys.argv[1:],pins,strict=True):
    with open(path,"rb") as f: assert hashlib.file_digest(f,"sha256").hexdigest()==pin
def metadata(p):
    with gzip.open(p,"rt") as f:
        for line in f:
            v=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_title"): title=v
            if line.startswith("!Sample_geo_accession"): ids=v
            if line.startswith("!Sample_supplementary_file") and "_Cell" in line:
                keys=[re.search(r'_(SH[A-Z0-9]+_Cell[1-4])[._]',x)[1] for x in v]
            if line.startswith("!series_matrix_table_begin"):
                header=next(f)
                if not header.startswith("!series_matrix_table_end"): assert header.strip().replace('"','').split("\t")[1:]==ids
                break
    assert len(set(keys))==len(keys)==len(set(ids))==len(ids)
    return ids,keys,title
z=zipfile.ZipFile(sys.argv[13])
def table(num):
    r=list(csv.reader(io.StringIO(z.read(f"ST{num}.csv").decode())))[1:]
    assert len(set(x[0] for x in r))==len(r)
    return {x[0]:x[3] for x in r}
train,test=table(2),table(3)
assert len(train)==16190 and len(test)==25082
ids,keys,titles=metadata(sys.argv[9])
assert set(ids)==set(train)
idx={k:j for j,k in enumerate(keys)}
paths=sys.argv[1:9]+[sys.argv[12]]
studies=[metadata(p) for p in paths]
assert set().union(*(set(s[0]) for s in studies))>=set(test)
for j,(g,k,t) in enumerate(studies):
 print(j,len(g),len(set(g)&test.keys()),sum(x in idx and a in test for a,x in zip(g,k)))
print("unique GSM intersections",len(train.keys()&test.keys()))
annotation={l.split("\t")[0]:l.split("\t")[2].strip() for l in open(sys.argv[11]) if l.startswith("MIMAT")}
with gzip.open(sys.argv[10],"rt") as f:
    assert next(f).strip().split("\t")[1:]==titles
    ext={}
    for line in f:
        key,_,row=line.partition("\t")
        if key in annotation.values():
            ext[key]=np.fromstring(row,sep="\t")
            assert len(ext[key])==len(keys)
markers=sorted(ext)
assert len(markers)==2550
B=np.stack([ext[k] for k in markers],axis=1)
del ext

extnames=set(markers)
out={}
for i in (0,2,1,3,4,5,6,7,8):
    g,k,t=studies[i]
    take=[j for j,a in enumerate(g) if a in test and a not in out]
    ix=[j for j in take if k[j] in idx]
    d={}
    with gzip.open(paths[i],"rt") as f:
        for line in f:
            if not line.startswith('"MIMAT'):continue
            name=annotation[line.split('"')[1]]
            if name not in extnames:continue
            v=np.fromstring(line.partition("\t")[2].replace("null","nan"),sep="\t")
            assert len(v)==len(g)
            d[name]=v[ix]
    cols=[j for j,m in enumerate(markers) if m in d]
    assert len(cols)==2550 or (i==8 and len(cols)>=2525)
    print("markers",i,len(cols))
    X=np.stack([d[markers[j]] for j in cols],axis=1)
    Y=B[[idx[k[j]] for j in ix]][:,cols]
    assert np.isfinite(Y).all()
    X[~np.isfinite(X)]=np.inf  # missing counts as disagreement
    err=np.count_nonzero(abs(X-Y)>.000501,axis=1)
    roll=np.count_nonzero(abs(X-np.roll(Y,1,axis=0))>.000501,axis=1)
    print("missing",i,np.count_nonzero(~np.isfinite(X)))
    for j in take:out[g[j]]=(k[j],None)
    for j,e in zip(ix,err):out[g[j]]=(k[j],int(e))
    print("checked",i,len(take),len(ix),sum(err==0),sum(err<=25),sum(roll<=25),flush=True)
assert set(out)==set(test)
print("test key count",len({k for k,e in out.values()}))
for cutoff in (0,25):
    linked=[a for a,(k,e) in out.items() if e is not None and e<=cutoff]
    print("linked",cutoff,len(linked),len({out[a][0] for a in linked}))
    print("agreement",Counter((train[ids[idx[out[a][0]]]],test[a]) for a in linked))

# Count repeated test calls separately from distinct training keys.
print("strictly identical GSM overlap",len(set(train)&set(test)))
print("test rows per key",Counter(Counter(k for k,e in out.values()).values()))
for cutoff in (0,25):
    distinct={out[a][0] for a in out if out[a][1] is not None and out[a][1]<=cutoff}
    print("training fraction",len(distinct),len(train))

# Narrow breast comparison by original diagnosis, without assigning a diagnosis to unlabeled samples.
with gzip.open(paths[8],"rt") as f:
    disease=next(line for line in f if 'diagnosis: ' in line).strip().replace('"','').split("\t")[1:]
counts=Counter()
for a,t in zip(studies[8][0],disease,strict=True):
    if a not in test: continue
    k,e=out[a]
    status="unlinked" if e is None else ("match" if e<=25 else "uncertain")
    counts[t,status,test[a]]+=1
print("breast",counts)
