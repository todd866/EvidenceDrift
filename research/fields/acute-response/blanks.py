"""One public raw file per date per series. GSE112264 then GSE164174."""
import sys, gzip, hashlib, urllib.request, re, time
from collections import defaultdict,Counter
from pathlib import Path
import numpy as np
def sha(b): return hashlib.sha256(b).hexdigest()
def fetch(path,idx,cache):
    assert sha(Path(path).read_bytes())==["d4d43c2309abba7eac194827f651b02bc747b9e0d243c801dd866d4d3e447c91",
                                          "a456c526585e3e96c7a0c611863658fb42f27f97fea6786e9a92f1acd84d835e"][idx]
    with gzip.open(path,"rt") as f:
        for line in f:
            if line.startswith("!Sample_characteristics_ch1") and "disease state:" in line:
                labels=line.strip().replace('"','').split("\t")[1:]
            if line.startswith("!Sample_supplementary_file"):
                urls=line.strip().replace('"','').split("\t")[1:]
                break
    bydate=defaultdict(list)
    for label,url in zip(labels,urls,strict=True):
        g=label.split(": ")[-1]
        if g not in (["Prostate Cancer","Negative prostate biopsy"],["Gastric Cancer","Non-cancer A","Non-cancer B","Non-cancer C"])[idx]: continue
        assert url.startswith("ftp://ftp.ncbi.nlm.nih.gov/geo/samples/")
        day=re.search(r"_Cell[1-4]_(\d{8})_",url)[1]
        bydate[day].append((g,url.replace("ftp:","https:")))
    assert len(bydate)==[28,131][idx]
    for day,choices in sorted(bydate.items()):
        g,url=min(choices,key=lambda v:sha(v[1].encode()))
        fp=cache/sha(url.encode())
        if not fp.exists():
            for attempt in range(4):
                try:
                    with urllib.request.urlopen(url,timeout=20) as response:
                        body=response.read()
                    gzip.decompress(body)
                    fp.write_bytes(body)
                    break
                except OSError:
                    if attempt==3: raise
                    time.sleep(2**attempt)
            time.sleep(.45)
        raw=gzip.decompress(fp.read_bytes())
        lines=raw.decode("latin1").splitlines()
        assert lines[7].startswith("Cell\tBlock") and len(lines)==3208
        vals=defaultdict(list)
        for line in lines[8:]:
            x=line.split("\t")
            if x[4] in ["BLANK","No Probe","Negative Control 1"]:
                vals[x[4]].append((float(x[6]),float(x[8])))
        assert [len(vals[k]) for k in ["BLANK","No Probe","Negative Control 1"]]==[320,85,16]
        features=[v for k in ["BLANK","No Probe","Negative Control 1"] for v in np.median(vals[k],axis=0)]
        yield (g,day,np.array(features),sha(raw))
cache=Path(sys.argv[3])
cache.mkdir(exist_ok=True)
groups=[list(fetch(p,i,cache)) for i,p in enumerate(sys.argv[1:3])]
print([len(group) for group in groups])
print(sha("".join(row[3] for group in groups for row in group).encode()))
assert sha("".join(row[3] for group in groups for row in group).encode())=="5d2501d1be606d4df3547ada97b9c169980392f962a168895e1c7364f501de12"

import numpy as np


def leave_pair_out_ranking(X: np.ndarray, y: np.ndarray) -> tuple[float, np.ndarray]:
    """Leakage-free leave-one-case-day & one-control-day-out paired ranking.

    Parameters
    ----------
    X : np.ndarray, shape (n, p)
        Finite technical feature matrix, one row per day.
    y : np.ndarray, shape (n,)
        Binary labels (1 = case day, 0 = control day).

    Returns
    -------
    pair_auc : float
        Leave-pair-out pair AUC (with 0.5 credit for ties) for nearest centroid
        fitted after scaling each column by its training SD (excluding zero-variance columns).
    univariate_auc : np.ndarray, shape (p,)
        Leave-pair-out pair AUC (with 0.5 credit for ties) for each feature
        ranked by the sign of its training-fold mean difference (case - control).
    """
    X = np.asarray(X, dtype=np.float64)
    y = np.asarray(y)
    if X.ndim != 2 or y.ndim != 1 or X.shape[0] != y.shape[0]:
        raise ValueError("X must be 2D (n, p) and y must be 1D (n,).")
    if not np.all(np.isfinite(X)):
        raise ValueError("X must contain only finite values.")
    if not np.all((y == 0) | (y == 1)):
        raise ValueError("y must be binary (0/1).")

    pos_idx = np.flatnonzero(y == 1)
    neg_idx = np.flatnonzero(y == 0)
    if len(pos_idx) < 2 or len(neg_idx) < 2:
        raise ValueError("At least 2 case days and 2 control days are required.")

    n, p = X.shape
    n_pairs = len(pos_idx) * len(neg_idx)
    nc_wins = 0.0
    uni_wins = np.zeros(p, dtype=np.float64)
    mask = np.ones(n, dtype=bool)

    for i in pos_idx:
        for j in neg_idx:
            mask[i] = False
            mask[j] = False

            X_tr = X[mask]
            y_tr = y[mask]

            mu1 = X_tr[y_tr == 1].mean(axis=0)
            mu0 = X_tr[y_tr == 0].mean(axis=0)
            non_const = X_tr.max(axis=0) > X_tr.min(axis=0)
            diff_mu = np.where(non_const, mu1 - mu0, 0.0)
            diff_x = X[i] - X[j]

            uni_score = np.sign(diff_mu) * diff_x
            uni_wins += (uni_score > 0) + 0.5 * (uni_score == 0)

            std = X_tr.std(axis=0, ddof=1)
            valid = non_const & (std > 0) & np.isfinite(std)
            if np.any(valid):
                # Equivalent to (||x_i - c_0||^2 - ||x_i - c_1||^2) - (||x_j - c_0||^2 - ||x_j - c_1||^2) > 0
                margin = float(np.dot(diff_mu[valid] / std[valid], diff_x[valid] / std[valid]))
            else:
                margin = 0.0

            if margin > 0:
                nc_wins += 1.0
            elif margin == 0:
                nc_wins += 0.5

            mask[i] = True
            mask[j] = True

    return nc_wins / n_pairs, uni_wins / n_pairs

for rows in groups:
    X=np.stack([r[2] for r in rows])
    y=np.array([int(r[0].endswith("Cancer")) for r in rows])
    print(y.sum(),len(y)-y.sum(),leave_pair_out_ranking(X,y))
    print(np.median(X[y==1],0),np.median(X[y==0],0))
sub=[r for r in groups[1] if r[0]=="Non-cancer B"]
print("B years",Counter(r[1][:4] for r in sub))
print(leave_pair_out_ranking(np.stack([r[2] for r in sub]),np.array([int(r[1][:4]=="2016") for r in sub])))
