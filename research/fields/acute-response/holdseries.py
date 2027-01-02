"""Frozen cross-series replay. Supply the three matrices in SERUMLINKS order."""
from pathlib import Path
from hashlib import sha256
import numpy as np
import sys
source = Path(__file__).with_name("serumlinks.py").read_bytes()
assert sha256(source).hexdigest()=="5976da67d536ff6de4b6d047fdd4ea6ca36e9e3c9c0b5ce119a36ba16016be72"
exec(source.decode().split("from pathlib import Path")[0])
a,la,_,ia,_,ka=read(sys.argv[1],0)
b,lb,_,ib,_,kb=read(sys.argv[2],1)
c,_,_,ic,_,kc=read(sys.argv[3],2)
assert ka==kb==kc and not set(ia).intersection(ib+ic)
with gzip.open(sys.argv[3],"rt") as src:
    lc=np.array([x.split(" [")[0] for x in next(line for line in src if line.startswith("!Sample_title")).strip().replace('"','').split("\t")[1:]])
mb,mc=match(a,b),match(a,c)
drop={i for i,j in mb}|{i for i,j in mc}
keep=~np.isin(np.arange(len(a)),list(drop))
print("removed",len(mb),len(mc),len(drop),"training",Counter(map(str,la[keep])))
keep=~np.isin(np.arange(len(a)),[i for i,j in mb])
new=~np.isin(np.arange(len(c)),[j for i,j in mc]) & ~np.isin(ic,ib)
cancers=sorted(x for x,n in Counter(la).items() if n>=80 and x!="non-Cancer")
assert len(cancers)==9
from scipy.stats import rankdata
def auc(p,n):
    return (rankdata(np.r_[p,n])[:len(p)].sum()-len(p)*(len(p)+1)/2)/(len(p)*len(n))
def evaluate(a, la, b, lb):
    m = len(cancers)
    assert m == 9

    ra = a[la == "non-Cancer"]
    rb = b[lb == "Non-cancer control"]
    assert len(ra) >= 2 and len(rb) >= 1

    rmu, rv = ra.mean(0), ra.var(0)
    n_a = np.empty(m, dtype=np.int64)
    mus = np.empty((m, a.shape[1]), dtype=float)
    vs = np.empty((m, a.shape[1]), dtype=float)
    for t, c in enumerate(cancers):
        xs = a[la == c]
        n_a[t] = len(xs)
        mus[t], vs[t] = xs.mean(0), xs.var(0)

    v_own = 0.5 * (vs + rv)
    W = ((mus - rmu) / np.where(v_own > 0, v_own, 1.0)).T
    un = np.linalg.norm(W, axis=0)
    assert (un > 0).all()
    U = W / un
    C = U.sum(1, keepdims=True) - U
    cn = np.linalg.norm(C, axis=0)
    assert (cn > 0).all()
    Ch = C / cn
    V = U - Ch * (U * Ch).sum(0)

    idx_b = [np.flatnonzero(lb == c) for c in cancers]
    n_b = np.array([len(ix) for ix in idx_b], dtype=np.int64)
    assert (n_b > 0).all()
    offsets = np.cumsum(np.r_[0, n_b])
    N_c = int(offsets[-1])

    Bc = b[np.concatenate(idx_b)]
    S_raw, S_res = Bc @ U, Bc @ V
    R_raw, R_res = rb @ U, rb @ V

    rng = np.random.default_rng(113486)
    B = 2000
    M = np.empty((B, N_c), dtype=float)
    row_off = np.arange(B)[:, None]
    for t in range(m):
        nt = int(n_b[t])
        flat = rng.integers(0, nt, size=(B, nt)) + row_off * nt
        M[:, offsets[t]:offsets[t + 1]] = np.bincount(flat.ravel(), minlength=B * nt).reshape(B, nt)

    def auc_1d(pos, neg):
        ns = np.sort(neg)
        return float(
            (np.searchsorted(ns, pos, "left").sum() + np.searchsorted(ns, pos, "right").sum())
            / (2.0 * pos.size * neg.size)
        )

    raw_oth = np.empty(m, dtype=float)
    res_oth = np.empty(m, dtype=float)
    raw_ref = np.empty(m, dtype=float)
    res_ref = np.empty(m, dtype=float)
    boot_delta = np.empty((m, B), dtype=float)

    for t in range(m):
        sl = slice(int(offsets[t]), int(offsets[t + 1]))
        other = np.ones(N_c, dtype=bool)
        other[sl] = False

        pr, nr = S_raw[sl, t], S_raw[other, t]
        pv, nv = S_res[sl, t], S_res[other, t]
        W_raw = (pr[:, None] > nr) + 0.5 * (pr[:, None] == nr)
        W_res = (pv[:, None] > nv) + 0.5 * (pv[:, None] == nv)

        raw_oth[t] = W_raw.mean()
        res_oth[t] = W_res.mean()
        boot_delta[t] = np.einsum(
            "bi,ij,bj->b", M[:, sl], W_res - W_raw, M[:, other], optimize=True
        ) / (int(n_b[t]) * (N_c - int(n_b[t])))

        raw_ref[t] = auc_1d(pr, R_raw[:, t])
        res_ref[t] = auc_1d(pv, R_res[:, t])

    macro_boot = boot_delta.mean(0)
    ci_macro = np.percentile(macro_boot, [2.5, 97.5])
    ci_per = np.percentile(boot_delta, [2.5, 97.5], axis=1).T

    for i,name in enumerate(cancers):
        print(name,n_a[i],n_b[i],raw_oth[i],res_oth[i],ci_per[i],raw_ref[i],res_ref[i])
    print("macro",raw_oth.mean(),res_oth.mean(),ci_macro,raw_ref.mean(),res_ref.mean())
    return U.T,V.T

U,V=evaluate(a[keep],la[keep],b,lb)
for name,u,v in zip(cancers,U,V):
    s=b@np.stack([u,v],1)
    print(name,[round(auc(t[lb==name],t[(lb!=name)&np.isin(lb,cancers)]),5) for t in s.T])
    if name=="Hepatocellular Carcinoma":
        scores=c@np.stack([u,v],1)
        for group in ["Non-cancer 1","Non-cancer 2","Non-cancer 3","Liver Cirrhosis","Chronic hepatitis"]:
            h=new & (lc=="HCC")
            n=new & (lc==group)
            print(group,h.sum(),n.sum(),[round(float(auc(t[h],t[n])),5) for t in scores.T])



assert hashlib.sha256(Path(sys.argv[4]).read_bytes()).hexdigest()=="7432f3459d1ed411fe06e49de501370fab9368e6df9e6768c2567e0cbf1bfb8f"
probe={}
for l in Path(sys.argv[4]).read_text().splitlines():
    if l.startswith("MIMAT"):
        mid,_,name=l.split("\t")[:3]
        probe[name.removeprefix("hsa-miR-")]=mid
hcc={"320b":.200683,"6724-5p":1.83536,"6877-5p":.917188,"4448":-.180267,
     "4749-5p":-1.06578,"663a":.81661,"4651":-1.2972,"6885-5p":.400051}

published=sum(v*c[:,kc.index(probe[k])] for k,v in hcc.items())-17.7924
for group in ["Non-cancer 1","Non-cancer 2","Non-cancer 3","Liver Cirrhosis","Chronic hepatitis"]:
    n=new & (lc==group)
    print(group,"published",auc(published[h],published[n]),"positive",sum(published[n]>=0),
          "NC1 vs group",[auc(t[new & (lc=="Non-cancer 1")],t[n]) for t in [*scores.T,published]])
print("published HCC+", sum(published[h]>=0))
