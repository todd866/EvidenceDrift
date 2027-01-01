"""Exploratory family-level calibration. Use the same inputs as genevotes.py."""

from contextlib import redirect_stdout
import io
import numpy as np

with redirect_stdout(io.StringIO()):
    import genevotes as v


def evaluate(log, raw, time, event, seed, strata=None):
    rng = np.random.default_rng(seed)
    masks = np.vstack([log[v.g.win], raw[v.g.win]])
    split = np.split(masks, 2)
    for a in split:
        eig = np.linalg.eigvalsh(np.corrcoef(a))
        print(
            "participation ratio, first fraction",
            eig.sum() ** 2 / (eig @ eig),
            eig[-1] / eig.sum(),
        )
    blocks = (
        [np.arange(len(time))]
        if strata is None
        else [np.flatnonzero(strata == s) for s in np.unique(strata)]
    )
    result = []
    for j in range(5000):
        ix = np.arange(len(time))
        if j:
            for b in blocks:
                ix[b] = rng.permutation(b)
        z = v.g.zscores(time[ix], event[ix], masks, strata).reshape(2, 199)
        result.append(np.stack([(z > v.threshold).sum(1), (z < -v.threshold).sum(1)]))
    return np.asarray(result)


def report(a):
    worst = a[1:].max(axis=(1, 2))
    for i, label in enumerate(["log", "raw"]):
        for j, sign in enumerate(["same", "reverse"]):
            obs = a[0, j, i]
            null = a[1:, j, i]
            print(
                label,
                sign,
                obs,
                "mean,var/independent variance,95th,99th,hits,max hits",
                null.mean(),
                null.var() / (199 * 0.025 * 0.975),
                *np.quantile(null, [0.95, 0.99]),
                sum(null >= obs),
                sum(worst >= obs)
            )


mainz = evaluate(v.m, v.raw, v.t, v.e, 191)
rot = evaluate(v.r, v.rr, v.rt, v.revent, 192)
er = evaluate(v.r, v.rr, v.rt, v.revent, 193, v.er)
assert mainz[0, :, 0].tolist() == [9, 0]
assert rot[0].tolist() == [[11, 4], [47, 14]]
assert er[0, 1, 0] == 47
for name, a in [("Mainz", mainz), ("Rotterdam", rot), ("Rotterdam within ER", er)]:
    print(name)
    report(a)
both = np.maximum(mainz.max(axis=(1, 2)), rot.max(axis=(1, 2)))
assert both[0] == 47
print("two cohort max", sum(both[1:] >= 47), len(both) - 1)
