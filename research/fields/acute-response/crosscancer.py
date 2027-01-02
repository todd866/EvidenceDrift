"""Cross-cancer check on GSE106817. One input, its compressed matrix."""
import sys,gzip,hashlib
import numpy as np

def multi_cancer_eval(X, disease, runs, seed=106817):
    import numpy as np
    X = np.asarray(X, dtype=float)
    disease, runs = np.asarray(disease, dtype=str), np.asarray(runs, dtype=str)
    assert X.ndim == 2 and len(X) == len(disease) == len(runs) and np.isfinite(X).all()
    excl = {"non-Cancer", "Benign Ovarian Disease", "Borderline Ovarian Tumor", "OV_others"}
    labs, cnts = np.unique(disease, return_counts=True)
    cancers = [str(l) for l, c in zip(labs, cnts) if str(l) not in excl and c >= 80]
    m, p = len(cancers), X.shape[1]
    assert m == 9
    masks = np.array([disease == c for c in cancers])
    ref, ben = disease == "non-Cancer", disease == "Benign Ovarian Disease"
    ov = cancers.index("Ovarian Cancer") if "Ovarian Cancer" in cancers else -1
    _, blocks = np.unique(runs, return_inverse=True)
    fold = np.random.default_rng(seed).permutation(blocks.max() + 1)[blocks] % 5
    g, oth_r, cmp_t, ben_t = np.zeros((m, m, 2)), np.zeros((m, 2)), np.zeros((2, m, m, 2)), np.zeros((2, 2))
    wp = lambda c, r: ((np.searchsorted(r, c, "left").sum() + np.searchsorted(r, c, "right").sum()) / 2, c.size * r.size) if c.size and r.size else (0.0, 0.0)
    energies=[]
    residual=np.zeros((m,3,2))
    for f in range(5):
        tr, te = fold != f, fold == f
        xr = X[tr & ref]
        if not te.any() or len(xr) < 2: continue
        rmu, rv = xr.mean(0), xr.var(0)
        ns, mus, vs = np.zeros(m, np.int64), np.zeros((m, p)), np.zeros((m, p))
        for s in range(m):
            xs = X[tr & masks[s]]
            if len(xs): ns[s], mus[s], vs[s] = len(xs), xs.mean(0), xs.var(0)
        tot, sx = int(ns.sum()), (ns[:, None] * mus).sum(0)
        no, tot_mu = tot - ns, sx / max(tot, 1)
        mu_o = (sx - ns[:, None] * mus) / np.maximum(no[:, None], 1)
        ss = ns[:, None] * (vs + (mus - tot_mu) ** 2)
        v_o = np.maximum((ss.sum(0) - ss) / np.maximum(no[:, None], 1) - (mu_o - tot_mu) ** 2, 0.0)
        v_own, v_oth = 0.5 * (vs + rv), 0.5 * (v_o + rv)
        W = np.hstack([((mus - rmu) / np.where(v_own > 0, v_own, 1.0)).T,
                       ((mu_o - rmu) / np.where(v_oth > 0, v_oth, 1.0)).T])
        # Geometry of unit weight directions. Remove the common direction
        # estimated from the other eight cancer-specific weight vectors.
        U=W[:,:m]/np.linalg.norm(W[:,:m],axis=0)
        energies.append(np.linalg.eigvalsh(U.T@U)[-1]/m)
        C=U.sum(1,keepdims=True)-U
        V=U-C*(U*C).sum(0)/(C*C).sum(0)
        projected=X[te]@V
        for t in range(m):
            held=masks[t,te]
            for jj,negative in enumerate((ref[te],masks[:,te].any(0)&~held,ben[te])):
                residual[t,jj]+=wp(projected[held,t],np.sort(projected[negative,t]))
        ok = np.r_[ns >= 2, no >= 2]
        S, te_ref, te_ben, te_m = X[te] @ W, ref[te], ben[te], masks[:, te]
        if te_ref.any():
            for s in range(m):
                if ok[s]:
                    rr = np.sort(S[te_ref, s])
                    for t in range(m): g[s, t] += wp(S[te_m[t], s], rr)
                if ok[m + s]: oth_r[s] += wp(S[te_m[s], m + s], np.sort(S[te_ref, m + s]))
        for t in range(m):
            if not te_m[t].any(): continue
            for k in (0, 1):
                col = k * m + t
                if not ok[col]: continue
                c = S[te_m[t], col]
                for j in range(m):
                    if j != t: cmp_t[k, t, j] += wp(c, np.sort(S[te_m[j], col]))
                if t == ov: ben_t[k] += wp(c, np.sort(S[te_ben, col]))
    div = lambda a: np.divide(a[..., 0], a[..., 1], out=np.full(a.shape[:-1], np.nan), where=a[..., 1] > 0)
    gen, oth_ref, pool, pair = div(g), div(oth_r), div(cmp_t.sum(2)), div(cmp_t)
    ok_p = cmp_t[..., 1] > 0
    macro = div(np.stack([np.where(ok_p, pair, 0.0).sum(2), ok_p.sum(2)], -1))
    ben_auc, fmt = div(ben_t), lambda v: f"{v:5.3f}" if np.isfinite(v) else "  nan"
    assert np.isfinite(gen).all()
    print("off diagonal range", gen[~np.eye(m,dtype=bool)].min(),gen[~np.eye(m,dtype=bool)].max())
    print("first eigenvalue share",np.round(energies,4),"residual vs ref and other cancers and benign ovarian",div(residual).round(4))
    print("off-diagonal >= 0.90",np.sum((gen>=.9)&~np.eye(m,dtype=bool)))
    print(f"{'target':<24} {'own:ref':>7} {'pool':>6} {'macro':>6} {'ben':>6} | {'oth:ref':>7} {'pool':>6} {'macro':>6} {'ben':>6}")
    for t, name in enumerate(cancers):
        b0, b1 = (fmt(ben_auc[0]), fmt(ben_auc[1])) if t == ov else ("-", "-")
        print(f"{name[:24]:<24} {fmt(gen[t, t]):>7} {fmt(pool[0, t]):>6} {fmt(macro[0, t]):>6} {b0:>6} | {fmt(oth_ref[t]):>7} {fmt(pool[1, t]):>6} {fmt(macro[1, t]):>6} {b1:>6}")
    print("\nOff-diagonal generalization (row=train vs ref, col=target vs ref):")
    print(f"{'train/target':<20}" + "".join(f"{c[:8]:>9}" for c in cancers))
    for s, name in enumerate(cancers):
        print(f"{name[:20]:<20}" + "".join(f"{'-' if s == t else fmt(gen[s, t]):>9}" for t in range(m)))

with open(sys.argv[1],"rb") as f:
    assert hashlib.file_digest(f,"sha256").hexdigest()=="58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2"
rows=[]
with gzip.open(sys.argv[1],"rt") as f:
    for line in f:
        tag=line.partition("\t")[0].strip('"')
        if tag=="!Sample_description":
            v=line.strip().replace('"','').split("\t")[1:]
            if "Ovarian Cancer" in v: disease=v
            if "_Cell" in line: runs=[s.split("_Cell")[0] for s in v]
        if tag.startswith("MIMAT"): rows.append(np.fromstring(line.partition("\t")[2],sep="\t"))
X=np.array(rows).T
assert X.shape==(4046,2565) and len(set(runs))==1757
multi_cancer_eval(X,disease,runs)
