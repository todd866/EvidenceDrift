"""Count retained intersections. Recover denominators conditional on a binary ratio."""

from pathlib import Path
import sys, zipfile
from hashlib import sha256
from fractions import Fraction
import numpy as np
import openpyxl
from hubholdout import load
from hubproxy import WEST, proxy, solve
from hubbasal import shares


def counts(root):
    path = root / "tag66.zip"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "e281f839419538116d05b6ab8734b1a977c86ccfc941775638023983b1e6e620"
    )
    with zipfile.ZipFile(path) as z:

        def ids(name):
            lines = z.read("ValliniHub2024-1.0.0/" + name + ".snps").splitlines()
            s = set(lines)
            assert len(s) == len(lines) and b"" not in s
            return s

        m = ids("retained")
        assert len(m) == 833070
        sets = [
            m & ids("derived_alleles_" + name)
            for name in ["Kostenki14", "Tianyuan", "Ust_Ishim"]
        ]
    return np.array([[len(x & y) for y in sets] for x in sets]), len(
        set.intersection(*sets)
    )


def recover(a, b, N, target, tol=2e-15):
    # For each K denominator the average is strictly decreasing in the T denominator.
    # Check both integer neighbours of its analytic inverse, including boundaries.
    assert 2 * tol < b / (2 * N * (N + 1))
    x = np.arange(a, N + 1)
    valid = 2 * target > a / x
    x = x[valid]
    y = np.clip(b / (2 * target - a / x), b, N)
    xx = np.tile(x, 2)
    yy = np.r_[np.floor(y), np.ceil(y)].astype(int)
    best = np.abs((a / xx + b / yy) / 2 - target)
    ok = best < tol
    return sorted(set(zip(xx[ok].tolist(), yy[ok].tolist())))


