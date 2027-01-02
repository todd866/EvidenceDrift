"""Serum-MiR-CanPred Table 1. GSE164174, GSE211692, processed matrix, GPL21263, JATS."""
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
    return ids,titles,{k:i for i,k in enumerate(keys) if labels[i]=="gastric cancer"}

a,_,x=metadata(small)
b,titles,y=metadata(large)
print("gastric",len(x),len(y),"shared keys",len(x.keys()&y.keys()),"shared accessions",len(set(a)&set(b)))
assert x.keys()<=y.keys()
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
for shift in (0,1):
    delta=abs(X-np.roll(Y,shift,axis=0))
    exceed=(delta>0.000501).sum(axis=1)
    print("shift",shift,"pass for limits 0,1,5,25",[(exceed<=n).sum().item() for n in (0,1,5,25)],
          "max exceedances",int(exceed.max()))
