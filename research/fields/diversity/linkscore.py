"""Resample linked segments jointly across targets and reference genomes."""

import sys
from pathlib import Path
import numpy as np
from hublink import N, LENGTH, inputs, SIZES


def sharing(blocks, denom):
    # Batches x groups x (K,T,U,derived count)
    total = (
        blocks[:, :3, 3][:, None, :] if denom == "reference" else blocks[:, :, 3, None]
    )
    return blocks[:, :, :3] / total


def score(das, shares, method):
    target = das[:, 7:, :]
    east = das[:, 4:5, :]
    base = das[:, 6:7, :] if method in ("basal", "known") else das[:, 5:6, :]
    if method == "raw":
        return target[:, :, 0], np.ones_like(target[:, :, 0])
    if method == "known":
        w, b, e = np.tile(shares, (2, 1)).T
        return (
            target[:, :, 0] - b * base[:, :, 0] - e * east[:, :, 0]
        ) / w, np.broadcast_to(w, target.shape[:2])
    pivot = das[:, :2, 2].mean(1, keepdims=True)
    b = np.maximum(0, (pivot - target[:, :, 2]) / (pivot - base[:, :, 2]))
    if method == "givenB":
        b = np.tile(shares[:, 1], 2)
    west = das[:, 3:4, 1]
    # Direct rearrangement of the linear system with nonnegative components.
    e = np.clip(
        (target[:, :, 1] - b * base[:, :, 1] - (1 - b) * west) / (east[:, :, 1] - west),
        0,
        1 - b,
    )
    w = 1 - b - e
    k = np.divide(
        target[:, :, 0] - b * base[:, :, 0] - e * east[:, :, 0],
        w,
        out=np.full_like(w, np.nan),
        where=w > 0,
    )
    return k, w


def comparisons(k, w):
    diff = k[:, :4, None] - k[:, None, 4:]
    eligible = (w[:, :4, None] >= 0.75) & (w[:, None, 4:] >= 0.75)
    return diff, eligible


def resample(blocks, n, reps, seed):
    rng = np.random.default_rng(seed)
    weights = rng.multinomial(n, np.full(len(blocks), 1 / len(blocks)), size=reps)
    return (weights @ blocks.reshape(len(blocks), -1)).reshape(reps, 15, 4)


def sensitivity(root):
    rows = []
    import openpyxl

    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)

    def table(i):
        return list(book["Supplementary Data " + str(i)].values)[3:]

    t = {r[0]: r[2] for r in table(3)}
    z = {r[2]: r[5] for r in table(10)}
    west = np.mean([t[n] for n in ("Sunghir", "Krems", "Vestonice16", "Muierii")])
    for g, b, k, e, w in table(11):
        if g not in (
            "DashtiKozy_BA",
            "Dzharkutan_BA",
            "Kashkarchi_BA",
            "SappaliTepe_BA",
        ):
            continue
        eastern = (
            t["Han"]
            if z[g] < -3
            else t["Onge"]
            if z[g] > 3
            else (t["Han"] + t["Onge"]) / 2
        )
        gain = (eastern - t["Gumuz"]) / (eastern - west)
        increase = (w - 0.75) / gain
        rows.append((g, increase))

        def frac(q):
            return (eastern - t[g] - q * (eastern - t["Gumuz"])) / (eastern - west)

        assert abs(frac(b) - w) < 1e-10 and abs(frac(b + increase) - 0.75) < 1e-10
        assert b + increase < 0.25
        print(
            g,
            "T east, west, Gumuz, W, B, gain, B increase to .75",
            np.round([eastern, west, t["Gumuz"], w, b, gain, increase], 7),
        )
    book.close()
    return rows