def ratio(v, N, scale=1):
    f = Fraction(float(v)).limit_denominator(int(N * scale))
    if abs(float(f) - v) > 1e-15:
        return []
    # Distinct bounded fractions are separated by at least 1/(scale*N)^2.
    assert (scale * N) ** 2 * 3e-15 < 1
    return [
        (f.numerator * i, int(f.denominator * i // scale))
        for i in range(1, int(N * scale // f.denominator) + 1)
        if f.denominator * i % scale == 0
    ]


def slope(x, y):
    q = x - x.mean()
    return q @ y / (q @ q) * 10000


def compare_fu(root):
    import pymupdf

    path = root / "fus69.pdf"
    assert (
        sha256(path.read_bytes()).hexdigest()
        == "d1ed2cffdf2f524f2bfe676d96862ea0b7ada487f9225aec19bd9112fd7d76d5"
    )
    with pymupdf.open(path) as doc:
        table = " ".join(doc[61].get_text().split()).split(
            "Stuttgart Oase1 Kostenki14 NA"
        )[-1]
    first, rest = table.split("Ust'-Ishim Kostenki14 NA")
    second = rest.split("Han Kostenki14 NA")[0]
    for name, text in [("Oase1", first), ("Ust-Ishim", second)]:
        labels = ["Kostenki14"]
        numbers = []
        for word in ("NA " + text.replace("ElMiron _NI_C", "ElMiron_NI_C")).split():
            try:
                numbers.append(float(word.replace("NA", "0")))
            except ValueError:
                labels.append(word)
        assert len(labels) == 12 and labels[-1] == "Stuttgart"
        m = np.array(numbers).reshape(12, 12)
        np.testing.assert_allclose(m, -m.T)
        print(name, "pairs at |Z|>=3 before Stuttgart")
        for i, j in zip(*np.triu_indices(11, 1)):
            if abs(m[i, j]) >= 3:
                print(labels[i], labels[j], m[i, j])
        print("Stuttgart comparisons reaching 3 of 11", int(sum(abs(m[:11, 11]) >= 3)))


def report(root):
    A, triple = counts(root)
    print("retained intersection matrix K T U and triple", A, triple)
    a, b, N = map(int, A[-1])
    age, g, y, d, names, c = load(root)
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)

    def table(j):
        return list(book["Supplementary Data " + str(j)].values)[3:]

    das = {r[0]: np.array(r[1:]) for r in table(3)}
    stat = {r[2]: r[5] for r in table(10)}
    vals = {r[0]: r[1:] for r in table(11)}
    sizes = {r[4]: r[0] for r in table(2)}
    book.close()
    ref = das["Gumuz"]
    implied = [
        (das[n][2] - v[0] * ref[2]) / (1 - v[0]) for n, v in vals.items() if v[0] > 0
    ]
    target = np.median(implied)
    print(
        "positive shares",
        len(implied),
        "range",
        "%.16f %.16f" % (min(implied), max(implied)),
    )
    for tol in (2e-15, 1e-13, 1e-12):
        r = recover(a, b, N, target, tol)
        print("tolerance", tol, "pairs", r[:5], "total", len(r))
        if tol == 2e-15:
            [(kx, tx)] = r
    anchors = np.array([a / kx, b / tx])
    base = anchors.mean()
    print("anchor rates and mean", *("%.15f" % q for q in [*anchors, base]))
    print(
        "Ust_Ishim half units and denominator",
        [ratio(v, m, 2) for v, m in zip(das["Ust_Ishim"], A.diagonal())],
    )
    names111 = list(vals)
    obs = np.array([das[n] for n in names111])
    east = das["Onge"] + proxy(np.array([stat.get(n, 0.0) for n in names111]), 3)[
        :, None
    ] * (das["Han"] - das["Onge"])
    west = np.mean([das[r][1] for r in WEST])

    def compute(pivot):
        f = shares(obs[:, 2], pivot, ref[2])
        w, k = solve(obs[:, :2], f, ref[:2], west, east[:, :2])
        return f, w, k

    f, w, k = compute(base)
    for v, j in zip([f, w, k], [0, 3, 1]):
        np.testing.assert_allclose(
            v, [vals[n][j] for n in names111], atol=1e-10, rtol=0
        )
    old = age > 20000
    idx = [names111.index(n) for n in names[old]]
    print("each anchor, mean: eligible 111, old retained, upland Hormuz old r")
    for pivot in [*anchors, base]:
        f, w, k = compute(pivot)
        print(
            int(sum(w > 0.75)),
            int(sum(w[idx] > 0.75)),
            np.corrcoef(np.column_stack([d[old, :2], k[idx]]).T)[-1, :2].round(5),
        )
    print(
        "name, possible U counts, full rate bounds, missing fraction sharing needed to reach baseline"
    )
    for n in names[old]:
        if sizes[n] != 1:
            print(n, "group", sizes[n])
            continue
        [(num, den)] = ratio(das[n][2], N)
        missed = N - den
        print(
            n,
            num,
            den,
            "%.6f %.6f %.6f" % (num / N, (num + missed) / N, (base * N - num) / missed),
        )
    print(
        "bands, n, route, raw K, after basal, full KB slopes per 1000 route km x10000"
    )
    raw = obs[:, 0]
    partial = (raw - f * ref[0]) / (1 - f)
    ix = np.array([names111.index(n) for n in names])
    stages = np.column_stack([raw, partial, k])[ix]
    for j in range(4):
        mask = np.digitize(age, [5001, 10001, 20001]) == j
        for site in [0, 1]:
            print(j, int(sum(mask)), site, slope(d[mask, site], stages[mask]).round(3))
    print(
        "old group, raw K, basal increment, eastern increment, final, contributions to upland slope"
    )
    x = d[old, 0]
    q = (x - x.mean()) / sum((x - x.mean()) ** 2) * 10000
    for n, (r, p, kb), t in zip(names[old], stages[old], q):
        print(
            n,
            "%.6f %+.6f %+.6f %.6f" % (r, p - r, kb - p, kb),
            np.round(t * np.array([p - r, kb - p]), 3),
        )

    print(
        "fraction of fitted basal shares, eligibility, slope x10000, r for uplands and Hormuz"
    )
    for frac in [0, 0.25, 0.5, 0.75, 1]:
        weights, adj = solve(obs[idx, :2], frac * f[idx], ref[:2], west, east[idx, :2])
        print(
            frac,
            int(sum(weights > 0.75)),
            np.round([slope(d[old, j], adj) for j in [0, 1]], 3),
            np.corrcoef(np.column_stack([d[old, :2], adj]).T)[-1, :2].round(5),
        )
        if frac in (0, 1):
            print(
                "omission upland r",
                [
                    (
                        str(name),
                        round(
                            float(
                                np.corrcoef(
                                    x[names[old] != name], adj[names[old] != name]
                                )[0, 1]
                            ),
                            3,
                        ),
                    )
                    for name in names[old]
                ],
            )
    print(
        "common fitted share across six (sensitivity), min western, retained, reselected upland slope, fixed slopes"
    )
    for shared in [0, 0.01, 0.02, 0.03, 0.04, 0.05, 0.06]:
        weights, adj = solve(
            obs[idx, :2], np.full(6, shared), ref[:2], west, east[idx, :2]
        )
        print(
            shared,
            round(float(weights.min()), 5),
            int(sum(weights > 0.75)),
            round(float(slope(x[weights > 0.75], adj[weights > 0.75])), 3),
            np.round([slope(d[old, j], adj) for j in [0, 1]], 3),
        )


if __name__ == "__main__":
    report(Path(sys.argv[1]))
    compare_fu(Path(sys.argv[1]))
