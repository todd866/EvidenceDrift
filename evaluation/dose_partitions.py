"""Stress-test multi-arm trial layouts with all active arms held fixed.

The comparator is reused for each block within a trial. Only the fully
combined layout uses each control once. Other layouts ignore dependence.
"""

from collections import defaultdict
from itertools import product
from math import prod

from .direction import peters_lower


def partitions(arms):
    """Enumerate unordered set partitions. Positions distinguish ties."""
    if not arms:
        yield ()
        return
    arm = arms[0]
    for blocks in partitions(arms[1:]):
        yield ((arm,), *blocks)
        for i, block in enumerate(blocks):
            yield (*blocks[:i], (arm, *block), *blocks[i + 1 :])


def options(tables):
    """Input tuples are (active events, total, control events, total)."""
    if not tables or len({(b, m) for _, _, b, m in tables}) != 1:
        raise ValueError("one shared control required per trial")
    for a, n, b, m in tables:
        if not all(type(x) is int for x in (a, n, b, m)) or not (
            0 <= a <= n and n > 0 and 0 <= b <= m and m > 0
        ):
            raise ValueError("invalid trial arm")
    for blocks in partitions(tables):
        yield tuple(
            (sum(x[0] for x in block), sum(x[1] for x in block), *block[0][2:])
            for block in blocks
        )


def bell(n):
    row = [1]
    for _ in range(n):
        new = [row[-1]]
        for x in row:
            new.append(new[-1] + x)
        row = new
    return row[0]


def layout_counts(trials, *, alpha=0.10, limit=100000):
    """Count naive lower-tail decisions by layout size with a hard bound.

    Verify disjoint active arms first. All blocks must have informative
    counts. No data-dependent dropping. Frequencies are descriptive.
    """
    if len(trials) < 3 or not 0 < alpha < 1 or any(not t for t in trials):
        raise ValueError("need at least three nonempty trials and a valid cutoff")
    if any(len(t) > 16 for t in trials) or prod(bell(len(t)) for t in trials) > limit:
        raise ValueError("layout limit exceeded")
    groups = defaultdict(list)
    for layout in product(*(options(t) for t in trials)):
        flat = [row for group in layout for row in group]
        groups[len(flat)].append(peters_lower(flat))
    return [
        {
            "trials": len(trials),
            "comparisons": k,
            "layouts": len(ps),
            "flagged": sum(p < alpha for p in ps),
            "minimum": min(ps),
            "maximum": max(ps),
        }
        for k, ps in sorted(groups.items())
    ]
