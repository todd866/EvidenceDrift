"""Distance-window checks of previously screened simulated histories."""

from concurrent.futures import ThreadPoolExecutor
import sys
import numpy as np
from ustjoint import select, windows
from ustsites import Panel, layout, ancestry, calls, dosage, D
from ustspan import curvature
from ustplot import panels, fit
from ustpair import CUT


def rates(x, Y):
    r = np.arange(1, 901)
    A = np.exp(-x[:, None] * r)
    A -= A.mean(axis=0)
    return r[
        ((Y - Y.mean(axis=1, keepdims=True)) @ (A / np.linalg.norm(A, axis=0))).argmax(
            axis=1
        )
    ]


def summary(Y):
    curves = Y - Y.mean(axis=1, keepdims=True)
    pair = np.exp(-D[:, None] * np.array([21.8, 206]))
    pair -= pair.mean(axis=0)
    coef = curves @ np.linalg.pinv(pair).T
    e = curves - coef @ pair.T
    r2 = 1 - np.sum(e**2, axis=1) / np.sum(curves**2, axis=1)
    rho = np.sum(e[:, 1:] * e[:, :-1], axis=1) / np.sum(e**2, axis=1)
    path = []
    for cm in [1, 2, 4, 6, 8, 10]:
        m = D <= 0.01 * cm + 1e-10
        path.append(rates(D[m], curves[:, m]))
    return np.column_stack([*path, r2, rho])


def report(path, lib, pdf):
    _, lengths, pos = layout(path)
    panel = Panel(pos, lib)
    _, raw, _, _ = list(panels(pdf))[-1]
    for seed in [5412, 85412, 85413, 85414]:
        batch(panel, raw, lengths, pos, seed)


def batch(panel, raw, lengths, pos, seed):
    print("seed", seed, flush=True)
    rng = np.random.default_rng(seed)
    samples = [ancestry(rng, lengths, 111, 111, 0) for _ in range(2000)]
    _, ok, n = select([lens[lens > CUT] - CUT for _, lens in samples])
    ids = np.flatnonzero(ok)

    def one(j):
        g = dosage(samples[j][0], pos)
        u = np.random.default_rng([seed + 11, 0, j]).random((2, len(pos)))
        return panel.cov(calls(g, u))

    with ThreadPoolExecutor(max_workers=4) as pool:
        Y = np.vstack([raw, *pool.map(one, ids)])
    c = curvature(windows(D), windows(Y))
    out = summary(Y)
    which = np.flatnonzero(c >= c[0])
    short = out[:, 0] >= out[0, 0]
    full = (out[:, 5] >= 80) & (out[:, 5] <= 105)
    count = np.r_[True, (n[ids] >= 111) & (n[ids] <= 140)]
    curved = c >= c[0]
    print(
        "segment passes, short, curved, curved+short, curved+full, curved+full+short, all with n"
    )
    print(
        *(
            u[1:].sum()
            for u in [
                np.ones(len(out), bool),
                short,
                curved,
                curved & short,
                curved & full,
                curved & full & short,
                curved & full & short & count,
            ]
        )
    )
    print("cutoff, observed, curved at least observed, also full")
    for cm in [0.75, 1, 1.25, 1.5]:
        keep = D <= 0.01 * cm + 1e-10
        local = rates(D[keep], Y[which][:, keep])
        print(
            cm,
            local[0],
            (local[1:] >= local[0]).sum(),
            ((local[1:] >= local[0]) & full[which[1:]]).sum(),
        )
    print("id / single rates 1 2 4 6 8 10 / fixed R2 / lag1 / double rates")
    for i in which:
        try:
            r = fit(D, (Y[i] - Y[i].mean()) / Y[i].std(), 2)[0]
        except ValueError:
            r = [np.nan, np.nan]
        print(
            "observed" if i == 0 else ids[i - 1],
            *out[i, :6].astype(int),
            *(f"{v:.4f}" for v in out[i, 6:]),
            *(f"{v:.2f}" for v in r),
        )
    for label, idx in [("screen", np.arange(1, len(Y))), ("curved", which[1:])]:
        z = out[idx]
        print(label, len(z))
        print("at least observed", *(z >= out[0]).sum(axis=0))
        for q in [0.05, 0.5, 0.95]:
            print(q, *(f"{v:.4f}" for v in np.quantile(z, q, axis=0)))


if __name__ == "__main__":
    report(*sys.argv[1:])
