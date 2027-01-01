"""Sharp counts for separate binary scale margins. No individual data needed."""

from collections import defaultdict
from contextlib import redirect_stdout
from io import StringIO
from itertools import product


def feasible(counts, n, k):
    assert 1 <= k <= len(counts) and all(0 <= c <= n for c in counts)
    return [
        m
        for m in range(n + 1)
        if sum(min(c, m) for c in counts) >= m * k
        and sum(max(c - m, 0) for c in counts) <= (n - m) * (k - 1)
    ]


def build(counts, n, k, m):
    # Continue around each ring across columns. A column never wraps twice.
    rows = [0] * n
    for offset, size, entries in [
        (0, m, [min(c, m) for c in counts]),
        (m, n - m, [max(c - m, 0) for c in counts]),
    ]:
        cursor = 0
        for j, x in enumerate(entries):
            for i in range(x):
                rows[offset + (cursor + i) % size] |= 1 << j
            cursor += x
    assert [sum((r >> j) & 1 for r in rows) for j in range(len(counts))] == list(counts)
    assert all((r.bit_count() >= k) == (i < m) for i, r in enumerate(rows))


def exhaustive():
    n = p = 4
    observed = defaultdict(set)
    for rows in product(range(1 << p), repeat=n):
        counts = tuple(sum((r >> j) & 1 for r in rows) for j in range(p))
        for k in range(1, p + 1):
            observed[counts, k].add(sum(r.bit_count() >= k for r in rows))
    assert len(observed) == (n + 1) ** p * p
    for (counts, k), ms in observed.items():
        assert set(feasible(counts, n, k)) == ms
        for m in ms:
            build(counts, n, k, m)


if __name__ == "__main__":
    exhaustive()
    with redirect_stdout(StringIO()):
        from rasolute import haz
    for j, n in [(2, 248), (4, 252)]:
        counts = [int(h[j]) for h in haz]
        print(
            "N, total, mean, max column", n, sum(counts), sum(counts) / n, max(counts)
        )
        for cap in [n, 191 if n == 248 else 154, max(counts)]:
            for k in range(1, 33):
                ms = feasible(counts, cap, k)
                for m in {min(ms), max(ms)}:
                    build(counts, cap, k, m)
                if k in (1, 4, 8, 12, 16, 20, 24, 28, 32):
                    print(cap, k, min(ms), max(ms))


def same_pairs(counts, n, blocks, chosen):
    # Four records per block. Even/odd parity on three columns leaves
    # each one- and two-column table unchanged, even within each block.
    p = len(counts)
    rest = n - 4 * blocks
    base = [0] * blocks
    spare = [0] * rest
    cursor = 0
    leftover = list(counts)
    for i in chosen:
        leftover[i] -= 2 * blocks
    capacities = [
        min(blocks, c // 4) if j not in chosen else 0 for j, c in enumerate(counts)
    ]
    assigned = [0] * p
    for _ in range(14 * blocks):
        j = max(
            (j for j in range(p) if assigned[j] < capacities[j]),
            key=lambda j: leftover[j],
        )
        assigned[j] += 1
        leftover[j] -= 4
    for j, x in enumerate(assigned):
        for i in range(x):
            base[(cursor + i) % blocks] |= 1 << j
        cursor += x
    assert all(r.bit_count() == 14 for r in base)
    for j, x in enumerate(leftover):
        assert 0 <= x <= rest
        for i in range(x):
            spare[(cursor + i) % rest] |= 1 << j
        cursor += x
    assert max(r.bit_count() for r in spare) - min(r.bit_count() for r in spare) <= 1
    worlds = []
    for parity in (0, 1):
        rows = spare + [
            r | sum(((v >> k) & 1) << j for k, j in enumerate(chosen))
            for r in base
            for v in range(8)
            if v.bit_count() % 2 == parity
        ]
        assert len(rows) == n
        cols = [sum(((r >> j) & 1) << i for i, r in enumerate(rows)) for j in range(p)]
        assert [c.bit_count() for c in cols] == counts
        pairs = [(x & y).bit_count() for j, x in enumerate(cols) for y in cols[:j]]
        assert len(pairs) == 496
        worlds.append((pairs, sum(r.bit_count() >= 16 for r in rows)))
    assert worlds[0][0] == worlds[1][0]
    return [w[1] for w in worlds]


if __name__ == "__main__":
    from rasolute import names

    chosen = [
        names.index(x)
        for x in ("Fatigue", "Role functioning", "Troubled with side-effects")
    ]
    for j, n in [(2, 248), (4, 252)]:
        counts = [int(h[j]) for h in haz]
        print("pair-preserving counts", n, same_pairs(counts, n, 32, chosen))
    chosen = [
        names.index(x)
        for x in (
            "Social functioning",
            "Role functioning",
            "Troubled with side-effects",
        )
    ]
    for j, cap in [(2, 191), (4, 154)]:
        counts = [int(h[j]) for h in haz]
        print("capped pair-preserving counts", cap, same_pairs(counts, cap, 24, chosen))
