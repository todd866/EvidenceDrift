"""Fixed-target profile replay. Same first two inputs as serumlinks.py."""
import numpy as np
from pathlib import Path
import sys
from hashlib import sha256

# Reuse only the checked input and matching functions in the sibling audit.
source = Path(__file__).with_name("serumlinks.py").read_bytes()
assert sha256(source).hexdigest()=="5976da67d536ff6de4b6d047fdd4ea6ca36e9e3c9c0b5ce119a36ba16016be72"
exec(source.decode().split("from pathlib import Path")[0])
a,la,ca,ia,_,ka=read(sys.argv[1],0)
b,lb,cb,ib,sb,kb=read(sys.argv[2],1)
assert ka==kb and not set(ia)&set(ib)
mb=match(a,b)
assert len(mb)==135 and all(ca[i]==cb[j] for i,j in mb)

from scipy.spatial.distance import cdist

def paired_leakage_experiment(a, la, b, lb, mb, n_reps=100, train_pos=None, train_neg=None, seed=0, shuffle=False):
    import numpy as np
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    la, lb = np.asarray(la), np.asarray(lb)
    assert a.ndim == 2 and b.ndim == 2 and a.shape[1] == b.shape[1] == 2565
    assert len(la) == len(a) and len(lb) == len(b) and np.isfinite(a).all() and np.isfinite(b).all() and n_reps >= 1
    assert len(mb) == len({i for i, _ in mb}) == len({j for _, j in mb})
    pos_pairs = sorted((i, j) for i, j in mb if la[i] == "Ovarian Cancer" and lb[j] == "Ovarian Cancer")
    neg_pairs = sorted((i, j) for i, j in mb if la[i] == "non-Cancer" and lb[j] == "Non-cancer control")
    mp, mn = len(pos_pairs), len(neg_pairs)
    assert mp == 33 and mn == 44
    matched_a = {i for i, _ in mb}
    pos_m = np.array([i for i, _ in pos_pairs], dtype=int)
    neg_m = np.array([i for i, _ in neg_pairs], dtype=int)
    pos_u = np.array([i for i in np.flatnonzero(la == "Ovarian Cancer") if i not in matched_a], dtype=int)
    neg_u = np.array([i for i in np.flatnonzero(la == "non-Cancer") if i not in matched_a], dtype=int)
    n_pos = (mp + len(pos_u)) // 2 if train_pos is None else int(train_pos)
    n_neg = (mn + len(neg_u)) // 2 if train_neg is None else int(train_neg)
    assert mp <= n_pos <= len(pos_u) and mn <= n_neg <= len(neg_u)
    x_te = np.vstack([b[[j for _, j in pos_pairs]], b[[j for _, j in neg_pairs]]])
    xp = a[np.concatenate([pos_m, pos_u])]
    xn = a[np.concatenate([neg_m, neg_u])]

    def auc(scores):
        s_pos, s_neg = scores[:mp, None], scores[None, mp:]
        return float(((s_pos > s_neg) + 0.5 * (s_pos == s_neg)).mean())
    def fit_score(pi, ni):
        x1, x0 = xp[pi], xn[ni]
        m1, m0 = x1.mean(axis=0), x0.mean(axis=0)
        var = (((x1 - m1) ** 2).sum(axis=0) + ((x0 - m0) ** 2).sum(axis=0)) / (len(pi) + len(ni) - 2)
        s_dc = (x_te - 0.5 * (m1 + m0)) @ ((m1 - m0) / np.maximum(var, 1e-12))
        s_1nn = dn[:, ni].min(axis=1) - dp[:, pi].min(axis=1)
        return auc(s_dc), auc(s_1nn)
    def summarize(vals):
        q = np.quantile(vals, [0.05, 0.25, 0.5, 0.75, 0.95])
        sd = float(vals.std(ddof=1)) if len(vals) > 1 else 0.0
        return {
            "mean": float(vals.mean()), "sd": sd, "min": float(vals.min()),
            "q05": float(q[0]), "q25": float(q[1]), "median": float(q[2]),
            "q75": float(q[3]), "q95": float(q[4]), "max": float(vals.max()),
        }
    rng = np.random.default_rng(seed)
    res = {k: np.empty((2, n_reps), dtype=float) for k in ("diagonal_centroid", "knn_1")}
    idx_mp, idx_mn = np.arange(mp), np.arange(mn)
    # Precompute distances once. When shuffling labels, permute the
    # matched training profiles and their validation twins together.
    twins = np.vstack([xp[:mp],xn[:mn]])
    distances = cdist(x_te, np.vstack([twins, xp[mp:], xn[mn:]]))
    original = x_te.copy()
    noise = np.random.default_rng(seed+1)
    for rep in range(n_reps):
        order = noise.permutation(mp+mn) if shuffle else np.arange(mp+mn)
        x_te = original[order]
        xp[:mp],xn[:mn] = twins[order[:mp]],twins[order[mp:]]
        dp = distances[np.ix_(order,np.r_[order[:mp],np.arange(mp+mn,len(xp)+mn)])]
        dn = distances[np.ix_(order,np.r_[order[mp:],np.arange(len(xp)+mn,distances.shape[1])])]
        up = mp + rng.choice(len(pos_u), size=n_pos, replace=False)
        un = mn + rng.choice(len(neg_u), size=n_neg, replace=False)
        lp = np.concatenate([idx_mp, up[mp:]])
        ln = np.concatenate([idx_mn, un[mn:]])
        res["diagonal_centroid"][0, rep], res["knn_1"][0, rep] = fit_score(lp, ln)
        res["diagonal_centroid"][1, rep], res["knn_1"][1, rep] = fit_score(up, un)
    models = {}
    for name, arr in res.items():
        diff = arr[0] - arr[1]
        models[name] = {
            "leaked": summarize(arr[0]), "clean": summarize(arr[1]),
            "delta": {**summarize(diff), "frac_positive": float((diff > 0).mean())},
        }
    return {
        "seed": int(seed), "n_reps": int(n_reps),
        "n_test": {"pos": mp, "neg": mn}, "n_train": {"pos": n_pos, "neg": n_neg},
        "models": models,
    }

