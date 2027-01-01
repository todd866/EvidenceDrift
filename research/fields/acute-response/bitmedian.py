import contextlib, io, numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import bitreplay as b
b.weights = {k: w.astype(float) for k, w in b.weights.items()}
grid = np.unique(np.r_[0, b.haz[0][0], b.haz[1][0]]).astype(float)


def curves(z):
    near = []
    first = []
    S = []
    for i, (t, h) in enumerate(b.haz):
        surv = np.exp(-np.outer(np.exp(b.forward(z, i)), h))
        near.append(t[np.argmin(abs(surv - 0.5), axis=1)])
        first.append(
            np.where(surv[:, -1] > 0.5, np.inf, t[np.argmax(surv <= 0.5, axis=1)])
        )
        S.append(
            np.column_stack((np.ones(len(z)), surv))[
                :, np.searchsorted(t, grid, side="right")
            ]
        )
        last = b.t[(b.X[:, 0] == i) & b.e].max()
        assert t[np.argmax(h)] == last and t[-1] == 84
        assert not np.any(surv == 0.5)
        print("arm, last event", i, last)
    return np.array(near), np.array(first), np.array(S)


z = b.design(b.Z, b.Z)
near, first, S = curves(z)
pos = near[1] > near[0]
assert np.array_equal(pos, b.ref > 0) and not (near[0] == near[1]).any()
assert (np.diff(S, axis=2) <= 0).all()
both = np.isinf(first).all(0)
later = first[1] > first[0]
flip = (pos != later) & ~both
assert (both.sum(), pos.sum(), pos[both].sum(), flip.sum()) == (88, 572, 0, 5)
assert np.all(np.isinf(first[1, flip]) & ~pos[flip])
print("both missing, unique differences", np.unique(near[1, both] - near[0, both]))
assert np.unique(near[1, both] - near[0, both]).size == 1
for i in (True, False):
    for j in (True, False):
        ix = (np.isfinite(first[0]) == i) & (np.isfinite(first[1]) == j)
        print(
            "crossings, count, nearest yes, ordered yes",
            i,
            j,
            ix.sum(),
            pos[ix].sum(),
            later[ix].sum() if i or j else None,
        )
d = S[1] - S[0]
area = d[:, :-1] @ np.diff(grid)
for m in (both, flip):
    assert (d[m, -1] > 0).all() and (area[m] > 0).all()
    print(
        "count, area percentiles, treated, events",
        m.sum(),
        np.percentile(area[m], [0, 50, 100]),
        b.Z[m, 0].sum(),
        b.v[m].sum(),
    )
from scipy.stats import logrank, CensoredData


def pval(yes, keep):
    ma = yes == b.Z[:, 0]

    def dat(mask):
        return CensoredData.right_censored(b.u[mask], ~b.v[mask])

    r = logrank(dat(ma & keep), dat(~ma & keep))
    print(sum(keep), sum(yes & keep), sum(ma & keep), r.statistic, r.pvalue)


allrows = np.ones(len(pos), bool)
pval(pos, allrows)
pval(pos, ~both)
pval(first[1] > first[0], ~both)
pval(pos | both, allrows)
pval(pos | both | flip, allrows)
pval(np.ones(len(pos), bool), allrows)
b.weights = {k: w.astype("f4") for k, w in b.weights.items()}
n, f, _ = curves(z.astype("f4"))
assert np.array_equal(n[1] > n[0], pos)
assert np.array_equal(np.isfinite(first), np.isfinite(f))
assert np.array_equal(f[1] > f[0], later)
