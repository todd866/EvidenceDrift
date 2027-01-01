"""Forward and inverse validation on the published chromosome mixtures."""

from itertools import product
from pathlib import Path
import sys
import openpyxl
import numpy as np
from oahub import read, arc, travel
from hubproxy import solve, proxy, WEST
from hubpower import SITES
from huboasis import errors, GROUPS


def load(root):
    data, _, grid = read(root)
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)

    def table(i):
        return list(book["Supplementary Data " + str(i)].values)[3:]

    mix = table(7)[::2]
    refs = {r[0]: r[1:3] for r in table(8)}
    tests = table(8)[5:]
    assert [r[0].removesuffix("_perc") for r in mix] == [r[0] for r in tests]
    src = np.array([refs[n] for n in ("Han", "Sunghir", "Gumuz")])
    weights = np.array([r[1:] for r in mix]) / 100
    weights /= weights.sum(1, keepdims=True)
    obs = np.array([r[1:3] for r in tests])
    exp = np.array([r[3:5] for r in tests])
    ratios = np.array([r[5:7] for r in tests])
    np.testing.assert_allclose(weights @ src, exp, atol=0.0001, rtol=0)
    names = np.array([r[0] for r in table(11)])
    basal = np.array([r[1] for r in table(11)])
    das = {r[0]: np.array(r[1:3]) for r in table(3)}
    z = {r[2]: r[5] for r in table(10)}
    book.close()
    p = proxy(np.array([z.get(n, 0.0) for n in names]), 3)
    east = das["Onge"] + p[:, None] * (das["Han"] - das["Onge"])
    west = np.mean([das[r][1] for r in WEST])
    raw = np.array([das[n] for n in names])

    def recover(delta):
        w, k = solve(raw + delta, basal, das["Gumuz"], west, east)
        return np.stack([k, w], axis=1)

    np.testing.assert_allclose(recover(0), data[:, 3:], atol=1e-10, rtol=0)
    return src, weights, obs, exp, ratios, names, data, grid, recover


def inverse(src, weights, obs):
    han, sun, gum = src
    return solve(obs, weights[:, 2], gum, sun[1], np.tile(han, (len(obs), 1)))


# Manual transcription of Supplementary Figure 5 in per mille.
# Both axes ordered by recipe (90,80,75,81), rows WEC2, columns WEC.
MATRICES = [
    [
        [1000, 1000, 1000, 1000],
        [1000, 1000, 1000, 1000],
        [988, 986, 1000, 988],
        [1000, 1000, 1000, 1000],
    ],
    [
        [1000, 996, 998, 996],
        [998, 1000, 1000, 1000],
        [946, 928, 978, 934],
        [998, 1000, 998, 996],
    ],
    [
        [980, 960, 990, 968],
        [988, 978, 990, 988],
        [808, 754, 902, 778],
        [966, 954, 988, 970],
    ],
    [
        [1000, 1000, 1000, 1000],
        [998, 1000, 1000, 998],
        [972, 962, 984, 950],
        [1000, 1000, 1000, 1000],
    ],
    [
        [994, 990, 994, 988],
        [990, 994, 992, 986],
        [918, 918, 970, 898],
        [994, 994, 998, 994],
    ],
    [
        [968, 966, 980, 950],
        [954, 966, 970, 932],
        [828, 812, 910, 790],
        [970, 956, 984, 932],
    ],
    [
        [978, 960, 990, 966],
        [984, 980, 990, 990],
        [810, 754, 904, 782],
        [966, 954, 988, 970],
    ],
]