for shuffle in (False,True):
    r=paired_leakage_experiment(a,la,b,lb,mb,seed=106817,shuffle=shuffle)
    print(shuffle, r["n_train"])
    for model,m in r["models"].items():
        for arm,v in m.items():
            print(model,arm,*[round(v[k],5) for k in ("mean","q05","q95")],v.get("frac_positive",""))

# Decompose the no-overlap comparison. Same fitted model and target
# positives, replacing only the negative group with unused profiles.
from scipy.stats import rankdata
from collections import Counter
import re
def comp(p,n):
    return (rankdata(np.r_[p,n])[:len(p)].sum()-len(p)*(len(p)+1)/2)/(len(p)*len(n))
rng = np.random.default_rng(106817)
mids = {i for i,j in mb}
trainable = np.array([i not in mids for i in range(len(la))])
P = np.flatnonzero((la=="Ovarian Cancer") & trainable)
N = np.flatnonzero((la=="non-Cancer") & trainable)
bp = np.array([j for i,j in sorted(mb) if la[i]=="Ovarian Cancer"])
bn = np.array([j for i,j in sorted(mb) if la[i]=="non-Cancer"])
sources = np.array([re.sub(r"\d+","",s) for s in ca])
print("control groups",Counter(sources[i] for i,j in mb if la[i]=="non-Cancer"))
ben = la=="Benign Ovarian Disease"
border = la=="Borderline Ovarian Tumor"
print("all controls",Counter(sources[N]))
prefixes=Counter(sources[i] for i,j in mb if la[i]=="non-Cancer")
ap=np.array([i for i,j in sorted(mb) if la[i]=="Ovarian Cancer"])
an=np.array([i for i,j in sorted(mb) if la[i]=="non-Cancer"])
series=[]
mix=[]
for rep in range(100):
    ip=rng.choice(P,160,replace=False)
    inn=rng.choice(N,1379,replace=False)
    u,v=a[ip],a[inn]
    pooled=((u-u.mean(0))**2).sum(0)+((v-v.mean(0))**2).sum(0)
    w=(u.mean(0)-v.mean(0))/np.maximum(pooled/1537,1e-12)
    va,vb=a@w,b@w
    hp=va[np.setdiff1d(P,ip)]
    hn=va[np.setdiff1d(N,inn)]
    available=np.setdiff1d(N,inn)
    mix.append([sum(n*comp(vb[bp],va[available[sources[available]==label]]) for label,n in prefixes.items())/len(bn),
                comp(va[ap],va[an])])
    series.append([[comp(pos,neg) for neg in (vb[bn],hn,va[ben],va[border])] for pos in (vb[bp],hp)])
print("fixed and unused positives vs four negatives",np.mean(series,axis=0))
print("control-prefix standardized and discovery-copy scores",np.mean(mix,axis=0))
