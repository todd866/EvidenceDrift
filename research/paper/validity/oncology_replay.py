"""Transcribed forest rows. Printed counts are inputs to a reconstruction, not patient data."""

import math
from itertools import product
from math import asin, sin, sqrt

F2 = [
    [40, 200],
    [3, 45],
    [36, 361],
    [34, 361],
    [141, 882],
    [25, 165],
    [17, 115],
    [50, 240],
    [28, 192],
    [129, 804],
    [140, 736],
    [141, 882],
    [210, 947],
]
F6 = [
    [5, 59],
    [18, 119],
    [18, 119],
    [40, 200],
    [3, 45],
    [36, 361],
    [12, 60],
    [34, 361],
    [22, 78],
    [15, 100],
    [42, 210],
    [14, 95],
    [24, 156],
    [30, 180],
    [44, 220],
    [48, 240],
    [13, 85],
    [23, 150],
    [24, 120],
    [141, 882],
    [25, 165],
    [17, 115],
    [50, 240],
    [30, 120],
    [33, 150],
    [38, 191],
    [28, 192],
    [140, 736],
    [141, 882],
    [210, 947],
    [98, 567],
    [155, 735],
]
W2 = [7.0, 3.2, 8.2, 8.2, 9.5, 6.5, 5.5, 7.4, 6.9, 9.4, 9.3, 9.5, 9.6]
W6 = [
    1.7,
    2.6,
    2.6,
    3.3,
    1.4,
    4.0,
    1.7,
    4.0,
    2.0,
    2.3,
    3.3,
    2.3,
    2.9,
    3.1,
    3.4,
    3.5,
    2.1,
    2.9,
    2.6,
    4.7,
    3.0,
    2.5,
    3.5,
    2.6,
    2.9,
    3.2,
    3.2,
    4.6,
    4.7,
    4.8,
    4.4,
    4.6,
]


def fit(data):
    y = [(asin(sqrt(x / (n + 1))) + asin(sqrt((x + 1) / (n + 1)))) / 2 for x, n in data]
    v = [1 / (4 * n + 2) for x, n in data]

    def weights(t):
        w = [1 / (z + t) for z in v]
        W = sum(w)
        return w, W, sum(a * b for a, b in zip(w, y)) / W

    w, W, m = weights(0)
    q = sum(a * (b - m) ** 2 for a, b in zip(w, y))
    tau = max(0, (q + 1 - len(y)) / (W - sum(a * a for a in w) / W))
    w, W, m = weights(tau)
    nh = len(data) / sum(1 / n for _, n in data)

    def miller(a):
        s = sin(2 * a)
        u = s + (s - 1 / s) / nh
        return 0.5 * (1 - math.copysign(sqrt(1 - u * u), math.cos(2 * a)))

    return {
        "k": len(data),
        "n": sum(n for x, n in data),
        "Q": round(q, 2),
        "I2": round(max(0, 100 * (1 - (len(y) - 1) / q)), 1) if q else 0,
        "tau2": round(tau, 7),
        "p": [round(miller(m + a / sqrt(W)), 6) for a in [-1.96, 0, 1.96]],
        "weights": [round(a / W * 100, 1) for a in w],
    }


def scenarios(original):
    yield "printed", original
    for drop in (34, 36):
        d = original.copy()
        d.remove([141, 882])
        d.remove([drop, 361])
        yield "omit " + str(drop), d
    others = [r for r in original if r[1] not in (882, 361)]
    yield "without both trials", others
    for p, c in product(([51, 301], [102, 281]), ([32, 240],)):
        yield f"one active arm per trial {p[0]}", others + [p, c]


if __name__ == "__main__":
    for data, weights in [(F2, W2), (F6, W6)]:
        for name, d in scenarios(data):
            result = fit(d)
            w = result.pop("weights")
            if name == "printed":
                assert w == weights
                expected = (5930, 61.58, 80.5) if data is F2 else (8880, 92.37, 66.4)
                assert (result["n"], result["Q"], result["I2"]) == expected
            print(name, result)
