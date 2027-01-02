"""Eight study matrices in EIGHT order, GSE211692 metadata and processed matrix, GPL21263."""
from pathlib import Path
import numpy as np
import gzip,hashlib,sys,re
from collections import Counter,defaultdict
source=Path(__file__).with_name("eight.py").read_bytes()
assert hashlib.sha256(source).hexdigest()=="af277254928bdbd87d3e9ced9429be2fe691a858ccbd521f2c8bf5df992f5384"
exec(source.decode().split("assert len(sys.argv)")[0])
assert len(sys.argv)==12
for path,pin in zip(sys.argv[9:],["17c1306181b42350bdc560bead8c9f71639cdbcf426de7ad8a444b52763eee2f",
"5c3445626c426129c6d98eacabaacadd649325925ccc2e8ebd1337e9fef9b70e","7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"]):
    with open(path,"rb") as fp: assert hashlib.file_digest(fp,"sha256").hexdigest()==pin
with gzip.open(sys.argv[9],"rt") as f:
    for l in f:
        v=l.strip().replace('"','').split("\t")[1:]
        if l.startswith("!Sample_title"):titles=v
        if l.startswith("!Sample_characteristics") and "disease state:" in l: labels=[x.split(": ")[1] for x in v]
        if l.startswith("!Sample_characteristics") and v[0].startswith("Stage:"):stage=v
        if l.startswith("!Sample_supplementary_file"):
            keys=[re.search(r"_(SH[A-Z0-9]+)_Cell([1-4])_",u).groups() for u in v]
            break
assert len(keys)==len(set(keys))==len(titles)==len(labels)==16190
idx={k:j for j,k in enumerate(keys)}
datasets=[sample(i,p) for i,p in enumerate(sys.argv[1:9])]
pool=defaultdict(set)
for i,rows in enumerate(datasets):
    for flag in (1,0):
        r=[k for k,y,_ in rows if y==flag]
        print(i,flag,len(r),Counter(labels[idx[k]] if k in idx else "-" for k in r))
        for k in r:pool[k].add(flag)
print(len(pool),len(set(pool)&set(keys)))
early={k for k,z,s in zip(keys,labels,stage,strict=True) if z=="ovarian cancer" and s in ("Stage: 1","Stage: 2")}
assert len(early)==168
with gzip.open(sys.argv[1],"rt") as f:
    figo=next(l for l in f if "tumor stage (figo):" in l).strip().replace('"','').split("\t")[1:]
k0,y0,_=read(sys.argv[1],0)
print("ovarian FIGO",Counter((y,t.split(": ")[1]) for y,t in zip(y0,figo) if y.startswith(("OV","Ovarian"))))
print("correspondence",Counter((y,t.split(": ")[1]) for k,y,t in zip(k0,y0,figo) if k in early))

import numpy as np


def evaluate_paired_concordance(
    X: np.ndarray,
    Y: np.ndarray,
    *,
    abs_tol: float = 0.000501,
    max_exceed: int = 25,
    block_size: int = 256,
) -> dict[str, int | float]:
    """Evaluate row-wise paired concordance and a 1-row-rolled negative control."""
    X = np.asarray(X)
    Y = np.asarray(Y)
    if X.ndim != 2 or Y.ndim != 2 or X.shape != Y.shape:
        raise ValueError(f"Expected 2D arrays of equal shape, got {X.shape} and {Y.shape}.")
    n, m = X.shape
    if n < 2 or m < 2:
        raise ValueError(f"Expected at least 2 rows and 2 markers, got shape {(n, m)}.")
    if block_size < 1:
        raise ValueError("block_size must be >= 1.")

    paired_matches = 0
    rolled_matches = 0
    pearsons = np.empty(n, dtype=np.float64)

    for start in range(0, n, block_size):
        end = min(start + block_size, n)
        xb = np.asarray(X[start:end], dtype=np.float64)
        yb = np.asarray(Y[start:end], dtype=np.float64)
        if not (np.isfinite(xb).all() and np.isfinite(yb).all()):
            raise ValueError(f"Non-finite values found in rows [{start}:{end}].")

        paired_matches += int(
            np.count_nonzero(np.count_nonzero(np.abs(xb - yb) > abs_tol, axis=1) <= max_exceed)
        )

        roll_idx = (np.arange(start, end) - 1) % n
        yb_roll = np.asarray(Y[roll_idx], dtype=np.float64)
        if not np.isfinite(yb_roll).all():
            raise ValueError(f"Non-finite values found in rolled Y for rows [{start}:{end}].")
        rolled_matches += int(
            np.count_nonzero(np.count_nonzero(np.abs(xb - yb_roll) > abs_tol, axis=1) <= max_exceed)
        )

        xc = xb - xb.mean(axis=1, keepdims=True)
        yc = yb - yb.mean(axis=1, keepdims=True)
        num = np.einsum("ij,ij->i", xc, yc)
        denom = np.sqrt(np.einsum("ij,ij->i", xc, xc)) * np.sqrt(np.einsum("ij,ij->i", yc, yc))
        if not (np.isfinite(num).all() and np.isfinite(denom).all() and np.all(denom > 0.0)):
            raise ValueError(f"Undefined or non-finite Pearson correlation in rows [{start}:{end}].")
        pearsons[start:end] = np.clip(num / denom, -1.0, 1.0)

    return {
        "n_rows": int(n),
        "n_markers": int(m),
        "paired_approx_matches": paired_matches,
        "rolled_neg_ctrl_approx_matches": rolled_matches,
        "min_row_pearson": float(np.min(pearsons)),
        "median_row_pearson": float(np.median(pearsons)),
    }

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
matched=set()
for i,path in enumerate(sys.argv[1:9]):
    allkeys,y,_=read(path,i)
    lookup={k:j for j,k in enumerate(allkeys)}
    linked={k:t for k,t,_ in datasets[i] if k in idx}
    if i==0:linked.update({k:2 for k in allkeys if k in early and k not in linked})
    pos=[lookup[k] for k in linked]
    d={}
    with gzip.open(path,"rt") as f:
        for line in f:
            if not line.startswith('"MIMAT'):continue
            probe,_,row=line.partition("\t")
            name=annotation[probe.strip('"')]
            if name in markers:
                x=np.fromstring(row,sep="\t")
                assert len(x)==len(allkeys)
                d[name]=x[pos]
    X=np.stack([d[k] for k in markers],axis=1)
    Y=B[[idx[k] for k in linked]]
    passed=np.count_nonzero(abs(X-Y)>.000501,axis=1)<=25
    matched.update(k for k,ok in zip(linked,passed) if ok and k in pool)
    for flag in [1,0]:
        ix=np.array(list(linked.values()))==flag
        r=evaluate_paired_concordance(X[ix],Y[ix])
        assert r["paired_approx_matches"]==passed[ix].sum()
        print("pair",i,flag,ix.sum(),passed[ix].sum(),r["rolled_neg_ctrl_approx_matches"],round(r["min_row_pearson"],5),flush=True)
    if i==0:
        print("early confirmed",Counter((y[lookup[k]],figo[lookup[k]].split(": ")[1],bool(ok)) for k,ok in zip(linked,passed) if k in early))
    print("discordant",i,Counter((labels[idx[k]],bool(ok)) for k,ok in zip(linked,passed) if linked[k]==0 and labels[idx[k]]=="breast cancer"))
print("distinct",len(matched),Counter(next(iter(pool[k])) for k in matched))
