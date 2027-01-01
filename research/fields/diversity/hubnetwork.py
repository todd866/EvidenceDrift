"""One centre or two gateways in a late West Eurasian allele-sharing gradient."""

from pathlib import Path
import sys
import numpy as np
from scipy.optimize import nnls
from scipy.special import ndtr
from oahub import read, travel, arc, corr
from hubblind import folds, predict
from hubpower import SITES


def routes(pair):
    return np.vstack([pair.mean(0), pair.min(0)])


def fit(age, y, pair, test, adjust=True):
    tr = ~test
    design = np.ones((len(y), 1))
    if adjust:
        design = np.column_stack([design, np.log1p(age / 1000)])

    def remove(z):
        return z - design @ np.linalg.lstsq(design[tr], z[tr], rcond=None)[0]

    target = remove(y)
    base = y - target
    fixed = remove(routes(pair).T)
    slope = np.maximum(0, target[tr] @ fixed[tr]) / (fixed[tr] ** 2).sum(0)
    x = remove(pair.T)
    beta = nnls(x[tr], target[tr])[0]
    share = beta[1] / beta.sum() if beta.sum() else np.nan
    return np.column_stack([base[:, None] + fixed * slope, base + x @ beta])[
        test
    ], share


def check(inputs, width, off, adjust=True):
    age, geo, y, c, x, raw = inputs
    pair = x[arc(SITES[:2], c).argmin(1)]
    blocks = list(folds(geo, width, off))
    preds = np.empty((len(y), 9))
    shares = []
    for test in blocks:
        ref, _ = predict(*inputs, test, adjust)
        net, share = fit(age, y, pair, test, adjust)
        preds[test] = np.column_stack([ref, net])
        shares.append(share)
    loss = ((preds - y[:, None]) / y.std()) ** 2
    region = np.array([loss[t].mean(0) for t in blocks])
    return np.sqrt([loss.mean(0), region.mean(0)]), np.array(shares), region


def match(c, x, z, r):
    score = corr(x, z)
    i = score.argmax()
    # Oracle accuracy for two known standardised means with equal priors.
    delta = r * np.sqrt(2 * len(z) * max(0, 1 - score[i]))
    accuracy = ndtr(delta / (2 * np.sqrt(1 - r * r)))
    return c[i], score[i], accuracy


def main(root):
    data, _, grid = read(root)
    age, lat, lon, y, w = data[(data[:, 4] > 0.75) & (data[:, 0] > 0)].T
    geo = np.column_stack([lat, lon])
    chart = []
    for penalty in [5, 1, 10]:
        c, x, raw = travel(geo, grid, -80, penalty)
        pair = x[arc(SITES[:2], c).argmin(1)]
        print("water cost", penalty, "groups nearer upland, Hormuz, equal")
        print(*[sum(np.sign(pair[0] - pair[1]) == s) for s in [-1, 1, 0]])
        allowed = raw.min(1) <= 2000
        if penalty == 5:
            prospect(root, grid, c, x, allowed)
        print("route, best single mimic N E, correlation, oracle accuracy for r=.8")
        for label, z in zip(["mean", "nearest"], routes(pair)):
            pt, r, acc = match(c[allowed], x[allowed], z, 0.8)
            print(label, *pt, round(r, 8), round(acc, 5))
        for adjust in [True, False]:
            scores = []
            print(
                "age adjustment",
                adjust,
                "base plane search upland Hormuz Levant mean nearest fitted",
            )
            for size in [5, 10, 15]:
                for off in [(0, 0), (0.5, 0), (0, 0.5), (0.5, 0.5)]:
                    result, shares, region = check(
                        (age, geo, y, c, x, raw), size, off, adjust
                    )
                    scores.append(result)
                    if penalty == 5 and adjust:
                        print(
                            size,
                            off,
                            "group",
                            *result[0].round(5),
                            "region",
                            *result[1].round(5),
                        )
                        if size == 10 and off == (0, 0):
                            print("Hormuz slope fractions", shares.round(4))
                            print(
                                "regions beating upland",
                                *(region < region[:, 3, None]).sum(0),
                            )
            scores = np.array(scores)
            if penalty == 5 and adjust:
                chart = scores
            for j in [0, 1]:
                v = scores[:, j]
                print(["group", "region"][j], "median", *np.median(v, axis=0).round(5))
                for k in [2, 3, 4, 5]:
                    print(
                        "network wins v",
                        k,
                        *((v[:, 6:] < v[:, k, None] - 1e-12).sum(0)),
                    )
    return chart


