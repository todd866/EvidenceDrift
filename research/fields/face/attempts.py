"""Aggregate bout analysis of Caton et al., OSF scde7, CC BY 4.0."""

from pathlib import Path
from hashlib import sha256
import sys
import pyreadstat
import numpy as np
from scipy.linalg import cho_factor, cho_solve
from scipy.optimize import minimize

F = "manbrow manlid FWHRbrow FWHRlid".split()
C = "Reach_cms Weight_lbs age Height_cms Status Debut LegReach Total".split()
P = ["Focal", "NonFocal"]


def keys(side, fields):
    return ["Z" + side + "_" + v for v in fields]


def read(path):
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "ed35fb7c22dbca85cd62f64b0a55331fc7101674fd2aad9bdbbba430ab065477"
    )
    cols = P + sum(
        [
            keys(p, F + C + ["td_pct_bout"])
            + [p + "_td_" + k + "_bout" for k in ["attempted", "landed", "pct"]]
            for p in P
        ],
        [],
    )
    d, _ = pyreadstat.read_sav(str(path), usecols=cols)
    assert len(d) == 4566
    return d


def ml(x, y, ids):
    # Profile residual variance and fixed effects out of the Gaussian likelihood.
    same = [(i[:, None] == i[None, :]).astype(float) for i in ids]

    def objective(v, report=False):
        V = np.eye(len(y)) + v[0] * same[0] + v[1] * same[1]
        l = cho_factor(V, lower=True)
        a = cho_solve(l, x)
        cov = np.linalg.inv(x.T @ a)
        b = cov @ (a.T @ y)
        r = y - x @ b
        s2 = r @ cho_solve(l, r) / len(y)
        if report:
            return b[1], np.sqrt(cov[1, 1] * s2)
        return len(y) * np.log(s2) + 2 * np.log(l[0].diagonal()).sum()

    fit = minimize(
        objective,
        [0.2, 0.2],
        bounds=[(0, None)] * 2,
        method="Nelder-Mead",
        options={"xatol": 1e-7, "fatol": 1e-8},
    )
    assert fit.success
    return objective(fit.x, True)


def counts(d, p):
    a, b, c = [
        d[p + "_td_" + k + "_bout"].values for k in ["attempted", "landed", "pct"]
    ]
    assert np.all((b <= a) & (b >= 0)) and np.all(c[a == 0] == 0)
    return a, b, c


def audit(d):
    x, y = P
    for full in (True, False):
        cols = (
            keys(x, ["manbrow"] + C) + keys(y, ["manbrow"] + C)
            if full
            else keys(x, ["manbrow", "Debut", "LegReach"])
            + keys(y, ["Weight_lbs", "Height_cms", "Debut", "LegReach"])
        )
        g = d.dropna(subset=cols + keys(x, ["td_pct_bout"]))
        a, b, c = counts(g, x)
        print(
            "full" if full else "reduced",
            len(g),
            sum(a == 0),
            sum((a > 0) & (b == 0)),
            sum(abs(c - b / np.maximum(a, 1)) > 0.010001),
            flush=True,
        )
        mat = np.column_stack([np.ones(len(g)), g[cols].values])
        ids = [np.unique(g[p], return_inverse=True)[1] for p in P]
        for label, target, mask in [
            ("archived", g["ZFocal_td_pct_bout"].values, a >= 0),
            ("ratio zero filled", b / np.maximum(a, 1), a >= 0),
            ("any attempt", (a > 0).astype(float), a >= 0),
            ("ratio conditional", b / np.maximum(a, 1), a > 0),
        ]:
            print(
                label,
                mask.sum(),
                *(
                    f"{v:.5f}"
                    for v in ml(mat[mask], target[mask], [i[mask] for i in ids])
                ),
                flush=True,
            )


