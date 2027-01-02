"""Reconcile calls by accession in miRBiT ST2,3,5,6. ZIP then GSE112264, GSE164174, GSE73002."""
import csv,gzip,hashlib,io,sys,zipfile
from collections import Counter
from decimal import Decimal
for path,pin in zip(sys.argv[1:],["ff31378e5cdde4fb28a5ee801ee0f0091872f5673676a660abf9aaa749881da7",
"d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91",
"a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e",
"822c58065e22a5f463d6efc50abc05b8c8e8d977365c38744c9b6bbe0d4ad483"],strict=True):
    with open(path,"rb") as f: assert hashlib.file_digest(f,"sha256").hexdigest()==pin
z=zipfile.ZipFile(sys.argv[1])
def read(i):
    rows=list(csv.reader(io.StringIO(z.read(f"ST{i}.csv").decode())))[1:]
    out={}
    for key,p,q,call,tie in rows:
        assert key not in out and Decimal(p)!=Decimal(q)
        pos,neg=("cancer","non_cancer") if i<5 else ("cancer/benign","non_cancer/non_benign")
        assert call==(pos if Decimal(p)>Decimal(q) else neg)
        out[key]=(int(call==pos),Decimal(p),Decimal(q))
    return out
for i in [2,3]:
    a,b=read(i),read(i+3)
    assert a.keys()==b.keys()
    print("table",i,len(a),Counter((a[k][0],b[k][0]) for k in a))
    print("numeric differences",sum(a[k][1:]!=b[k][1:] for k in a),
          max(abs(a[k][1]-b[k][1]) for k in a))
    assert all(a[k][0]==b[k][0] for k in a)
seen=[]
for path in sys.argv[2:]:
    with gzip.open(path,"rt") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"):break
            v=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_supplementary_file"): urls=v
            if line.startswith("!Sample_geo_accession"):ids=v
            if line.startswith("!Sample_characteristics") and v[0].startswith(("disease state:","diagnosis:")):
                labels=[x.split(": ")[1] for x in v]
    rows=[(t,a[k][0]) for k,t in zip(ids,labels,strict=True) if k in a]
    print(len(rows),Counter(rows))
    group={"Negative prostate biopsy","Non-cancer A","benign breast disease"}
    changed={url.split("/")[-1].split("_",1)[1].split("_1Color")[0] for k,t,url in zip(ids,labels,urls,strict=True)
             if k in a and t in group}
    seen.append(changed)
    assert len(changed)==sum(t in group for t,p in rows)==sum(p for t,p in rows if t in group)
    if len(rows)==1591:
        old=sum(p==int(t not in ("Negative prostate biopsy","non-Cancer")) for t,p in rows)
        broad=sum(p==int(t!="non-Cancer") for t,p in rows)
        print("prostate hits",old,broad)
    if len(rows)==2934:
        print("gastric hits",sum(p==int(not t.startswith("Non-cancer")) for t,p in rows),
              sum(p==int(t not in ("Non-cancer B","Non-cancer C")) for t,p in rows))
    if len(rows)==4016:
        print("breast hits",sum(p==int(t=="breast cancer") for t,p in rows),
              sum(p==int(t in ("breast cancer","benign breast disease")) for t,p in rows))
print("entries",sum(map(len,seen)),"unique file suffixes",len(set.union(*seen)),
      "overlap",len(seen[0]&seen[1]),len(seen[0]&seen[2]),len(seen[1]&seen[2]))
