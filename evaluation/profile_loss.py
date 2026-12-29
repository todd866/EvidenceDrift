"""Which recorded subgroup differences survive deleting cross-tabulations?"""

import json
from fractions import Fraction as F
from itertools import combinations, pairwise
from statistics import median


def bounds(cells, order):
    # Each mask names a subset of axes. Totals where all named bits
    # are 1 determine every cell of that marginal by subtraction.
    n, y = zip(*cells)
    m = len(cells)
    if m < 2 or m & (m - 1) or any(not 0 <= a <= b for a, b in zip(y, n)):
        raise ValueError("bad table")
    d = m.bit_length() - 1
    if not 0 <= order <= d:
        raise ValueError("bad order")
    if order == d:
        return [(x, x) for x in y]
    if order == 0:
        return [(max(0, sum(y) - sum(n) + size), min(size, sum(y))) for size in n]
    if order == d - 1:
        even = [i.bit_count() % 2 == 0 for i in range(m)]
        up = min(n[i] - y[i] if even[i] else y[i] for i in range(m))
        down = min(y[i] if even[i] else n[i] - y[i] for i in range(m))
        return [
            (x - down, x + up) if even[i] else (x - up, x + down)
            for i, x in enumerate(y)
        ]
    return solve(cells, order)


def solve(cells, order):
    import numpy as np
    from scipy.optimize import Bounds, LinearConstraint, milp

    cap, y = np.asarray(cells).T
    m = len(y)
    matrix = np.array(
        [
            [int(i & mask == mask) for i in range(m)]
            for mask in range(m)
            if mask.bit_count() <= order
        ]
    )
    target = matrix @ y

    def limit(i, s):
        c = np.zeros(m)
        c[i] = s
        result = milp(
            c,
            integrality=1,
            bounds=Bounds(0, cap),
            constraints=LinearConstraint(matrix, target, target),
            options={"mip_rel_gap": 0.0},
        )
        if not result.success:
            raise ArithmeticError("failed solve")
        w = np.rint(result.x).astype(int)
        if (
            (w < 0).any()
            or (w > cap).any()
            or (matrix @ w != target).any()
            or abs(result.fun - s * w[i]) > 1e-6
        ):
            raise ArithmeticError("invalid witness")
        return int(w[i])

    return [(limit(i, 1), limit(i, -1)) for i in range(m)]


def collapse(cells, bits):
    out = [[0, 0] for _ in range(1 << len(bits))]
    for i, (n, y) in enumerate(cells):
        j = sum(((i >> b) & 1) << k for k, b in enumerate(bits))
        out[j][0] += n
        out[j][1] += y
    return out


def evaluate(table):
    c, t = table
    d = len(t).bit_length() - 1
    if len(c) != len(t):
        raise ValueError("arm mismatch")

    def rate(arm):
        return F(sum(v for _, v in arm), sum(n for n, _ in arm))

    delta = rate(t) - rate(c)
    limits = [(bounds(c, j), bounds(t, j)) for j in range(d + 1)]
    for i, ((a, x), (b, y)) in enumerate(zip(c, t)):
        if not a or not b:
            continue
        actual = F(y, b) - F(x, a)
        bands = [
            (F(v[i][0], b) - F(u[i][1], a), F(v[i][1], b) - F(u[i][0], a))
            for u, v in limits
        ]
        if any(
            not l <= l1 <= actual <= h1 <= h for (l, h), (l1, h1) in pairwise(bands)
        ):
            raise ArithmeticError("nesting")
        yield (min(a, b), delta * actual < 0, bands)


def summary(rows, k):
    eligible = [r for r in rows if r[0] >= k]
    if not eligible:
        return {"n": 0}
    levels = list(zip(*(r[2] for r in eligible)))
    return {
        "n": len(eligible),
        "ties": sum(r[2][-1][0] == 0 for r in eligible),
        "opposite": sum(r[1] for r in eligible),
        "flip": [sum(l < 0 < h for l, h in level) for level in levels],
        "fixed": [sum(l == h for l, h in level) for level in levels],
        "strict": [sum(l > 0 or h < 0 for l, h in level) for level in levels],
        "width": [
            round(100 * float(median(h - l for l, h in level)), 2) for level in levels
        ],
    }


def run():
    from .profile_data import panel

    triples = []
    pairs = []
    for name, table in panel():
        tr = list(evaluate(table))
        pa = [
            row
            for bits in combinations(range(3), 2)
            for row in evaluate([collapse(a, bits) for a in table])
        ]
        if name != "IST6":
            triples += tr
            pairs += pa
        print(
            name,
            json.dumps(
                {
                    "totals": [list(map(sum, zip(*arm))) for arm in table],
                    "three": summary(tr, 10),
                    "two": summary(pa, 10),
                }
            ),
            flush=True,
        )
    for k in (1, 10, 25):
        print(k, json.dumps({"three": summary(triples, k), "two": summary(pairs, k)}))


if __name__ == "__main__":
    run()