def ranks(root):
    from hashlib import sha256

    assert (
        sha256((root / "val65.pdf").read_bytes()).hexdigest()
        == "fbe21c4aab62c2bb096442fdb52fc590c332fafb9ba61893cceeee102a87d434"
    )
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)
    recipes = list(book["Supplementary Data 9"].values)[3:]
    groups = [
        r for r in list(book["Supplementary Data 11"].values)[3:] if r[0] in GROUPS
    ]
    book.close()
    from scipy.spatial import ConvexHull

    print(
        "group W,B,E percent | distance to nearest eligible recipe in percentage points | inside hull"
    )
    targets = np.array([r[1:] for r in recipes if r[1] >= 75])
    eq = ConvexHull(targets[:, :2]).equations
    for g, b, k, e, w in groups:
        v = np.array([w, b, e]) * 100
        print(
            g,
            *v.round(3),
            round(np.linalg.norm(targets - v, axis=1).min(), 3),
            bool(np.all(eq[:, :2] @ v[:2] + eq[:, 2] <= 1e-10)),
        )
    assert [(i, r[1]) for i, r in enumerate(recipes) if r[1] >= 75] == [
        (0, 90),
        (1, 80),
        (3, 75),
        (6, 81),
    ]
    print("panel minimum mean 75/81 81/75 smallest if both >75 (per mille)")
    for label, a in zip("ABCDEFG", np.array(MATRICES)):
        assert (a % 2 == 0).all()
        print(
            label,
            a.min(),
            a.mean(),
            a[2, 3],
            a[3, 2],
            np.delete(np.delete(a, 2, 0), 2, 1).min(),
        )


def main(root):
    ranks(root)
    src, weights, obs, exp, ratios, names, data, grid, recover = load(root)
    residual = obs - exp
    print("max published ratio deviation", round(abs(ratios - 1).max(), 6))
    w, k = inverse(src, weights, obs)
    print("mix deltaK deltaT trueW fittedW recoveredK error vs Sunghir")
    for i in range(6):
        print(
            chr(97 + i),
            *[
                f"{v:.6f}"
                for v in [*residual[i], weights[i, 1], w[i], k[i], k[i] - src[1, 0]]
            ],
        )
    # For c, exact two-source recovery under rounding of all three T values.
    corners = [
        (h - t) / (h - s)
        for h, t, s in (
            np.array([src[0, 1], obs[2, 1], src[1, 1]]) + np.array(q) * 0.00005
            for q in product([-1, 1], repeat=3)
        )
    ]
    print("c rounding bounds", round(min(corners), 7), round(max(corners), 7))
    j = data[:, 0] > 0
    d = data[j]
    c, x, z = travel(d[:, 1:3], grid, -80, 5)
    ix = arc(SITES[:2], c).argmin(1)
    for path, cost in [("direct", z[ix]), ("grid", x[ix])]:
        mask, drop, r, e = errors(d, cost)
        assert tuple(names[j][mask]) == GROUPS
        print(
            path,
            "fixed 50 training groups, log age, initial SSE gap x1e6",
            round(sum(e) * 1e6, 5),
        )
        for sign in [1, -1]:
            scored = np.array([recover(sign * v)[j] for v in residual])
            delta = scored[:, mask, 0] - d[mask, 3]
            keep = scored[:, mask, 1] > 0.75
            loss = e + 2 * delta * drop
            print(
                "sign",
                sign,
                "mix n_kept fixed4 reselected shared-fixed-panel all_refitted_n all_refitted_gap (x1e6)",
            )
            for i, new in enumerate(scored):
                q = d.copy()
                q[:, 3:] = new
                assert np.isfinite(q[q[:, 4] > 0.75, 3]).all()
                changed, _, _, extra = errors(q, cost)
                q[:, 4] = d[:, 4]
                fixed = errors(q, cost)[3].sum()
                print(
                    chr(i + 97),
                    sum(keep[i]),
                    round(loss[i].sum() * 1e6, 5),
                    round(loss[i, keep[i]].sum() * 1e6, 5),
                    round(fixed * 1e6, 5),
                    sum(changed),
                    round(extra.sum() * 1e6, 5),
                )
            picks = np.array(list(product(range(6), repeat=4)))
            total = loss[picks, np.arange(4)].sum(axis=1)
            ok = keep[picks, np.arange(4)].all(axis=1)
            print(
                "all assignments, negative gap, retain four, negative and retain four",
                len(total),
                sum(total < 0),
                sum(ok),
                sum((total < 0) & ok),
            )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
