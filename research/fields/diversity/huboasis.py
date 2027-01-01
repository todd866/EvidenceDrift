"""Audit source membership and decompose the nearest-gateway prediction error."""

from pathlib import Path
from hashlib import sha256
import re
import sys
import pymupdf
import openpyxl
import numpy as np
from hubcontrast import points
from oahub import travel, arc
from hubpower import SITES
from hubblind import folds

GROUPS = ("DashtiKozy_BA", "Dzharkutan_BA", "Kashkarchi_BA", "SappaliTepe_BA")


def match(root):
    pdf = root / "nar64.pdf"
    assert (
        sha256(pdf.read_bytes()).hexdigest()
        == "cbcf8f7b6d0c43a06fffac44d92620e6b45a3143661d9a4154dbb777f9ed65ba"
    )
    with pymupdf.open(pdf) as doc:

        def pages(a, b):
            return " ".join(
                " ".join(doc[i - 1].get_text() for i in range(a, b + 1)).split()
            )

        dk = pages(72, 73).split("Kokcha 3")[0]
        ka = pages(78, 80).split("Kashkarchi Burial Mound,")[1].split("Bylkyldak")[0]
        jar, st = pages(128, 132).split("S2.3.4.7")
        st = st.split("S2.3.4.8")[0]
    assert "Steppe_MLBA_oBMAC" in dk and "Central_Steppe_MLBA" in ka

    def ids(s):
        return set(re.findall(r"\((I\d+)\):", s))

    kin = re.search(
        r"(I\d+)-(I\d+) are genetically detected as 2nd to 3rd degree relatives", ka
    )
    assert set(kin.groups()) == ids(ka)
    j1, j2 = jar.split("BMAC (n=8)")[1].split("BMAC_o2 (n=2)")
    s1, s23 = st.split("BMAC (n=11)")[1].split("BMAC_o2 (n=1)")
    s2, s3 = s23.split("BMAC2 (n=2)")
    classes = [
        {"intermediate": ids(dk)},
        {"BMAC": ids(j1), "BMAC_o2": ids(j2)},
        {"Central_Steppe": ids(ka)},
        {"BMAC": ids(s1), "BMAC_o2": ids(s2), "BMAC2": ids(s3)},
    ]
    pool = [v for c in classes for v in c.values()]
    assert list(map(len, pool)) == [3, 8, 2, 2, 11, 1, 2]
    assert len(set.union(*pool)) == 29
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)
    rows = list(book["Supplementary Data 1"].values)[3:]
    book.close()
    result = {}
    for g, c in zip(GROUPS, classes):
        keep = [r for r in rows if r[12] == g]
        selected = {r[2] for r in keep}
        assert len(selected) == len(keep) and selected <= set.union(*c.values())
        assert {r[11] for r in keep} == {"NarasimhanPattersonScience2019"}
        result[g] = {k: (len(selected & v), len(v)) for k, v in c.items()}
    return result


def errors(data, cost, adjust="log", omit=None):
    age, lat, lon, k, w = data.T
    u, h = cost
    changed = (u > h) & (w > 0.75)
    tr = (w > 0.75) & ~changed
    base = np.column_stack([np.ones(len(age)), u])
    if adjust != "none":
        agevar = np.log1p(age / 1000) if adjust == "log" else age / 1000
        base = np.column_stack([base, agevar])
    if omit is not None:
        assert not np.any(omit & changed)
        tr = tr & ~omit
    beta = np.linalg.lstsq(base[tr], k[tr], rcond=None)[0]
    upland = base @ beta
    drop = (u - h)[changed] * beta[1]
    residual = (k - upland)[changed]
    if omit is not None:
        return (k - upland)[omit] ** 2, ((residual + drop) ** 2 - residual**2).sum()
    return changed, drop, residual, (residual + drop) ** 2 - residual**2


def main(root):
    names, d, grid = points(root)
    for g, v in match(root).items():
        print(g, "selected/source", *(f"{k} {n}/{m}" for k, (n, m) in v.items()))
    c, x, z = travel(d[:, 1:3], grid, -80, 5)
    ix = arc(SITES[:2], c).argmin(1)
    for label, dist in [("graph", x[ix]), ("direct", z[ix])]:
        for age in ["log", "linear", "none"]:
            mask, drop, res, e = errors(d, dist, age)
            assert tuple(names[mask]) == GROUPS
            print(label, age, "extra SSE x1e6", round(1e6 * e.sum(), 5))
            tr = (d[:, 4] > 0.75) & ~mask
            for width in (5, 10, 15):
                losses = []
                totals = []
                for b in folds(d[tr, 1:3], width, (0, 0)):
                    omitted = np.zeros(len(d), dtype=bool)
                    omitted[tr] = b
                    loss, total = errors(d, dist, age, omitted)
                    losses.extend(loss)
                    totals.append(total)
                assert len(losses) == 50
                print(
                    "degrees, training CV RMSE, upland wins on four, refits",
                    width,
                    round(np.sqrt(np.mean(losses)), 7),
                    sum(t > 0 for t in totals),
                    len(totals),
                )
            print(
                "all, without Kashkarchi, oasis sites, other two, n-weighted mean gap x1e6",
                *[
                    round(float(v) * 1e6, 5)
                    for v in (
                        e.mean(),
                        np.delete(e, 2).mean(),
                        e[[1, 3]].mean(),
                        e[[0, 2]].mean(),
                        np.average(e, weights=[3, 8, 2, 9]),
                    )
                ],
            )
            if age == "log":
                print(
                    "group predicted drop, residual, extra SSE x1e6, KB shift to tie whole comparison"
                )
                for g, v, r, q in zip(GROUPS, drop, res, e):
                    print(g, f"{v:.8f} {r:.8f} {1e6 * q:.5f} {-e.sum() / (2 * v):.8f}")
                print("joint shifts to tie: all, Steppe and intermediate, oasis")
                print(
                    *(
                        f"{-sum(e) / (2 * sum(drop[ixs])):.8f}"
                        for ixs in ([0, 1, 2, 3], [0, 2], [1, 3])
                    )
                )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
