"""Count distinct answers, keeping the evidence fixed. Counts give no prior over worlds."""

from fractions import Fraction as F
from itertools import product

from .profile_corners import endpoints
from .profile_data import stroke


def shifts(arm):
    lower, upper = endpoints(arm)
    return range(lower[0][1] - arm[0][1], upper[0][1] - arm[0][1] + 1)


def signature(table, left, right):
    c, t = table
    res = []
    for i, ((a, x), (b, y)) in enumerate(zip(c, t, strict=True)):
        if min(a, b) <= 0:
            raise ValueError("empty group")
        mult = (-1) ** i.bit_count()
        delta = (y + mult * right) * a - (x + mult * left) * b
        res.append((delta > 0) - (delta < 0))
    return tuple(res)


def catalogue(table):
    c, t = table
    u, v = shifts(c), shifts(t)
    truth = signature(table, 0, 0)
    patterns = set()
    min_shift = [None] * len(t)
    matching = 0
    for x, y in product(u, v):
        vec = signature(table, x, y)
        patterns.add(vec)
        matching += int(vec == truth)
        for j, (s, r) in enumerate(zip(vec, truth, strict=True)):
            if s * r < 0 and (min_shift[j] is None or min_shift[j] > abs(x) + abs(y)):
                min_shift[j] = abs(x) + abs(y)
    return {
        "options": (len(u), len(v)),
        "worlds": len(u) * len(v),
        "answers": len(patterns),
        "world_bits": (len(u) * len(v) - 1).bit_length(),
        "answer_bits": (len(patterns) - 1).bit_length(),
        "same": matching,
        "ties": truth.count(0),
        "min_steps": min_shift,
    }


def critical_cap(table):
    # Infimum of the common arm-profile change cap giving both directions.
    limits = {F(0)}
    for arm in table:
        smallest = min(n for n, _ in arm)
        limits.update(F(abs(x), smallest) for x in shifts(arm))
    from .profile_corners import diffs

    found = {}
    for k in sorted(limits):
        for i, (_, a, b) in enumerate(diffs(table, k)):
            if a * b < 0:
                found.setdefault(i, k)
    return [round(100 * float(v), 4) for v in sorted(found.values())]


if __name__ == "__main__":
    for d in (3, 5):
        for j, tab in enumerate(stroke(d)):
            print(d, j, catalogue(tab), critical_cap(tab))
