"""Internal sample-split diagnostic on survival/colon. Pass pinned CSV as argv[1]."""

import csv, sys, hashlib
from pathlib import Path
import numpy as np
from scipy.special import expit

path = Path(sys.argv[1])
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


def run(impute, penalty, repeats=40):
    print("unknown, ridge", impute, penalty, flush=True)
    y = dead + impute * lost
    results = []
    choices = []
    rng = np.random.default_rng(99117)
    for rep in range(repeats):
        out = np.zeros((5, n, 2))
        for test in np.array_split(rng.permutation(n), 5):
            train = np.setdiff1d(np.arange(n), test)
            fake = X.copy()
            for ix in (train, test):
                fake[ix, 3:] = X[rng.permutation(ix), 3:]
            for j, (x, k) in enumerate(
                [(X[:, :3], 3), (X, 0), (X, 3), (X, 16), (fake, 16)]
            ):
                out[j, test] = predict(x, train, test, y, penalty, k)
        assert ((out > 0) & (out < 1)).all()
        brier = ((out[:, np.arange(n), arm] - y) ** 2).mean(1)
        # Shared evaluation model, fitted only in the training folds.
        mu = out[1]
        pseudo = mu + 2 * (arm[:, None] == np.arange(2)) * (y[:, None] - mu)
        choose_obs = out[:, :, 0] < out[:, :, 1]
        assert not choose_obs[1].any()
        choices.append(choose_obs)
        aipw = choose_obs @ (pseudo[:, 0] - pseudo[:, 1]) / n
        ipw = choose_obs @ (2 * (1 - 2 * arm) * y) / n
        assert np.allclose(
            aipw,
            (np.where(choose_obs, pseudo[:, 0], pseudo[:, 1]) - pseudo[:, 1]).mean(1),
        )
        results.append(np.column_stack([brier, choose_obs.mean(1), aipw, ipw]))
    res = np.array(results)
    print(
        "Brier, observation fraction, AIPW and IPW mortality differences vs always combination"
    )
    print(np.round(res.mean(0), 6))
    print(
        "splits with Brier better and AIPW higher than main only",
        ((res[:, :, 0] < res[:, 1:2, 0]) & (res[:, :, 2] > 0)).sum(0),
    )
    print(
        "splits with Brier better and AIPW higher than core",
        ((res[:, :, 0] < res[:, :1, 0]) & (res[:, :, 2] > res[:, :1, 2])).sum(0),
    )
    print(
        "AIPW range", np.round(np.stack([res[:, :, 2].min(0), res[:, :, 2].max(0)]), 4)
    )
    print(
        "switch across splits",
        ((np.mean(choices, axis=0) > 0) & (np.mean(choices, axis=0) < 1)).sum(1),
    )


for value in [10, 1, 100]:
    for impute in [0, 1]:
        run(impute, value)


# Descriptive resampling stress test. All copies of one participant stay together.
def bootstrap():
    rng = np.random.default_rng(6187)
    partitions = [np.array_split(rng.permutation(n), 5) for _ in range(4)]
    stats = []
    for rep in range(400):
        weights = (
            np.ones(n, dtype=int) if rep == 0 else rng.multinomial(n, np.ones(n) / n)
        )
        draws = []
        for folds in partitions:
            out = np.zeros((3, n, 2))
            for test in folds:
                train = np.repeat(
                    np.setdiff1d(np.arange(n), test),
                    weights[np.setdiff1d(np.arange(n), test)],
                )
                assert len(np.intersect1d(train, test)) == 0
                for j, (x, k) in enumerate([(X[:, :3], 3), (X, 0), (X, 3)]):
                    out[j, test] = predict(x, train, test, dead, 10, k)
            mu = out[1]
            pseudo = mu + 2 * (arm[:, None] == np.arange(2)) * (dead[:, None] - mu)
            obs = out[:, :, 0] < out[:, :, 1]
            val = (obs * (pseudo[:, 0] - pseudo[:, 1])) @ weights / n
            loss = ((out[:, np.arange(n), arm] - dead) ** 2) @ weights / n
            draws.append([loss[2] - loss[0], val[2] - val[0], val[2]])
        stats.append(np.mean(draws, axis=0))
    print(
        "4 partitions baseline and bootstrap .025/median/.975 on Brier diff, AIPW diff, AIPW vs treat all",
        stats[0],
        np.quantile(stats[1:], [0.025, 0.5, 0.975], axis=0),
    )


bootstrap()