def dyadic(scores, ids):
    # Every pair of records sharing both people occurs twice in the
    # per-person sum of squares. Subtract the unordered-pair term once.
    v = np.bincount(ids.ravel(), weights=np.repeat(scores, 2))
    _, pairs = np.unique(np.sort(ids, axis=1), axis=0, return_inverse=True)
    u = np.bincount(pairs, weights=scores)
    return v @ v - u @ u


def fit(x, y, w, ids):
    xx = x * np.sqrt(w[:, None])
    weights = np.linalg.solve(xx.T @ xx, x.T) * w
    b = weights @ y
    scores = weights[1] * (y - x @ b)
    return b[1], np.sqrt(dyadic(scores, ids)), scores


def compare(d):
    both = sum([keys(p, F) for p in P], [])
    full = both + sum([keys(p, C + ["td_pct_bout"]) for p in P], [])
    g = d.dropna(subset=full)
    print("both face measurements all four, plus focal pct, both full")
    print(
        len(d.dropna(subset=both)),
        len(d.dropna(subset=both + keys("Focal", ["td_pct_bout"]))),
        len(g),
    )
    ids = np.unique(g[P].values.ravel(), return_inverse=True)[1].reshape(-1, 2)
    assert (ids[:, 0] != ids[:, 1]).all() and (g[P].values != "").all()
    ids = np.vstack([ids, ids[:, ::-1]])
    a, b, c = np.hstack([counts(g, p) for p in P])
    rate = b / np.maximum(a, 1)
    n = len(g)
    print(
        "actors, fights, any attempt, both attempt, total attempts, pct mismatch >1pp"
    )
    print(
        len(np.unique(ids)),
        n,
        sum(a > 0),
        sum((a[:n] > 0) & (a[n:] > 0)),
        int(a.sum()),
        sum(abs(rate - c) > 0.010001),
    )
    print(
        "OLS association in points or counts and dyadic SE, focal / reverse / pooled / focal minus reverse"
    )
    matrices = []
    for f in F:
        x = np.vstack(
            [
                np.column_stack(
                    [np.ones(n), g[keys(i, [f] + C) + keys(j, [f] + C)].values]
                )
                for i, j in [P, P[::-1]]
            ]
        )
        matrices.append(x)
        for name, y, w in [
            ("try", a > 0, np.ones(len(a))),
            ("attempts per bout", a, np.ones(len(a))),
            ("attempts if any", a, (a > 0) * 1.0),
            ("zero", rate, np.ones(len(a))),
            ("conditional", rate, (a > 0) * 1.0),
            ("per attempt", rate, a),
        ]:
            parts = []
            for sl in [slice(0, n), slice(n, None), slice(None)]:
                parts.append(
                    fit(
                        x[sl],
                        (1 if name.startswith("attempts") else 100.0) * y[sl],
                        w[sl],
                        ids[sl],
                    )
                )
            left, right, _ = parts
            diff = left[0] - right[0]
            se = np.sqrt(dyadic(np.r_[left[2], -right[2]], ids))
            print(
                f,
                name,
                *(
                    f"{v:.2f}"
                    for v in [*(v for part in parts for v in part[:2]), diff, se]
                ),
            )

    print(
        "Random sides, 5000 reassignments, zero-filled count ratio, 2.5/50/97.5 percentiles"
    )
    rng = np.random.default_rng(2027)

    def slopes(idx):
        return [
            np.linalg.lstsq(x[idx], rate[idx] * 100, rcond=None)[0][1] for x in matrices
        ]

    observed = slopes(np.arange(n))
    sims = np.array(
        [slopes(np.arange(n) + n * rng.integers(2, size=n)) for _ in range(5000)]
    )
    for name, q in zip(F, np.quantile(sims, [0.025, 0.5, 0.975], axis=0).T):
        print(name, *(f"{v:.2f}" for v in q))
    print(
        "all positive, all at least archived assignment",
        int((sims > 0).all(1).sum()),
        int((sims >= observed).all(1).sum()),
    )


if __name__ == "__main__":
    data = read(Path(sys.argv[1]))
    audit(data)
    compare(data)
