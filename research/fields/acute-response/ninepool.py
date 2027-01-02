"""Nine development series against GSE211692. See NINEPOOL.md for order and assumptions."""
import sys,hashlib,gzip,io,csv,zipfile,re
from collections import Counter,defaultdict
import numpy as np
pins=["58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2","c88fec98d3fd64cb0c8f4981be42c864c282354ee5a9f8a05b9214f7306be2b1","0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d","e177b8f599763b990137576fbb1a089551f46c228087bfa01b337cd795837708","d120b775aa4f52b6af04e00694a66430dfd06ca8283ae9912bc262532ea4dbbe","a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e","d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91","72f6f5722e28e6e7ccc8244abffcd54d666f9e5bdd3567f3f766d0e00137e3e4"]
pins+=["17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f",
"5c3445626c426129c6d98eacabaacadd649325925ccc2e8ebd1337e9fef9b70e","7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f",
"f5c526674208112b60e7c9a5e377fe274f11dec4153cf043d2756ffa29f27675"]
for path,pin in zip(sys.argv[1:13],pins,strict=True):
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
ids,keys,titles=metadata(sys.argv[9])
idx={k:j for j,k in enumerate(keys)}
assert len(ids)==16190
paths=sys.argv[1:9]+[sys.argv[12]]
studies=[metadata(p) for p in paths]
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
out=[]
for i in (0,2,1,3,4,5,6,7,8):
    g,k,t=studies[i]
    take=range(len(g))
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
    if i==8:
        print("unscored ninth marker count",len(cols))
        out.extend((k[j],2550) for j in take)
        continue
    assert len(cols)==2550
    print("markers",i,len(cols))
    X=np.stack([d[markers[j]] for j in cols],axis=1)
    Y=B[[idx[k[j]] for j in ix]][:,cols]
    assert np.isfinite(Y).all()
    X[~np.isfinite(X)]=np.inf  # missing counts as disagreement
    err=np.count_nonzero(abs(X-Y)>.000501,axis=1)
    roll=np.count_nonzero(abs(X-np.roll(Y,1,axis=0))>.000501,axis=1)
    print("missing",i,np.count_nonzero(~np.isfinite(X)))
    out.extend((k[j],2550) for j in take if k[j] not in idx)
    for j,e in zip(ix,err):out.append((k[j],int(e)))
    print("checked",i,len(take),len(ix),sum(err==0),sum(err<=25),sum(roll<=25),flush=True)

print('records',len(out),'distinct accessions',len({a for g,_,_ in studies for a in g}), 'distinct keys',len(set(k for k,_ in out)))
def lower(counts,n):
    # Retain as many copies as possible per linked key.
    need=n-(len(out)-sum(counts.values()))
    for i,c in enumerate(sorted(counts.values(),reverse=True)):
        if need<=0:return i
        need-=c
    assert need<=0
    return len(counts)
for limit in (0,1,5,25):
    counts=Counter(k for k,e in out if e<=limit)
    print(limit,sum(counts.values()),len(counts),Counter(counts.values()),[(n,lower(counts,n)) for n in (11024,11009,22033)])

import openpyxl
def workbook(path,pin):
    with open(path,'rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==pin
    return openpyxl.load_workbook(path,read_only=True,data_only=True)
a=workbook(sys.argv[13],"ac4d505598bead3da3c6faf321d916f46d7324066756bc4d018fe9b8b92a7b14")
assert [list(a.worksheets[0].values)[1][j].split('=')[-1].strip() for j in [1,6,11]]==['11024','11009','16190']
b=workbook(sys.argv[14],"ab023a88592b4282eeb925243d6fbe78e22be725045f0f0d65fcbe9fc077ab59")
r=list(b.worksheets[7].values)
assert r[9][0]=='Prevalence' and len(r[9])==17
for j in [9,10,11]:
    assert all(abs(x*22033-round(x*22033))<1e-7 for x in r[j][1:])
print("RMvar implied cases",sum(round(x*22033) for x in r[9][1:]))
with open(sys.argv[15],'rb') as f:
    assert hashlib.file_digest(f,'sha256').hexdigest()=="f807cba36e71630fe651b0b58d263da42a260e1219077e37ddd8d14900193b66"
with zipfile.ZipFile(sys.argv[15]) as z:
    rows=z.read('4 GPL18941/4GPL18941/GPL18941_clinic.csv').splitlines()
    assert len(rows)-1==4824
    assert 23026+20021-(len(rows)-1)-22033==16190
