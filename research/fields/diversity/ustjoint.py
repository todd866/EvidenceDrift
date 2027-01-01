"""Joint segment and pair checks with synthetic ancestry on observed coordinates."""

import sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from ustsites import Panel, layout, ancestry, calls, dosage, D
from ustspan import gain, spans, curvature
from ustplot import panels
from ustpair import CUT, fitgrid


def windows(x):
    return x[..., 180:-1].reshape(*x.shape[:-1], 980, 10).mean(axis=-1)


def select(excess):
    counts = np.array([len(row) for row in excess])
    rate = np.array([1 / row.mean() for row in excess])
    result = np.empty(len(rate))
    for n in np.unique(counts):
        ids = np.where(counts == n)[0]
        result[ids] = gain(np.stack([excess[j] for j in ids]))
    weak = result <= 1.63
    matched = weak & (rate >= 103.69) & (rate <= 118.34)
    return weak, matched, counts


def omit(full, chrom, x, sizes):
    out = []
    total = full.sums(x)
    for panel, g in zip(chrom, np.split(x, np.cumsum(sizes)[:-1]), strict=True):
        a, b, ab = total - panel.sums(g)
        n = full.n - panel.n
        assert n.min() >= 2
        out.append((ab - a * b / n) / (n - 1))
    return np.array(out)


def report(path, lib, pdf, reps=2000):
    sizes, lengths, pos = layout(path)
    _, raw, _, _ = list(panels(pdf))[-1]
    d = windows(D)
    threshold = curvature(d, windows(raw)[None, :])[0]
    print(
        "observed curvature %.7f full rate %d"
        % (threshold, fitgrid(raw[None, :], D)[0][0])
    )
    rng = np.random.default_rng(20270103)
    uniform = np.sort(rng.uniform(0, lengths.sum(), len(pos)))
    which = np.searchsorted(lengths.cumsum(), uniform)
    uniform = 4 * which + uniform - np.r_[0, lengths.cumsum()][which]
    full = Panel(pos, lib)
    equal = Panel(uniform, lib)
    aux = np.random.default_rng(42)
    shuffled = aux.permutation(len(pos))
    _, i = np.unique(np.floor(pos[shuffled] * 50000), return_index=True)
    spread = np.sort(aux.choice(shuffled[i], 78055, replace=False))
    balanced = Panel(pos[spread], lib)
    idx = np.sort(rng.choice(len(pos), 78055, replace=False))
    thin = Panel(pos[idx], lib)
    parts = np.split(pos, np.cumsum(sizes)[:-1])
    chrom = [Panel(v, lib) for v in parts]
    np.testing.assert_array_equal(sum(t.n for t in chrom), full.n)
    for k, (label, y, o, f) in enumerate(
        [
            ("single", 111, 111, 0),
            ("near", 10, 180, 0.327),
            ("older", 50, 190, 0.495),
            ("published", 21.8, 206, 0.31023),
        ]
    ):
        rng = np.random.default_rng(5412 + k)
        samples = [ancestry(rng, lengths, y, o, f) for _ in range(reps)]
        excess = [lens[lens > CUT] - CUT for _, lens in samples]
        weak, matched, counts = select(excess)
        chosen = np.where(matched)[0]
        print(
            label,
            reps,
            "weak",
            weak.sum(),
            "weak+rate",
            len(chosen),
            "also n in 111-140",
            np.sum((counts[chosen] >= 111) & (counts[chosen] <= 140)),
            flush=True,
        )

        if not len(chosen):
            continue

        def one(j):
            copies, lens = samples[j]
            g = dosage(copies, pos)
            u = np.random.default_rng([5423, k, j]).random((2, len(pos)))
            x = calls(g, u)
            return [
                spans(lens, D),
                equal.cov(dosage(copies, uniform)),
                full.cov(g),
                full.cov(x),
                thin.cov(x[idx]),
                balanced.cov(x[spread]),
            ]

        with ThreadPoolExecutor(max_workers=4) as pool:
            curves = np.array(list(pool.map(one, chosen)))
        c = curvature(d, windows(curves.reshape(-1, len(D)))).reshape(len(chosen), -1)
        rates = fitgrid(curves.reshape(-1, len(D)), D)[0].reshape(c.shape)
        strong = c >= threshold
        print("method q95 max curved also rate 80-105 also n 111-140")
        for h, title in enumerate(
            ["span", "uniform", "map", "calls", "random", "spread"]
        ):
            ok = strong[:, h] & (rates[:, h] >= 80) & (rates[:, h] <= 105)
            print(
                title,
                "%.5f %.5f" % (np.quantile(c[:, h], 0.95), c[:, h].max()),
                strong[:, h].sum(),
                ok.sum(),
                (ok & (counts[chosen] >= 111) & (counts[chosen] <= 140)).sum(),
            )
        print(
            "calls replicate, segments, segment rate, gain, full rate, curvature, min and max after deletion, worst chromosome, deletions passing"
        )
        for idx2 in np.flatnonzero(strong[:, 3]):
            j = chosen[idx2]
            g = dosage(samples[j][0], pos)
            x = calls(g, np.random.default_rng([5423, k, j]).random((2, len(pos))))
            leftout = omit(full, chrom, x, sizes)
            c2 = curvature(d, windows(leftout))
            print(
                j,
                counts[j],
                "%.2f %.3f" % (1 / excess[j].mean(), gain(excess[j][None, :])[0]),
                rates[idx2, 3],
                "%.5f %.5f %.5f" % (c[idx2, 3], c2.min(), c2.max()),
                c2.argmin() + 1,
                (c2 >= threshold).sum(),
            )
        for a, b in [(2, 1), (3, 2), (4, 5)]:
            print(
                "only",
                a,
                b,
                (strong[:, a] & ~strong[:, b]).sum(),
                (~strong[:, a] & strong[:, b]).sum(),
                flush=True,
            )


if __name__ == "__main__":
    report(*sys.argv[1:])
