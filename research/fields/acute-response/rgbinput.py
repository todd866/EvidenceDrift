"""Audit public RGBSG inputs and an external prognosis-only control. Python with h5py, numpy, scipy."""

from collections import Counter
from hashlib import sha256
from urllib.request import urlopen
from pathlib import Path
import io, csv, h5py, numpy as np
from scipy.stats import logrank, CensoredData
from scipy.optimize import minimize


def load(name, url, digest):
    b = (
        Path(name).read_bytes()
        if Path(name).is_file()
        else urlopen(url, timeout=60).read()
    )
    if sha256(b).hexdigest() != digest:
        raise ValueError(name)
    return b


digest = "bd455f4395322a8b23040c15cedbef00ad51a447d02c95f1f1d686a6b196484b"
raw = "https://raw.githubusercontent.com/"
deep = load(
    "gbdeep.h5",
    raw
    + "jaredleekatzman/DeepSurv/41eed003e5b892c81e7855e400861fa7a2d9da4f/experiments/data/gbsg/gbsg_cancer_train_test.h5",
    digest,
)
other = load(
    "rgbsg.h5",
    raw
    + "arturomoncadatorres/deepsurvk/7eea9cdae36a15019cb9ded3fc56074f1f1626f4/deepsurvk/datasets/data/rgbsg.h5",
    digest,
)
assert deep == other


def records(n, h):
    return list(
        csv.DictReader(
            load(
                n, "https://vincentarelbundock.github.io/Rdatasets/csv/survival/" + n, h
            )
            .decode()
            .splitlines()
        )
    )


R = [
    a
    for a in records(
        "rotterdam.csv",
        "62703670d3be5d49c5476fb7131b020bdca9f1c25bb4522fd6abe8f9dab61f1b",
    )
    if int(a["nodes"]) > 0
]
G = records(
    "gbsg.csv", "9fa0fef0575d04d3273869be28405307f1b02993751498e8a0c844541cccd5d9"
)
print("hormone, chemotherapy", Counter((int(a["hormon"]), int(a["chemo"])) for a in R))
assert Counter((int(a["hormon"]), int(a["chemo"])) for a in R) == {
    (0, 0): 655,
    (0, 1): 552,
    (1, 0): 311,
    (1, 1): 28,
}
with h5py.File(io.BytesIO(deep), "r") as f:

    def cohort(name, rows):
        x = f[name]["x"][:].astype(float)
        t = f[name]["t"][:].ravel()
        e = f[name]["e"][:].ravel().astype(bool)

        def vector(a, grade=False):
            size = (
                ["<=20", "20-50", ">50"].index(a["size"])
                if name == "train"
                else int(int(a["size"]) > 20) + int(int(a["size"]) > 50)
            )
            return (
                int(a["hormon"]),
                int(a["grade"]) - 1 if grade else size,
                *(int(a[k]) for k in ("meno", "age", "nodes", "pgr", "er")),
            )

        observed = Counter(map(tuple, x))
        assert observed == Counter(map(vector, rows))
        print(
            name,
            len(rows),
            "size complete match; grade matches",
            sum((observed & Counter(vector(a, True) for a in rows)).values()),
        )
        pairs = Counter((vector(a)[1], int(a["grade"])) for a in rows)
        print(
            "largest size, grade 3, both",
            sum(n for (s, g), n in pairs.items() if s == 2),
            sum(n for (s, g), n in pairs.items() if g == 3),
            pairs[2, 3],
        )
        if name == "test":
            # Check time and event with all covariates, preserving multiplicities.
            lhs = Counter(
                (tuple(z), int(event), round(float(time) * 30.4375))
                for z, event, time in zip(x, e, t)
            )
            rhs = Counter(
                (vector(a), int(a["status"]), int(a["rfstime"])) for a in rows
            )
            assert lhs == rhs
            assert Counter(zip(map(tuple, x), e)) == Counter(
                (vector(a), int(a["status"])) for a in rows
            )
            print(
                "time error in months",
                np.max(
                    abs(
                        np.sort(t)
                        - np.sort([int(a["rfstime"]) / 30.4375 for a in rows])
                    )
                ),
            )
        return x, t, e

    X, t, e = cohort("train", R)
    Z, u, v = cohort("test", G)


def score(rec):
    agree = rec == Z[:, 0]

    def data(mask):
        return CensoredData.right_censored(u[mask], ~v[mask])

    result = logrank(data(agree), data(~agree))
    print(
        "recommend, agree, Z, P",
        rec.sum(),
        agree.sum(),
        result.statistic,
        result.pvalue,
    )


score(np.ones(len(Z)))


def design(x):
    return np.column_stack(
        [x[:, 1] == 1, x[:, 1] == 2, x[:, 2], x[:, 3], np.log1p(x[:, 4:])]
    )


A = design(X)
B = design(Z)
B = (B - A.mean(0)) / A.std(0)
A = (A - A.mean(0)) / A.std(0)
order = np.argsort(-t)
_, idx, counts = np.unique(-t[order], return_index=True, return_counts=True)
deaths = np.add.reduceat(e[order].astype(int), idx)
end = idx + counts - 1


def loss(coef):
    eta = A @ coef
    w = np.exp(eta[order])
    totals = w.cumsum()[end]
    dtotal = (w[:, None] * A[order]).cumsum(0)[end]
    return deaths @ np.log(totals) - eta[e].sum(), (deaths / totals) @ dtotal - A[
        e
    ].sum(0)


opt = minimize(loss, np.zeros(A.shape[1]), jac=True, method="BFGS")
assert max(abs(opt.jac)) < 0.0001
risk = B @ opt.x
for k in (343, 520, 572):
    for sign in (1, -1):
        rec = np.zeros(len(Z), bool)
        rec[np.argsort(-sign * risk, kind="stable")[:k]] = True
        score(rec)
        assert np.sort(risk * sign)[-k] != np.sort(risk * sign)[-k - 1]
