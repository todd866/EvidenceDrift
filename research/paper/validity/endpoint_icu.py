"""Conditional replay. Work in memory. No patient-level output."""

import hashlib
import io
import json
import math
from collections import Counter
from itertools import combinations
from urllib.request import urlopen

import numpy as np
import openpyxl

URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC9671430.1/pone.0277915.s001.xlsx"
SHA = "2d761e0368da785734fb1bed87f3fb954f94b29990c84c2fcc2ca24c84a6dfb3"


def age(X, y):
    b = np.zeros(X.shape[1])
    for _ in range(50):
        p = 1 / (1 + np.exp(-X @ b))
        v = np.linalg.inv(X.T @ ((p * (1 - p))[:, None] * X))
        delta = v @ X.T @ (y - p)
        b += delta
        if np.max(abs(delta)) < 1e-10:
            se = math.sqrt(v[1, 1])
            return (
                math.exp(b[1]),
                math.erfc(abs(b[1] / se) / math.sqrt(2)),
                math.exp(b[1] - 1.96 * se),
                math.exp(b[1] + 1.96 * se),
            )
    raise ValueError("convergence")


def run(raw):
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise ValueError("changed workbook")
    w = openpyxl.load_workbook(io.BytesIO(raw), data_only=True, read_only=True)
    try:
        rows = list(w["Sheet1"].values)
    finally:
        w.close()
    assert len(rows) == 125 and rows[1][21] == "Smoking" and rows[1][35] == "Albumin"
    r = np.array([[float(x or 0) for x in row[3:]] for row in rows[2:]])
    assert all(
        row[i + 3] is not None
        for row in rows[2:]
        for i in [1, 18, 20, 27, 28, 29, 30, 31, 32, 33, 34]
    )
    y = 1 - r[:, 18]
    assert Counter(y) == {1: 42, 0: 81}
    assert np.allclose(
        [r[y == g, 32].mean() for g in (1, 0)], [18.18, 21.44], atol=0.005
    )
    result = {"matches": int(sum(r[:48, 32] == r[75:, 32]))}
    for key, days in [("gt10", r[:, 20] > 10), ("ge10", r[:, 20] >= 10)]:
        X = np.column_stack(
            [
                np.ones(len(r)),
                r[:, 1] > 60,
                r[:, 34] > 2,
                r[:, 29] == 1,
                days,
                r[:, 33] <= 10,
                r[:, 31] > 12,
                r[:, 32] < 25,
                r[:, 27] == 1,
                r[:, 28] == 1,
                r[:, 30] > 0,
            ]
        )
        scores = {
            s: age(X[:, (0, 1) + s], y)
            for n in range(10)
            for s in combinations(range(2, 11), n)
        }
        result[key] = {
            "raw": scores[()],
            "full": scores[tuple(range(2, 11))],
            "without_albumin": age(np.delete(X, 7, axis=1), y),
            "below_one": sum(x[0] < 1 for x in scores.values()),
            "positive_p05": sum(x[0] > 1 and x[1] < 0.05 for x in scores.values()),
            "negative_p05": sum(x[0] < 1 and x[1] < 0.05 for x in scores.values()),
            "models": len(scores),
            "max_or": max(x[0] for x in scores.values()),
        }
    return result


if __name__ == "__main__":
    with urlopen(URL, timeout=45) as response:
        print(json.dumps(run(response.read()), indent=2))
