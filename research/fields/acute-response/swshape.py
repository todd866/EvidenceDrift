"""S1826. Exact extremal counts from marginal frequencies, no patient data."""

from contextlib import redirect_stdout
from io import StringIO
from fractions import Fraction as F
from itertools import product

with redirect_stdout(StringIO()):
    from swbridge import rows, other, serious


def minimum(n, cols, k):
    # r rows can absorb at most r ones per column. Balance the rest cyclically.
    for r in range(n + 1):
        if sum(max(0, x - r) for x in cols) <= (k - 1) * (n - r):
            loads = [0] * n
            offset = 0
            for x in cols:
                for i in range(min(r, x)):
                    loads[i] += 1
                for _ in range(max(0, x - r)):
                    loads[r + offset % (n - r)] += 1
                    offset += 1
            assert sum(loads) == sum(cols) and sum(t >= k for t in loads) == r
            return r
    raise AssertionError


def bounds(n, cols, k):
    return minimum(n, cols, k), n - minimum(n, [n - x for x in cols], len(cols) + 1 - k)


def test():
    for n, m in [(3, 4), (4, 3)]:
        sets = {}
        for bits in product(range(2), repeat=n * m):
            cols = tuple(sorted(sum(bits[i::m]) for i in range(m)))
            loads = [sum(bits[i : i + m]) for i in range(0, n * m, m)]
            for k in range(1, m + 1):
                sets.setdefault((cols, k), set()).add(sum(x >= k for x in loads))
        for (cols, k), s in sets.items():
            assert bounds(n, cols, k) == (min(s), max(s))


def realize(cols, loads):
    # Bipartite Havel-Hakimi. Verify both margins from the actual witness.
    matrix = [set() for _ in loads]
    for j, x in sorted(enumerate(cols), key=lambda z: -z[1]):
        for i in sorted(range(len(loads)), key=lambda i: len(matrix[i]) - loads[i])[:x]:
            matrix[i].add(j)
    assert list(map(len, matrix)) == loads
    assert [sum(j in line for line in matrix) for j in range(len(cols))] == cols

    return matrix


def examples(p, q):
    # Each quartet shares five labels. Three more vary by parity.
    trio = sorted(range(len(p)), key=lambda j: -p[j])[:3]
    remain = p.copy()
    for j in trio:
        remain[j] -= 110
    bases = []
    for _ in range(55):
        base = set(
            sorted(
                (j for j in range(len(p)) if j not in trio), key=lambda j: -remain[j]
            )[:5]
        )
        bases.append(base)
        for j in base:
            remain[j] -= 4
    fixed = realize(remain, [8] * 110 + [6] * 18 + [5] * 134)
    comparator = realize(q, [8] * 44 + [9] * 94 + [7] * 338)

    def pairs(mat):
        return [
            [sum(i in line and j in line for line in mat) for j in range(28)]
            for i in range(28)
        ]

    versions = []
    for parity in [0, 1]:
        mat = fixed + [
            base | {j for j, b in zip(trio, bits) if b}
            for base in bases
            for bits in product(range(2), repeat=3)
            if sum(bits) % 2 == parity
        ]
        assert (
            len(mat) == 482 and [sum(j in line for line in mat) for j in range(28)] == p
        )
        versions.append(mat)
        print(
            trio,
            sum(len(line) >= 8 for line in mat),
            sum(len(line) >= 8 for line in comparator),
            sum(len(line) ** 2 for line in mat),
        )
    assert [
        sum(len(line) >= 8 for line in m)
        for m in [versions[0], comparator, versions[1]]
    ] == [110, 138, 165]
    assert pairs(versions[0]) == pairs(versions[1])


def run(expand):
    aliases = (
        {
            "alt increased": "alanine aminotransferase increased",
            "ast increased": "aspartate aminotransferase increased",
        }
        if expand
        else {}
    )
    cols = [[] for _ in range(6)]
    stable, reverse, unclear = [], [], []
    for row in rows:
        term, *values = ["".join(c.itertext()).strip() for c in row.findall("td")]
        key = term.casefold()
        key = aliases.get(key, key)
        if key not in other:
            assert not expand and key in ["alt increased", "ast increased"]
            continue
        p, q = [int(v.split()[0]) for v in values]
        a, b = other[key]
        c, d = serious.get(key, [0, 0])
        l, h = max(a, c), min(481, a + c)
        u, v = max(b, d), min(476, b + d)
        for col, val in zip(cols, [p, q, l, u, h, v]):
            col.append(val)
        x = F(p, 482) - F(q, 476)
        y, z = F(l, 481) - F(v, 476), F(h, 481) - F(u, 476)
        bucket = (
            stable
            if min(x * y, x * z) > 0
            else reverse if max(x * y, x * z) < 0 else unclear
        )
        bucket.append(term)
        if expand:
            print(term, *[round(float(i * 100), 3) for i in (x, y, z)])
    print("same", len(stable), "reverse", reverse, "uncertain", unclear)
    p, q, l, u, h, v = cols
    if expand:
        examples(p, q)
    print("totals", list(map(sum, cols)))
    print(
        "means",
        [round(sum(c) / n, 4) for c, n in zip(cols, [482, 476, 481, 476, 481, 476])],
    )

    def limits(n, m, a, b, c, d, k):
        return (
            minimum(n, a, k) / n
            - (m - minimum(m, [m - x for x in d], len(d) + 1 - k)) / m,
            (n - minimum(n, [n - x for x in c], len(c) + 1 - k)) / n
            - minimum(m, b, k) / m,
        )

    if expand:
        for k in range(1, len(p) + 1):
            left = limits(482, 476, p, q, p, q, k)
            right = limits(481, 476, l, u, h, v, k)
            assert all(lo < 0 < hi for lo, hi in [left, right])
            if k in (1, 5, 8, 10, 15, 28):
                print(
                    k,
                    bounds(482, p, k),
                    bounds(476, q, k),
                    [round(i * 100, 2) for i in left + right],
                )


if __name__ == "__main__":
    test()
    run(False)
    run(True)
