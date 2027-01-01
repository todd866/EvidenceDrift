"""Constructive lower bounds using the same screened inputs as saeterms.py."""

import saeterms as s
from pathlib import Path
from collections import Counter
from itertools import combinations, product
from hashlib import sha256
import json

pins = {
    2025: "a83d12652ccd92771065536b90aa54a75d8981d7468bf365002e0c9c63ab680e",
    2026: "b695ecea852c08941dcac27ea3b7c177a93808ea874cf6f0dd1652915a696da6",
}


def options(x):
    n, u, c = x
    c = c.copy()
    blocks = []
    while True:
        if max(c) > u or sum(c) < u or sum(c) > 4 * u:
            break
        low, high = s.limits((u, u, c), 4)
        if low <= high:
            yield len(blocks), low, high, c.copy(), blocks.copy()
        ids = sorted(range(len(c)), key=lambda i: -c[i])[:4]
        if len(ids) < 4 or c[ids[0]] < 4 or c[ids[-1]] < 2:
            break
        for j, w in zip(ids, (4, 2, 2, 2)):
            c[j] -= w
        blocks.append(ids)
        u -= 4


def witness(x, op, h):
    n, u, cols = x
    t, _, _, c, blocks = op
    singles = [max(0, z - h) for z in c]
    left = u - 4 * t - h - sum(singles)
    for j, z in enumerate(c):
        take = min(left, z - singles[j])
        singles[j] += take
        left -= take
    assert left == 0
    rows = [[] for _ in range(h)]
    idx = 0
    for j, z in enumerate(c):
        for _ in range(z - singles[j]):
            rows[idx % h].append(j)
            idx += 1
    assert all(2 <= len(row) <= 4 for row in rows)
    rows.extend([j] for j, count in enumerate(singles) for _ in range(count))
    paircounts = []
    for odd in (0, 1):
        mat = rows + [
            [base] + [j for j, on in zip(trio, bits) if on]
            for base, *trio in blocks
            for bits in product(range(2), repeat=3)
            if sum(bits) % 2 == odd
        ]
        assert len(mat) == u <= n and all(
            1 <= len(r) <= 4 and len(set(r)) == len(r) for r in mat
        )
        counts = Counter(i for row in mat for i in row)
        assert [counts[i] for i in range(len(cols))] == cols
        assert sum(len(row) >= 2 for row in mat) == h + (3 + odd) * t
        paircounts.append(
            Counter(p for row in mat for p in combinations(sorted(row), 2))
        )
    assert paircounts[0] == paircounts[1]
    return h + 3 * t, h + 4 * t


def search(x):
    n, m = x[0][0], x[1][0]
    best = 0
    for a, b in product(options(x[0]), options(x[1])):
        t, l, r = a[:3]
        v, j, k = b[:3]
        if t * m + v * n <= 2 * best:
            continue
        for h in range(l, r + 1):
            # Choose the second residual count nearest the common midpoint.
            z = min(k, max(j, ((2 * h + 7 * t) * m - 7 * v * n + n) // (2 * n)))
            margin = min(
                (h + 4 * t) * m - (z + 3 * v) * n, (z + 4 * v) * n - (h + 3 * t) * m
            )
            if margin > best:
                best = margin
                chosen = a, b, h, z
    if not best:
        return None
    a, b, h, z = chosen
    l, r = witness(x[0], a, h)
    j, k = witness(x[1], b, z)
    assert min(r * m - j * n, k * n - l * m) == best > 0
    return best / (n * m), [n, l, r, m, j, k]


def run():
    summary = []
    for year, pin in pins.items():
        cache = Path(f"sae{year}.json")
        studies = json.loads(cache.read_bytes()) if cache.exists() else s.fetch(year)
        rows = {
            r["protocolSection"]["identificationModule"]["nctId"]: s.screen(r)
            for r in studies
        }
        assert len(rows) == len(studies)
        assert (
            sha256(
                json.dumps(rows, sort_keys=True, separators=(",", ":")).encode()
            ).hexdigest()
            == pin
        )
        for key, x in sorted(rows.items()):
            if isinstance(x, str):
                continue
            status = s.label(x, 4)
            result = search(x) if status == "either" else None
            if result:
                print(key, *result)
            summary.append(
                (year, min(g[0] for g in x), status, result[0] if result else 0)
            )
    for year in (2025, 2026, None):
        for minimum in (0, 100, 300):
            subset = [
                (status, d)
                for y, n, status, d in summary
                if (not year or year == y) and n >= minimum
            ]
            print(
                year,
                minimum,
                len(subset),
                Counter(status for status, d in subset),
                [
                    sum(d > 0 and d >= cut for status, d in subset)
                    for cut in (0, 0.005, 0.01, 0.02, 0.05)
                ],
            )


if __name__ == "__main__":
    run()
