"""Cape rainfall and survey biomass, 1984–2022, omitting 2021."""

import hashlib
import re
import sys
from pathlib import Path

import numpy as np
import pymupdf

import refuge


def rows(page, end, width):
    part = page.get_text().split(end)[0]
    part = part[part.index("1984 \n") :]
    part = re.sub(r",\s+(?=\d{3}\b)", ",", part)
    chunks = re.split(r"(?m)^((?:19|20)\d\d)\s", part)[1:]
    result = []
    assert list(map(int, chunks[::2])) == list(range(1984, 2023))
    for year, s in zip(chunks[::2], chunks[1::2]):
        if year == "2021":
            assert s.strip() == "No comparable estimates"
            continue
        r = s.replace(",", "").split()
        assert len(r) == width, (year, r)
        result.append(list(map(float, r)))
    return np.array(result).reshape(-1, 3, width // 3)


def survey(path):
    assert (
        hashlib.sha256(path.read_bytes()).hexdigest()
        == "47d3cbcde290b8d12c16e5bf7e09f7687bbccd8353f2e0a5a25518c829423be0"
    )
    with pymupdf.open(path) as pdf:
        total = rows(pdf[3], "Long-term", 6)[:, :, 0]
        bins = rows(pdf[4], "Average", 9)
    w, e, p = bins.transpose(2, 0, 1)
    return w, e, p, total


years = np.array([*range(1984, 2021), 2022])


def rain(a, lag=0):
    col = np.arange(35, 136, 5)
    shore = refuge.sites(a)[col]
    return np.stack([a[years[:, None] - 1981 + lag, shore - t, col] for t in (0, 18)])


def low(x, n):
    limit = np.sort(x, axis=0)[n - 1]
    result = x <= limit
    assert (result.sum(axis=0) == n).all()
    return result


def compare(rainfall, fish, n):
    dry = low(rainfall, n)
    low_stock = low(fish, n)
    overlaps = dry.T.astype(int) @ low_stock.astype(int)
    return overlaps.sum(0), overlaps.min(0), overlaps.max(0)


def allocations(weights, n):
    # Number of ways to place n distinct low survey years on the rainfall history.
    from collections import Counter

    counts = [Counter() for _ in range(n + 1)]
    counts[0][0] = 1
    for value in weights:
        for i in range(n, 0, -1):
            counts[i].update({k + int(value): v for k, v in counts[i - 1].items()})
    return counts[n]


def reference(dry, flags):
    from math import comb

    c = allocations(dry, 9)
    size = comb(len(dry), 9)
    assert sum(c.values()) == size
    print("equal weight placements", size, "2.5/50/97.5 percentiles")
    print(
        *(
            next(
                k
                for k in sorted(c)
                if 1000 * sum(c[i] for i in c if i <= k) >= p * size
            )
            for p in (25, 500, 975)
        )
    )
    scores = dry @ flags
    print(
        "placements >= observed",
        *(sum(v for k, v in c.items() if k >= score) for score in scores),
    )
    rotated = np.stack([dry @ np.roll(flags, j, axis=0) for j in range(len(dry))])
    print("cyclic shifts >= observed (includes observed)", *(rotated >= scores).sum(0))
    print("individual stock flags all/any low, joint inland counts, no low stock")
    for mode in [flags[:, :3].all(1), flags[:, :3].any(1), ~flags[:, :3].any(1)]:
        print(mode.sum(), dry @ mode)
    print("both east and west summed biomass low", dry @ (flags[:, 4] & flags[:, 5]))


def capacity(inland, coast, flags):
    # At most one party per dry inland origin. Local rain route used first.
    local = inland & ~coast
    need = (inland & coast).sum(1)
    print("local first", local.sum(), "remaining", need.sum(), "peak", need.max())
    print(
        "capacity, additional admissions with eastern total qualifying: all sites / only after local option / best possible every year after local"
    )
    for cap in [1, 3, 5, 10, 15, 21]:
        print(
            cap,
            np.minimum(cap, inland.sum(1)) @ ~flags[:, 4],
            np.minimum(cap, need) @ ~flags[:, 4],
            np.minimum(cap, need).sum(),
        )
    print("capacity 5 after local by stock rule", *(np.minimum(5, need) @ ~flags))
    print("remaining need by year")
    for i in np.flatnonzero(need):
        print(years[i], need[i], int(flags[i, 4]))


def stress(inland, coast, fish):
    print("sample size, cutoff, joint need, unlimited, cap 5, cap 5 all years open")
    for keep, n in [(years > 0, i) for i in [5, 9, 10, 14]] + [
        (years < 2003, 5),
        (years >= 2003, 5),
        (~np.isin(years, [1984, 2016, 2017, 2018]), 8),
    ]:
        need = (low(inland[keep], n) & low(coast[keep], n)).sum(1)
        available = ~low(fish[keep, 4], n)
        print(
            sum(keep),
            n,
            need.sum(),
            need @ available,
            np.minimum(5, need) @ available,
            np.minimum(5, need).sum(),
        )


def main(path, root):
    w, e, p, total = survey(path)
    assert (abs(w / (w + e) - p) <= 0.00051).all()
    print(
        "Table 3 sum vs Table 2, >5 percent relative to Table 2, year index species 0/1/2 difference t"
    )
    for i, j in np.argwhere(abs(w + e - total) > 0.05 * total):
        print(years[i], j, int(w[i, j] + e[i, j] - total[i, j]))
    a = refuge.read(root)
    fish = np.column_stack([e, e[:, :2].sum(1), e.sum(1), w.sum(1)])
    print("columns: eastern anchovy sardine herring anchovy+sardine all | western all")
    coast, inland = rain(a)
    for name, r in [
        ("inland", inland),
        ("shore", coast),
        ("previous inland", rain(a, -1)[1]),
        ("next inland", rain(a, 1)[1]),
    ]:
        for n in (5, 9, 10, 14):
            sums, mn, mx = compare(r, fish, n)
            print(name, n, 21 * n, round(21 * n * n / len(r), 2), *sums)
            if name == "inland" and n == 9:
                print("individual sites min/max", *mn, "/", *mx)
    dry = low(inland, 9).sum(1)
    flags = low(fish, 9)
    reference(dry, flags)
    capacity(low(inland, 9), low(coast, 9), flags)
    stress(inland, coast, fish)
    print("year with any dry inland sites, number dry, low stock flags")
    for i in np.flatnonzero(dry):
        print(years[i], dry[i], *flags[i].astype(int))
    print("period, starts, reference, overlaps")
    for keep, n in [
        (years < 2003, 5),
        (years >= 2003, 5),
        (~np.isin(years, [2016, 2017, 2018]), 9),
        (~np.isin(years, [1984, 2016, 2017, 2018]), 8),
    ]:
        print(
            years[keep][0],
            years[keep][-1],
            sum(keep),
            21 * n,
            round(21 * n * n / sum(keep), 2),
            *compare(inland[keep], fish[keep], n)[0],
        )
    print("drop one year and rerank nine lows, min/max")
    v = np.stack([compare(inland[years != y], fish[years != y], 9)[0] for y in years])
    print(*v.min(0), "/", *v.max(0))
    print(
        "coincident sites at coast and inland, ocean and coastal rain low among inland dry by stock"
    )
    both = low(inland, 9) & low(coast, 9)
    print(both.sum(), *(both.sum(1) @ flags))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