def prospect(root, grid, c, x, allowed):
    # Synthetic locations only. Snap each target to the nearest model land cell.
    anchors = {
        "upland": SITES[0],
        "Hormuz": SITES[1],
        "central Gulf": [26, 51],
        "Oman": [22, 58],
        "Levant": [33, 36],
        "Indus": [26, 69],
    }
    used = {}
    for name, q in anchors.items():
        targets = np.array(q) + np.array(
            [[a, b] for a in [-1, 0, 1] for b in [-1.5, -0.5, 0.5, 1.5]]
        )
        j = arc(targets, c).argmin(1)
        used[name] = np.unique(j)
        print(
            name,
            "unique cells, max snap km",
            len(used[name]),
            round(arc(targets, c).min(1).max()),
        )
    # Keep twelve unique cells, filling duplicates from nearest unused cells.
    for name, q in anchors.items():
        used[name] = list(used[name])
        for i in np.argsort(arc(np.array([q]), c)[0], kind="stable"):
            if len(used[name]) == 12:
                break
            if i not in used[name]:
                used[name].append(int(i))
    other = np.unique(sum(used.values(), []))
    c2, x2, _ = travel(c[other], grid, -80, 5)
    np.testing.assert_array_equal(c, c2)
    assert np.allclose(x2[other].diagonal(), 0)
    idx = arc(SITES[:2], c).argmin(1)
    print(
        "add twelve cells, nearest Hormuz count, mean and nearest mimic N E, correlation, accuracy"
    )
    for name, ids in used.items():
        extra = x2[:, np.searchsorted(other, ids)]
        joined = np.column_stack([x, extra])
        row = [name, sum(extra[idx[1]] < extra[idx[0]])]
        for z in routes(joined[idx]):
            pt, r, acc = match(c[allowed], joined[allowed], z, 0.8)
            row.extend([*pt, round(r, 8), round(acc, 5)])
        print(*row)


def plot(s, out):
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(1, 2, figsize=(10, 4.2), layout="constrained", sharey=True)
    for j, ax in enumerate(axes):
        for i, (k, label) in enumerate(
            [
                (6, "Mean distance"),
                (7, "Nearer gateway"),
                (8, "Fitted mixture"),
                (4, "Hormuz"),
                (5, "Levant"),
                (2, "New search"),
            ]
        ):
            delta = s[:, j, k] - s[:, j, 3]
            ax.scatter(
                delta,
                i + np.linspace(-0.11, 0.11, len(delta)),
                s=21,
                alpha=0.7,
                color="#006b72" if i < 3 else "#a9451a",
            )
            ax.text(
                -0.005,
                i,
                label,
                transform=ax.get_yaxis_transform(),
                ha="right",
                va="center",
                fontsize=9,
            ) if j == 0 else None
        ax.axvline(0, color="#27394b", lw=1, zorder=0)
        ax.set(
            yticks=[],
            xlabel="Error minus upland error (SD)",
            title=["Equal weight per group", "Equal weight per region"][j],
            xlim=(-0.085, 0.14),
        )
        ax.invert_yaxis()
        ax.spines[["left", "right", "top"]].set_visible(False)
    axes[0].set_ylim(5.5, -0.5)
    fig.savefig(out, dpi=160)


if __name__ == "__main__":
    plot(main(Path(sys.argv[1])), sys.argv[2])
