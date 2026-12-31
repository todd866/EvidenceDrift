"""Reanalyse fossil tooth series from Mendeley Data sbccnr2d6p.2."""

from collections import defaultdict
from hashlib import sha256
from io import BytesIO
from itertools import combinations
from math import comb
from statistics import mean
from subprocess import check_output
from zipfile import ZipFile

import numpy as np
import openpyxl


def source():
    url = "https://data.mendeley.com/public-api/zip/sbccnr2d6p/download/2"
    data = check_output(["curl", "-fsSL", "--retry", "2", url])
    with ZipFile(BytesIO(data)) as archive:
        data = archive.read(next(n for n in archive.namelist() if n.endswith(".xlsx")))
    assert (
        sha256(data).hexdigest()
        == "733389e0c66e0d812ca89f6a85e97d7b8b2606719ed9a5bc3de89f45ae6d53d6"
    )
    return openpyxl.load_workbook(BytesIO(data), data_only=True)


def data():
    rows = list(source().active.values)[1:]
    measured = [r for r in rows if r[13]]
    assert len(measured) == 300
    teeth = defaultdict(list)
    for r in measured:
        if r[9] != "M3":
            continue
        assert r[1] == r[13].replace(" ", "")
        assert r[1].split("-")[0] == str(r[0]) + "A"
        teeth[(r[0], r[6])].append([r[2], r[14], r[16]])
    result = []
    for (_, genus), series in teeth.items():
        a = np.array(series)
        assert np.all(np.diff(a[:, 0]) > 0)
        result.append((genus, a))
    print(
        "measured, M3 rows, M3 teeth",
        len(measured),
        sum(len(a) for _, a in result),
        len(result),
    )
    return result


def expected(values, k):
    # Count the subsets in which each observation is the maximum or minimum.
    n = len(values)
    w = [comb(j, k - 1) - comb(n - 1 - j, k - 1) for j in range(n)]
    return np.array(w) @ np.sort(values, axis=0) / comb(n, k)


def summary(a, mode):
    n = len(a)
    if mode == "means":
        return a.mean(axis=0)
    if mode == "full":
        return np.ptp(a, axis=0)
    if mode == "first":
        return np.ptp(a[:4], axis=0)
    if mode == "window":
        return np.mean([np.ptp(a[j : j + 4], axis=0) for j in range(n - 3)], axis=0)
    k = int(mode)
    exact = np.mean(
        [np.ptp(a[list(ix)], axis=0) for ix in combinations(range(n), k)], axis=0
    )
    np.testing.assert_allclose(expected(a, k), exact, atol=1e-12)
    return exact


def comparison(items, mode, detail=False):
    arr = np.array([summary(a, mode) for _, a in items])
    ref = np.array([g == "Redunca" for g, _ in items])
    r = arr[ref].mean(axis=0)
    o = arr[~ref].mean(axis=0)
    delta = o - r

    def fmt(x):
        return " ".join(f"{z:.3f}" for z in x)

    print(mode, len(arr), fmt(r), "/", fmt(o), "/", fmt(delta))
    if detail:
        inds = np.array(list(combinations(range(len(arr)), int(sum(ref)))))
        sums = arr[inds].sum(axis=1)
        perm = (arr.sum(axis=0) - sums) / sum(~ref) - sums / sum(ref)
        print(
            "label permutations",
            len(inds),
            "two-sided",
            fmt((abs(perm) >= abs(delta) - 1e-10).mean(axis=0)),
        )
        loo = []
        for genus in sorted({g for g, _ in items} - {"Redunca"}):
            mask = np.array([g not in ("Redunca", genus) for g, _ in items])
            loo.append(arr[mask].mean(axis=0) - r)
        print(
            "drop one other label",
            fmt(np.min(loo, axis=0)),
            "to",
            fmt(np.max(loo, axis=0)),
        )
        # Bootstrap teeth, preserving all measurements together in each draw.
        rng = np.random.default_rng(20261231)

        def resample(x):
            return x[rng.integers(len(x), size=(20000, len(x)))].mean(axis=1)

        lo, hi = np.quantile(
            resample(arr[~ref]) - resample(arr[ref]), [0.025, 0.975], axis=0
        )
        print("bootstrap", fmt(lo), "to", fmt(hi))


def paired(teeth):
    for ref in (True, False):
        subset = [a for g, a in teeth if (g == "Redunca") == ref and len(a) >= 4]
        print("reedbuck" if ref else "other", len(subset))
        for mode in ("raw", "differences"):
            series = [
                a[:, 1:] if mode == "raw" else np.diff(a[:, 1:], axis=0) for a in subset
            ]
            corr = np.array([np.corrcoef(x.T)[0, 1] for x in series])
            print(
                mode,
                "positive",
                int(sum(corr > 0)),
                "median",
                round(float(np.median(corr)), 3),
            )
        for lo, hi in ((2, 3), (5, 8), (8, 12)):
            summaries = []
            for a in subset:
                pairs = np.array(
                    [y - x for x, y in combinations(a, 2) if lo <= y[0] - x[0] < hi]
                )
                if len(pairs):
                    summaries.append(
                        [
                            *np.abs(pairs).mean(axis=0),
                            np.mean(pairs[:, 1] * pairs[:, 2] > 0),
                        ]
                    )
            print(
                "separation",
                lo,
                hi,
                "n",
                len(summaries),
                "distance |C| |O| concordant",
                *(f"{v:.3f}" for v in np.mean(summaries, axis=0)),
            )


def run():
    teeth = data()
    paired(teeth)
    print(
        "label: teeth, retained >=4, mean full span mm, mean four-draw carbon and oxygen ranges"
    )
    for genus in sorted({g for g, _ in teeth}):
        group = [a for g, a in teeth if g == genus]
        keep = [a for a in group if len(a) >= 4]
        print(
            genus,
            len(group),
            len(keep),
            round(mean(float(np.ptp(a[:, 0])) for a in keep), 3),
            *(f"{v:.3f}" for v in np.mean([expected(a, 4)[1:] for a in keep], axis=0)),
        )
    print(
        "mode n | reedbuck / other / other minus reedbuck | each position (means) or span mm, carbon, oxygen"
    )
    for k in (2, 3, 4, 5, 6):
        group = [(g, a) for g, a in teeth if len(a) >= k]
        if k == 4:
            for mode in ("means", "full", "first", "window"):
                comparison(group, mode, mode == "means")
        comparison(group, str(k), k == 4)
    print("drop uncertain genus")
    comparison([(g, a) for g, a in teeth if len(a) >= 4 and "?" not in g], "4")
    print("span 6 to 20 mm")
    comparison(
        [(g, a) for g, a in teeth if len(a) >= 4 and 6 <= np.ptp(a[:, 0]) <= 20], "4"
    )


if __name__ == "__main__":
    run()
