"""Simulate both measurements before applying either screen."""

import sys
from ustem import solver
import numpy as np
from concurrent.futures import ThreadPoolExecutor
from scipy.stats import rankdata
from scipy.spatial import cKDTree
from scipy.special import ndtri
from ustjoint import windows
from ustshape import rates
from ustspan import gain, curvature
from ustsites import Panel, layout, D, ancestry, calls, dosage
from ustpair import CUT
from ustplot import panels


SCENARIOS = [
    ("single", (111, 111, 0)),
    ("pair", (21.8, 206, 0.31023)),
    ("balanced", (21.8, 206, 0.43)),
    ("middle", (50, 190, 0.495)),
    ("broad", (10, 245)),
    ("narrow", (50, 170)),
]


def extended(rng, lengths, lo, hi):
    # Uniform length share across generations. Starts are size-biased by rate.
    occupancy = 0.0242
    gap = (1 - occupancy) / occupancy * 2 / (lo + hi)
    copies = []
    lens = []
    for _ in range(2):
        ends = []
        for i, L in enumerate(lengths):
            active = rng.random() < occupancy
            x = 0 if active else rng.exponential(gap)
            while x < L:
                rate = (
                    rng.uniform(lo, hi)
                    if active
                    else np.sqrt(rng.uniform(lo**2, hi**2))
                )
                stop = min(x + rng.exponential(1 / rate), L)
                ends.extend((4 * i + x, 4 * i + stop))
                lens.append(stop - x)
                x = stop + rng.exponential(gap)
                active = False
        copies.append(np.array(ends))
    return copies, np.array(lens)


def segment_stats(lens):
    rows = [v[v > CUT] - CUT for v in lens]
    n = np.array([len(row) for row in rows])
    stat = np.empty(len(rows))
    for k in np.unique(n):
        ix = np.where(n == k)[0]
        stat[ix] = gain(np.stack([rows[j] for j in ix]))
    return np.column_stack([[1 / r.mean() for r in rows], stat, n])


def curve_stats(Y):
    return np.column_stack(
        [rates(D, Y), rates(D[:981], Y[:, :981]), curvature(windows(D), windows(Y))]
    )


def tails(a):
    # Each row, including the observation, is treated symmetrically.
    return np.minimum(
        1,
        2
        * np.minimum(
            rankdata(a, method="max", axis=0), rankdata(-a, method="max", axis=0)
        )
        / len(a),
    )


def rank(a):
    t = tails(a)
    s = -np.log(t).sum(axis=1)
    return np.sum(s >= s[0]), t[0]


def local(a, k=10):
    # Euclidean distance after applying the same normal-score transform
    # to every row, including tied values. Skip the point itself.
    z = ndtri((rankdata(a, axis=0) - 0.5) / len(a))
    d = cKDTree(z).query(z, k=k + 1)[0][:, -1]
    return np.sum(d >= d[0])


def report(path, lib, pdf, table, emlib, reps=1000):
    from ustdate import read, count

    solve = solver(emlib)
    inputs = [(r, g, count(ll, r)) for _, _, ll, r, g, _ in read(table)[1]]
    _, lengths, pos = layout(path)
    panel = Panel(pos, lib)
    _, raw, _, _ = list(panels(pdf))[-1]
    obs = curve_stats(raw[None, :])[0]
    print("observed full short curvature", *(f"{v:.7f}" for v in obs))
    for k, (label, args) in enumerate(SCENARIOS):
        rng = np.random.default_rng(79577 + k)
        draw = extended if len(args) == 2 else ancestry
        sims = [draw(rng, lengths, *args) for _ in range(reps)]
        S = segment_stats([v for _, v in sims])

        def one(j):
            g = dosage(sims[j][0], pos)
            return panel.cov(
                calls(g, np.random.default_rng([79732, k, j]).random((2, len(pos))))
            )

        with ThreadPoolExecutor(max_workers=4) as pool:
            C = curve_stats(np.stack(list(pool.map(one, range(reps)))))
            alt, a, b, p, step = np.array(
                list(pool.map(solve, [lens[lens > CUT] - CUT for _, lens in sims]))
            ).T
        assert np.allclose(p / a + (1 - p) / b, 1 / S[:, 0], atol=1e-10)
        full = (C[:, 0] >= 80) & (C[:, 0] <= 105)
        short = C[:, 1] >= obs[1]
        curved = C[:, 2] >= obs[2]
        rate = (S[:, 0] >= 103.69) & (S[:, 0] <= 118.34)
        weak = S[:, 1] <= 1.63
        seg = rate & weak
        refit = rate & (alt <= 1.63)
        trio = full & short & curved
        print(
            label,
            reps,
            "full short curved curved+full triple rate weak segment segment+curved segment+triple",
        )
        print(
            *(
                v.sum()
                for v in [
                    full,
                    short,
                    curved,
                    curved & full,
                    trio,
                    rate,
                    weak,
                    seg,
                    seg & curved,
                    seg & trio,
                ]
            )
        )
        print("refit segment, new only, with triple, above 900, median gain, step 1000")
        print(
            refit.sum(),
            (~seg & refit).sum(),
            (refit & trio).sum(),
            (np.maximum(a, b) > 900).sum(),
            "%.4f" % np.median(alt),
            (step == 1000).sum(),
        )
        print(
            "median full short curvature rate gain count",
            *(f"{v:.4f}" for v in np.median(np.column_stack([C, S]), axis=0)),
        )
        print(
            "curve rank and tails",
            rank(np.vstack([obs, C]))[0],
            *(f"{v:.4f}" for v in rank(np.vstack([obs, C]))[1]),
        )
        print(
            "segment input rate gain count / segment rank / joint rank / joint tails / local ranks curve segment joint / refit joint tail and local ranks"
        )
        for s in inputs:
            a = np.vstack([np.r_[obs, s], np.column_stack([C, S])])
            j, t = rank(a)
            other = a.copy()
            other[1:, 4] = alt
            print(
                *s,
                rank(a[:, 3:])[0],
                j,
                *(f"{v:.4f}" for v in t[3:]),
                local(a[:, :3]),
                local(a[:, 3:]),
                local(a),
                rank(other)[0],
                local(other),
                flush=True,
            )


if __name__ == "__main__":
    report(*sys.argv[1:])
