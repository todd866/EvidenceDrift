"""Produce two joint completions attaining every single-profile endpoint at once."""

import json
from fractions import Fraction as F
from itertools import combinations

from .profile_loss import bounds, collapse, solve


def endpoints(arm, cap=None):
    d = len(arm).bit_length() - 1
    lo, hi = bounds(arm, d - 1)[0]
    ref = arm[0][1]
    if cap is not None:
        # No profile risk in this arm may change by more than cap.
        limit = int(min(n for n, _ in arm) * cap)
        lo = max(lo, ref - limit)
        hi = min(hi, ref + limit)
    for shift in (lo - ref, hi - ref):
        other = [(n, y + (-1) ** i.bit_count() * shift) for i, (n, y) in enumerate(arm)]
        if not all(0 <= e <= n for n, e in other):
            raise ArithmeticError("invalid cells")
        for bits in combinations(range(d), d - 1):
            if collapse(arm, bits) != collapse(other, bits):
                raise ArithmeticError("changed margins")
        yield other


def diffs(table, cap=None):
    c, t = table
    left, right = [*endpoints(c, cap)]
    low, high = [*endpoints(t, cap)]
    for (a, x), (b, y), (_, l), (_, h), (_, u), (_, v) in zip(
        c, t, left, right, low, high, strict=True
    ):
        if min(a, b) < 10:
            continue
        yield F(y, b) - F(x, a), F(u, b) - F(h, a), F(v, b) - F(l, a)


def stats(rows):
    return {
        "n": len(rows),
        "different": sum(x * y < 0 for _, x, y in rows),
        "beyond": [
            sum(min(x, y) < -k and max(x, y) > k for _, x, y in rows)
            for k in [F(1, 100), F(5, 100)]
        ],
        "opposite": sum(r * min(x, y) < 0 or r * max(x, y) < 0 for r, x, y in rows),
        "guaranteed_errors": sum(x * y < 0 for _, x, y in rows) / 2,
    }


def run():
    from .profile_data import panel

    allrows = {k: [] for k in [1, 2, 5, 10, 100]}
    for name, table in panel():
        for arm in table:
            if solve(arm, 2) != bounds(arm, 2):
                raise ArithmeticError("cross-check")
        for k, rows in allrows.items():
            current = list(diffs(table, F(k, 100)))
            if name != "IST6":
                rows.extend(current)
            if name.startswith("IST") or k == 100:
                print(name, k, json.dumps(stats(current)))
            if name == "IST" and k in (2, 100):
                print(
                    "stroke",
                    k,
                    [[round(float(x) * 100, 3) for x in r] for r in current],
                )
    for k, rows in allrows.items():
        print("pooled", k, json.dumps(stats(rows)))


if __name__ == "__main__":
    run()
