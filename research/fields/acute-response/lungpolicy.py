"""Held-out policy stress test. Give a directory with veteran.csv and VA.csv."""

from pathlib import Path
from itertools import product
import hashlib, csv, sys
import numpy as np
from scipy.special import expit


def read(name, digest):
    path = Path(sys.argv[1]) / name
    assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
    with path.open() as f:
        return list(csv.DictReader(f))


rows = read(
    "veteran.csv", "3fba5cb9b15a10ab94d54e28b54d2c39d95c27b0fcff1c57aee0eb7edfd93950"
)
other = read(
    "VA.csv", "0e4a710e15fbf6f23bc80c163c4afd1141de86b83e4ff88cdb95b5632b62bab1"
)
cells = ["squamous", "smallcell", "adeno", "large"]
for a, b in zip(rows, other, strict=True):
    assert all(
        a[k] == b[l]
        for k, l in zip(
            "trt time status karno diagtime age prior".split(),
            "treat stime status Karn diag.time age prior".split(),
            strict=True,
        )
    )
    assert cells[int(b["cell"]) - 1] == a["celltype"]
n = len(rows)
arm = np.array([int(r["trt"] == "2") for r in rows])
assert (n, arm.sum()) == (137, 68)
time = np.array([int(r["time"]) for r in rows])
event = np.array([int(r["status"]) for r in rows])
assert event.sum() == 128
X = np.array(
    [
        [
            int(r["age"]),
            int(r["prior"]),
            int(r["diagtime"]),
            int(r["karno"]),
            *[r["celltype"] == k for k in cells[1:]],
        ]
        for r in rows
    ],
    float,
)


def fit(z, y, penalty):
    reg = np.full(z.shape[1], float(penalty))
    reg[:2] = 0
    beta = np.zeros(z.shape[1])
    for _ in range(50):
        p = expit(z @ beta)
        grad = z.T @ (p - y) + reg * beta
        if np.max(abs(grad)) < 1e-7:
            return beta
        beta -= np.linalg.solve((z.T * (p * (1 - p))) @ z + np.diag(reg), grad)
    raise ArithmeticError("no convergence")


def predict(x, train, test, y, penalty, k):
    sd = x[train].std(0)
    u = (x - x[train].mean(0)) / np.where(sd > 0, sd, 1.0)

    def design(ix, a):
        s = np.broadcast_to(2 * a - 1, (len(ix), 1))
        return np.column_stack((np.ones(len(ix)), s, u[ix], s * u[ix, :k]))

    b = fit(design(train, arm[train, None]), y[train], penalty)
    return np.column_stack([expit(design(test, a) @ b) for a in [0, 1]])


def audit(horizon, penalty, core, fill, repeats=40):
    y = ((time <= horizon) & (event == 1)).astype(float)
    ix = (time < horizon) & (event == 0)
    y[ix] = fill
    z = X[:, core + [i for i in range(X.shape[1]) if i not in core]]
    rng = np.random.default_rng(99117)
    results = []
    for rep in range(repeats):
        out = np.zeros((5, n, 2))
        for test in np.array_split(rng.permutation(n), 5):
            train = np.setdiff1d(np.arange(n), test)
            fake = z.copy()
            for block in (train, test):
                fake[block, 3:] = z[rng.permutation(block), 3:]
            for j, (x, k) in enumerate(
                [(z[:, :3], 3), (z, 0), (z, 3), (z, 7), (fake, 7)]
            ):
                out[j, test] = predict(x, train, test, y, penalty, k)
        brier = ((out[:, np.arange(n), arm] - y) ** 2).mean(1)
        mu = out[1]
        pseudo = mu + 2 * (arm[:, None] == np.arange(2)) * (y[:, None] - mu)
        choose_test = out[:, :, 1] < out[:, :, 0]
        aipw = choose_test @ (pseudo[:, 1] - pseudo[:, 0]) / n
        ipw = choose_test @ (2 * (2 * arm - 1) * y) / n
        assert np.allclose(
            aipw,
            (np.where(choose_test, pseudo[:, 1], pseudo[:, 0]) - pseudo[:, 0]).mean(1),
        )
        results.append(np.column_stack([brier, choose_test.mean(1), aipw, ipw]))
    res = np.array(results)
    diff = res[:, 2] - res[:, 0]
    return res.mean(0), np.r_[diff.mean(0), sum((diff[:, 0] < 0) & (diff[:, 2] > 0))]


core = [0, 1, 2]
for h in [60, 90, 180]:
    lost = sum((time < h) & (event == 0))
    print("horizon and censored", h, lost)
    for penalty in ([1, 10, 100] if h == 90 else [10]):
        for c in ([core, [0, 1, 3]] if h == 90 and penalty == 10 else [core]):
            assignments = list(product([0, 1], repeat=lost))
            stats = []
            for j, fill in enumerate(assignments):
                scores, delta = audit(h, penalty, c, fill)
                if j == 0 and penalty == 10 and c == core:
                    print("models Brier, test share, AIPW, IPW", scores)
                stats.append(delta)
            print(
                "adjusted worse, raw worse, mean Brier better",
                (np.array(stats)[:, 2] > 0).sum(),
                (np.array(stats)[:, 3] > 0).sum(),
                (np.array(stats)[:, 0] < 0).sum(),
            )
            print(
                h,
                penalty,
                c,
                len(assignments),
                "Brier, choice, adjusted, raw, count",
                np.round(stats[0], 6),
                np.round(np.min(stats, 0), 6),
                np.round(np.max(stats, 0), 6),
                flush=True,
            )
