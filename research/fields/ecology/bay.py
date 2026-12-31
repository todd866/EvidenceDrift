"""Reconstruct published aggregates. Emit no individual records."""

import hashlib
import sys
from collections import defaultdict
from math import sqrt
from pathlib import Path
from statistics import mean, stdev

import pymupdf


def samples(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "88593a53142a0d98e61cc0f28e6a6e1c62c053d2348564a8082dd2ba480bf2c1"
    )
    with pymupdf.open(path) as doc:
        words = doc[69].get_text("words")
    cells = defaultdict(list)
    for x, y, _, _, s, *_ in words:
        if 570 <= x < 590 and 42 < y < 420:
            cells[round(y)].append((x, s))
    v = [
        round(10 * float("".join(w for _, w in sorted(parts))))
        for _, parts in sorted(cells.items())
    ]
    assert len(v) == 36
    # Successful rows only. Two Piet se Bank rows accompany Matjes in the thesis.
    return v[:7] + v[9:18], v[22:23], v[7:9], v[18:22] + v[23:]


def describe(a, b):
    gap = mean(a) - mean(b)
    se = sqrt(
        ((len(a) - 1) * stdev(a) ** 2 + (len(b) - 1) * stdev(b) ** 2)
        / (len(a) + len(b) - 2)
        * (1 / len(a) + 1 / len(b))
    )
    print(
        "n mean sd",
        len(a),
        round(mean(a) / 10, 3),
        round(stdev(a) / 10, 3),
        len(b),
        round(mean(b) / 10, 3),
        round(stdev(b) / 10, 3),
        "gap and pooled t",
        round(gap / 10, 3),
        round(gap / se, 3),
    )
    pairs = [x - y for x in a for y in b]
    print(
        "greater equal lower",
        sum(d > 0 for d in pairs),
        pairs.count(0),
        sum(d < 0 for d in pairs),
    )
    print(
        "minimum errors over single cut (above -> Robberg)",
        min(sum(x <= t for x in a) + sum(x > t for x in b) for t in [0] + a + b),
    )
    print("minimum gap after deleting k high Robberg and k low Matjes")
    print(
        *(
            round((mean(sorted(a)[:-k]) - mean(sorted(b)[k:])) / 10, 3)
            for k in range(1, 7)
        )
    )


def main(path):
    r, early, p, m = samples(path)
    for v in [m, p + m]:
        print(
            "n sum sumsq centred numerator in tenths",
            len(v),
            sum(v),
            sum(x * x for x in v),
            len(v) * sum(x * x for x in v) - sum(v) ** 2,
        )
    for a, b in [(r + early, p + m), (r, m), (r + early, m), (r, p + m)]:
        describe(a, b)
    print(
        "minimum SD if all 19 retained among 33",
        round(sqrt(sum((x - mean(p + m)) ** 2 for x in p + m) / 32) / 10, 3),
    )
    print("Wilton backed/double per 100 segments, Nelson Bay, Matjes")
    print(round(2700 / 73, 2), round(14700 / 89, 2))
    print("Matjes backed required with 89 segments to exceed 27/73", 27 * 89 // 73 + 1)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
