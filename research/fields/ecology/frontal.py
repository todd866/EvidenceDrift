"""Can facial summaries stand in for brow projection across collections?"""

import csv
from itertools import combinations
from hashlib import sha256
from pathlib import Path
import sys
import numpy as np

FACE = "BNL ZYB BPL NPH NLH NLB OBH ZMB EKB IML PRR ZOR ZMR AVR NAA PRA SSA".split()
SHA = "5a873234fe295309365c02eb328ebb3220b8009b63f79e0803466c83f8a090b4"
# PENSIZE, CNAA, CSSA in hundredths, Table 7, Selk'nam first.
PAIRS = [((26, -70, -66), (-9, 45, -23)), ((52, -162, -101), (-2, 15, -45))]


def contrast(a, b):
    s, n, z = [i - j for i, j in zip(a, b, strict=True)]
    return s, n, z, n + s, z + s


def design(x, train):
    base = x[train]
    z = (x - base.mean(0)) / base.std(0, ddof=1)
    size = z.mean(1, keepdims=True)
    return [size, np.column_stack([size, z[:, [14, 16]] - size]), z]


def predict(x, y, train):
    out = []
    for a in design(x, train):
        a = np.column_stack([np.ones(len(x)), a])
        coef = np.linalg.lstsq(a[train], y[train], rcond=None)[0]
        out.append(a[~train] @ coef)
    return np.array(out)


def report(path):
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == SHA
    rows = list(csv.DictReader(raw.decode().splitlines()))
    print("S minus Y: size, CNAA, CSSA, restored NAA, restored SSA (hundredths)")
    for pair in PAIRS:
        print(*contrast(*pair))
    print(
        "sex n collections outcome model % individual SSE reduction, mean absolute collection error mm, collection wins vs baseline"
    )
    for sex in ["M", "F"]:
        sample = [r for r in rows if r["Sex"] == sex]
        g = np.array([r["Population"] for r in sample])
        x = np.array([[float(r[k]) for k in FACE] for r in sample])
        y = np.array([[float(r[k]) for k in ("SOS", "GLS")] for r in sample])
        assert x.min() > 0 and y.min() >= 0
        errors = []
        for group in np.unique(g):
            tr = g != group
            predictions = predict(x, y, tr)
            baseline = np.broadcast_to(y[tr].mean(0), (1, sum(~tr), 2))
            errors.append(np.concatenate([baseline, predictions]) - y[~tr])
        sse = (np.concatenate(errors, axis=1) ** 2).sum(1)
        means = np.abs(np.array([e.mean(1) for e in errors]))
        for j, name in enumerate(["arch", "midline"]):
            for i, model in enumerate(["baseline", "size", "three", "all"]):
                print(
                    sex,
                    len(g),
                    len(errors),
                    name,
                    model,
                    f"{100 * (1 - sse[i, j] / sse[0, j]):.2f}",
                    f"{means[:, i, j].mean():.3f}",
                    sum(means[:, i, j] < means[:, 0, j]),
                )
        labels = ["ESKIMO", "ARIKARA", "SANTA CR"]
        tr = ~np.isin(g, labels)
        pred = predict(x, y, tr)
        print(
            "joint holdout, n, observed arch/midline, predicted three-score arch/midline"
        )
        for group in labels:
            mask = g == group
            print(
                group,
                sum(mask),
                *(f"{v:.2f}" for v in [*y[mask].mean(0), *pred[1, mask[~tr]].mean(0)]),
            )
        pairs = []
        analogues = {
            name: [] for name in ("centered", "restored", "omitSSA", "sizeOnly")
        }
        for a, b in combinations(np.unique(g), 2):
            tr = (g != a) & (g != b)
            pred = predict(x, y, tr)
            take = g[~tr] == a
            diff = pred[:, take].mean(1) - pred[:, ~take].mean(1)
            truth = y[g == a].mean(0) - y[g == b].mean(0)
            z = design(x, tr)[1]
            pattern = z[g == a].mean(0) - z[g == b].mean(0)
            orient = np.sign(pattern[0])
            for name, angles in zip(
                analogues,
                [pattern[1:], pattern[1:] + pattern[0], pattern[1:2] + pattern[0], []],
            ):
                if orient and np.all(orient * np.array(angles) < 0):
                    analogues[name].append((min(sum(take), sum(~take)), truth * orient))
            pairs.append((min(sum(take), sum(~take)), truth, diff))
        print(
            "pairs: minimum n, outcome, comparisons, observed ties, correct size/three/all"
        )
        for n in (1, 20):
            for mode, data in analogues.items():
                contrasts = np.array([v for k, v in data if k >= n])
                print(
                    "same signs",
                    mode,
                    n,
                    len(contrasts),
                    "higher arch/midline",
                    *(contrasts > 0).sum(0),
                    "ties",
                    *(contrasts == 0).sum(0),
                    "both higher",
                    sum((contrasts > 0).all(1)),
                )
            for j, name in enumerate(["arch", "midline"]):
                chosen = [(t[j], d[:, j]) for k, t, d in pairs if k >= n]
                print(
                    n,
                    name,
                    len(chosen),
                    sum(t == 0 for t, d in chosen),
                    *sum((t * d > 0).astype(int) for t, d in chosen),
                )


if __name__ == "__main__":
    report(Path(sys.argv[1]))
