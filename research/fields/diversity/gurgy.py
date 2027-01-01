"""Aggregate reanalysis of Rivollat et al. (2023), CC BY 4.0, tables 1, 8, 20."""

from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from math import comb, prod
from pathlib import Path
import sys
from zipfile import ZipFile
from openpyxl import load_workbook


def read(path):
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "be6283830662ff40d1b629129bff5f15a0fc65a5aff60b89380ff10752b0c400"
    )
    with ZipFile(path) as z:

        def table(k):
            (name,) = [
                n
                for n in z.namelist()
                if n.startswith(f"Supp_tables_zip/Supplementary_table_{k}_")
            ]
            with BytesIO(z.read(name)) as f:
                return list(
                    load_workbook(f, read_only=True, data_only=True).active.values
                )

        meta, links, matrix = map(table, [1, 8, 20])
    ids = matrix[2][1:]
    assert len(set(ids)) == len(ids) == 94 and tuple(r[0] for r in matrix[3:]) == ids
    d = {i: dict(zip(ids, r[1:], strict=True)) for i, r in zip(ids, matrix[3:])}
    assert all(d[i][j] == d[j][i] >= 0 for i in ids for j in ids)
    assert all(d[i][i] == 0 for i in ids)
    assert len(links) - 1 == comb(len(ids), 2)
    assert {frozenset(r[:2]) for r in links[1:]} == {
        frozenset(p) for p in combinations(ids, 2)
    }
    e = {frozenset(r[:2]) for r in links[1:] if r[2] == "FirstDegree"}
    g = {r[0]: r[4:7:2] for r in meta[1:] if r[0] in d}
    assert len(g) == sum(r[0] in d for r in meta[1:]) == len(ids)
    s = {
        p
        for p in e
        if len({g[i] for i in p}) == 1
        and all(g[i][0] in ("A", "B") and g[i][1] is not None for i in p)
    }
    return d, g, e, s


def patches(row, n):
    cut = sorted(row.values())[n - 1]
    core = {i for i, v in row.items() if v < cut}
    ties = [i for i, v in row.items() if v == cut]
    return [core.union(t) for t in combinations(ties, n - len(core))]


def null(groups, edges):
    """Expected count and probability of no edge for each block and draw size."""
    blocks = defaultdict(set)
    for i, k in groups.items():
        blocks[k].add(i)
    result = {}
    for k, b in blocks.items():
        edges_here = [p for p in edges if p <= b]
        n = len(b)
        for t in range(n + 1):
            avg = len(edges_here) * comb(t, 2) / comb(n, 2) if n >= 2 else 0
            zero = 1
            if edges_here and t >= 2:
                zero = sum(
                    not any(p <= set(c) for p in edges_here) for c in combinations(b, t)
                ) / comb(n, t)
            result[k, t] = avg, zero
    return result


def analyze(d, g, e, s, n):
    moments = null(g, s)
    sums = Counter()
    covered = set()
    ties = 0
    for row in d.values():
        ps = patches(row, n)
        ties += len(ps) > 1
        for p in ps:
            refs = [moments[k, t] for k, t in Counter(g[i] for i in p).items()]
            hits = {a for a in s if a <= p}
            covered.update(hits)
            vals = (
                sum(a <= p for a in e),
                len(hits),
                bool(hits),
                sum(m for m, z in refs),
                1 - prod(z for m, z in refs),
            )
            for j, x in enumerate(vals):
                sums[j] += x / len(ps)
    f = comb(n, 2) / comb(len(d), 2)
    return (
        ties,
        len(covered),
        len(e) * f,
        len(s) * f,
        *(sums[i] / len(d) for i in range(5)),
    )


def cliques(d, s):
    groups = {frozenset({i}.union(*(p for p in s if i in p))) for i in d}
    assert sum(map(len, groups)) == len(d)
    assert {frozenset(p) for c in groups for p in combinations(c, 2)} == s
    return sorted([c for c in groups if len(c) > 1], key=lambda c: tuple(sorted(c)))


def recovered(d, groups, n):
    print(
        "sample group-size groups random-complete mean-complete mean-touched ever-complete"
    )
    for size in sorted(set(map(len, groups))):
        target = [c for c in groups if len(c) == size]
        full = touch = 0
        seen = set()
        for row in d.values():
            ps = patches(row, n)
            for p in ps:
                hit = {c for c in target if c <= p}
                seen.update(hit)
                full += len(hit) / len(ps)
                touch += sum(bool(c & p) for c in target) / len(ps)
        print(
            n,
            size,
            len(target),
            *(
                f"{v:.6f}"
                for v in (
                    len(target) * comb(n, size) / comb(len(d), size),
                    full / len(d),
                    touch / len(d),
                )
            ),
            len(seen),
        )


def main(path):
    d, g, e, s = read(path)
    print(
        "records, first degree, within A or B and same known generation",
        len(d),
        len(e),
        len(s),
    )
    print(
        "n ties covered random-all random-same local-all local-same local-hit matched-same matched-hit"
    )
    for n in (4, 8, 12, 16, 24, 32):
        a, b, *x = analyze(d, g, e, s, n)
        print(n, a, b, *(f"{v:.6f}" for v in x))

    groups = cliques(d, s)
    weights = Counter()
    for row in d.values():
        ps = patches(row, 8)
        assert len(ps) in (1, 2)
        for p in ps:
            for c in groups:
                k = len(c & p)
                w = 2 // len(ps)
                if k == len(c):
                    weights[k] += w
                else:
                    weights["partial"] += w * comb(k, 2)
            weights["all"] += w * sum(a <= p for a in s)
    print("double weights n=8 links, complete groups by size 2-5, partial links")
    print(*(weights[k] for k in ("all", 2, 3, 4, 5, "partial")))
    print(
        "sample, weighted centers with link, with complete group, link but no complete group, with partial group contributing link"
    )
    for n in (4, 8, 12, 16, 24, 32, 48):
        totals = Counter()
        for row in d.values():
            ps = patches(row, n)
            for p in ps:
                hit = any(a <= p for a in s)
                full = any(c <= p for c in groups)
                partial = any(2 <= len(c & p) < len(c) for c in groups)
                for k, v in enumerate((hit, full, hit and not full, partial)):
                    totals[k] += v / len(ps)
        print(n, *(totals[i] for i in range(4)))
    for n in (4, 8, 16, 24, 32, 48):
        recovered(d, groups, n)


if __name__ == "__main__":
    main(Path(sys.argv[1]))
