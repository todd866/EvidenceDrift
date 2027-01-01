"""Split validation for the two published policy stress tests. Supply directory of pinned CSV files."""

import csv, sys, hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit


def colon():
    path = Path(sys.argv[1]) / "colon.csv"
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "6f3472a64f696e3195daa198f054180c3e4c66408f7fb8c548c6f4c7b8f898ee"
    )
    with path.open() as f:
        rows = [
            r
            for r in csv.DictReader(f)
            if r["etype"] == "2" and r["rx"] in ("Lev+5FU", "Obs")
        ]
    n = len(rows)
    assert n == len({r["id"] for r in rows}) == 619
    arm = np.array([int(r["rx"] == "Lev+5FU") for r in rows])
    dead = np.array([int(r["status"] == "1" and int(r["time"]) <= 1095) for r in rows])
    lost = np.array([int(r["status"] == "0" and int(r["time"]) < 1095) for r in rows])
    assert (sum(arm), arm @ dead, (1 - arm) @ dead, sum(lost)) == (304, 78, 109, 1)

    def features(r):
        age = int(r["age"])
        return [
            age >= 65,
            int(r["sex"]),
            int(r["node4"]),
            *[int(r[k]) for k in ("obstruct", "adhere", "surg", "perfor")],
            *[r["extent"] == k for k in ("1", "2", "4")],
            *[r["differ"] == k for k in ("1", "3", "")],
            not r["nodes"],
            float(r["nodes"] or 0),
            age,
        ]

    X = np.array([features(r) for r in rows], float)
    assert X.shape == (619, 16)
    return X, arm, dead, lost, 1


def lung():
    def read(name, digest):
        path = Path(sys.argv[1]) / name
        assert hashlib.sha256(path.read_bytes()).hexdigest() == digest
        with path.open() as f:
            return list(csv.DictReader(f))

    rows = read(
        "veteran.csv",
        "3fba5cb9b15a10ab94d54e28b54d2c39d95c27b0fcff1c57aee0eb7edfd93950",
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
    return (
        X,
        arm,
        ((time <= 90) & (event == 1)).astype(int),
        ((time < 90) & (event == 0)).astype(int),
        0,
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


def predict(arm, x, train, test, y, penalty, k):
    sd = x[train].std(0)
    u = (x - x[train].mean(0)) / np.where(sd > 0, sd, 1.0)

    def design(ix, a):
        s = np.broadcast_to(2 * a - 1, (len(ix), 1))
        return np.column_stack((np.ones(len(ix)), s, u[ix], s * u[ix, :k]))

    b = fit(design(train, arm[train, None]), y[train], penalty)
    return np.column_stack([expit(design(test, a) @ b) for a in [0, 1]])


def audit(trial, impute, shuffle=False):
    X, arm, dead, lost, ref = trial()
    y = dead + lost * impute
    n = len(y)
    grid = [
        (width, k, p)
        for p in [10, 1, 100]
        for width, k in [
            (3, 3),
            (X.shape[1], 0),
            (X.shape[1], 3),
            (X.shape[1], X.shape[1]),
        ]
    ]
    rng = np.random.default_rng(20270101)
    records = []
    switches = []
    labels = np.random.default_rng(44211)
    real = arm.copy()
    reps = 100 if shuffle else 40
    for rep in range(reps):
        if shuffle:
            arm = labels.permutation(real)
        folds = np.array_split(rng.permutation(n), 5)
        for i in range(5):
            a, b = folds[i], folds[(i + 1) % 5]
            held = np.r_[a, b]
            train = np.setdiff1d(np.arange(n), held)
            assert (
                len(set(train) | set(a) | set(b)) == len(train) + len(a) + len(b) == n
            )
            pred = np.array(
                [predict(arm, X[:, :w], train, held, y, p, k) for w, k, p in grid]
            )
            choice = (pred[:, :, 1] < pred[:, :, 0]).astype(int)
            diff = np.vstack((np.zeros(len(held)), choice - ref))
            # Common additive model, penalty 10, never chosen on validation outcomes.
            mu = pred[1]
            t = arm[held]
            v = y[held]
            pseudo = mu + 2 * (t[:, None] == np.arange(2)) * (v[:, None] - mu)
            aipw = diff * (pseudo[:, 1] - pseudo[:, 0])
            raw = diff * 2 * (2 * t - 1) * v
            brier = (pred[:, np.arange(len(t)), t] - v) ** 2
            assert np.allclose(
                aipw[1:],
                np.take_along_axis(
                    np.broadcast_to(pseudo, pred.shape), choice[:, :, None], axis=2
                )[:, :, 0]
                - pseudo[:, ref],
            )
            for left, right in [
                (slice(None, len(a)), slice(len(a), None)),
                (slice(len(a), None), slice(None, len(a))),
            ]:
                adj = aipw[:, left].mean(1)
                other = aipw[:, right].mean(1)
                basic = raw[:, left].mean(1)
                unseen = raw[:, right].mean(1)
                loss = brier[:, left].mean(1)
                newloss = brier[:, right].mean(1)
                for size in [1, 4, 12]:
                    j = np.argmin(adj[: size + 1])
                    h = np.argmin(basic[: size + 1])
                    q = np.argmin(loss[:size]) + 1
                    records.append(
                        [
                            size,
                            adj[j],
                            other[j],
                            basic[j],
                            unseen[j],
                            basic[h],
                            unseen[h],
                            adj[q],
                            other[q],
                            loss[q - 1],
                            newloss[q - 1],
                            adj[j] < -1e-10,
                            adj[j] < -1e-10 and other[j] < -1e-10,
                            other[1],
                            adj[1],
                        ]
                    )
            switches.append(len(np.unique(diff, axis=0)))
    records = np.array(records)
    print(
        trial.__name__, impute, shuffle, "distinct policies median", np.median(switches)
    )
    for size in [1, 4, 12]:
        r = records[records[:, 0] == size]
        assert len(r) == 10 * reps and np.isclose(r[:, 13].mean(), r[:, 14].mean())
        assert (r[:, 2] - r[:, 1]).reshape(-1, 2).sum(1).min() >= -1e-9
        print(size, np.round(r[:, 1:11].mean(0), 5), r[:, 11:13].sum(0), flush=True)


for trial in [colon, lung]:
    for impute in (0, 1):
        audit(trial, impute)
    audit(trial, 0, True)