def report(root, file):
    sensitivity(root)
    shares = inputs(root)[1]
    y = np.load(file)
    blocks = y["counts"]
    assert blocks.shape == (N, 2, 15, 4)
    print("blocks, bp per block, diploid samples", N, LENGTH, sum(SIZES))
    print("trees, sites by arm", y["totals"].sum(0))
    print("KOS,TIA,UST denominators and shared counts pooled separately")
    effects = []
    for arm in [0, 1]:
        counts = blocks[:, arm]
        whole = counts.sum(0, keepdims=True)
        a = sharing(whole, "reference")[0]
        gain = (a[4, 1] - a[5, 1]) / (a[4, 1] - a[3, 1])
        b = (a[:2, 2].mean() - a[7:, 2]) / (a[:2, 2].mean() - a[5, 2])
        err = b - np.tile(shares[:, 1], 2)
        print(
            "T east, African proxy, west, gain",
            np.round([a[4, 1], a[5, 1], a[3, 1], gain], 6),
        )
        print("estimated B minus input", err.round(6))
        np.testing.assert_allclose(
            score(a[None], shares, "givenB")[1][0]
            - score(a[None], shares, "proxy")[1][0],
            gain * err,
            atol=1e-10,
        )
        print("rate", (0.0026, 0.0016)[arm])
        # Eight disjoint 384 Mb subpanels without bootstrap duplication.
        segments = counts.reshape(8, 128, 15, 4).sum(axis=1)
        for method in ("known", "proxy", "basal"):
            sk, sw = score(sharing(segments, "reference"), shares, method)
            delta, qualified = comparisons(sk, sw)
            print(
                "disjoint",
                method,
                "correct counts",
                (delta > 0).sum(axis=(1, 2)),
                "eligible counts",
                qualified.sum(axis=(1, 2)),
            )
        for size in (128, N):
            draws = resample(counts, size, 2000, 20270101 + size + arm)
            print(
                "blocks per resample",
                size,
                "method, finite fraction, success among finite, pair range, eligible fraction, success if eligible",
            )
            for denominator in ("reference", "target"):
                d = sharing(draws, denominator)
                for method in ("raw", "known", "proxy", "givenB", "basal"):
                    k, w = score(d, shares, method)
                    diff, ok = comparisons(k, w)
                    good = np.isfinite(diff)
                    win = diff > 0
                    rates = win.sum(0) / good.sum(0)
                    print(
                        denominator,
                        method,
                        *[
                            "%.4f" % v
                            for v in [
                                good.mean(),
                                win[good].mean(),
                                rates.min(),
                                rates.max(),
                            ]
                        ],
                        *[
                            ("%.4f" % v)
                            for v in (ok.mean(), win[ok].mean() if ok.any() else np.nan)
                        ]
                        if method in ("proxy", "givenB", "basal")
                        else [],
                    )
                    if size == N and denominator == "reference":
                        if method == "proxy":
                            effects.append(
                                (np.mean(diff, axis=(1, 2)), ok.mean(axis=(1, 2)))
                            )
                            print(
                                "resampled mean W minus input",
                                np.round(np.mean(w, 0) - np.tile(shares[:, 0], 2), 5),
                            )
                            print("all eight qualify", np.all(w >= 0.75, axis=1).sum())
                            print(
                                "valid fractions among 16 pairs, quantiles",
                                np.quantile(ok.mean(axis=(1, 2)), [0.025, 0.5, 0.975]),
                            )

                        obs, prop = score(sharing(whole, denominator), shares, method)
                        print("full K", obs[0].round(6))
                        if method in ("proxy", "givenB", "basal"):
                            print("full W", prop[0].round(5))
                            print("eligibility frequency", (w >= 0.75).mean(0).round(4))
                        print(
                            "success frequency WEA rows vs WEA2 columns", rates.round(4)
                        )
                        mean = np.nanmean(diff, axis=(1, 2))
                        print(
                            "mean K gap and block bootstrap interval",
                            round(obs[0, :4].mean() - obs[0, 4:].mean(), 6),
                            np.quantile(mean, [0.025, 0.975]).round(6),
                        )

    for i, desc in enumerate(("mean corrected K gap", "eligible fraction")):
        print(
            "archive minus alternate",
            desc,
            "bootstrap difference quantiles",
            np.quantile(effects[0][i] - effects[1][i], [0.025, 0.5, 0.975]).round(6),
        )


if __name__ == "__main__":
    report(Path(sys.argv[1]), sys.argv[2])
