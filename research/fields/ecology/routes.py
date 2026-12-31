"""Refit discriminant distances. Download the three supplements via replay_routes.sh."""

from pathlib import Path
import sys, zipfile
import xml.etree.ElementTree as ET
import numpy as np
import openpyxl, xlrd


def value(x, half=False):
    s = str(x).strip()
    if s == "NSS":
        return 0.0
    if s.startswith("<"):
        return float(s[1:]) / 2 if half else 0.0
    return float(s.lstrip(">"))


def load(path, half=False):
    a = xlrd.open_workbook(str(path / "nash131.xls")).sheet_by_index(0)
    b = list(openpyxl.load_workbook(path / "nash1.xlsx", data_only=True).active.values)
    assert a.row_values(3)[3:] == list(b[1][3:])
    ref = [a.row_values(i) for i in range(7, 93)]
    rows = ref + b[5:]
    x = np.array([[value(v, half) for v in r[3:]] for r in rows])
    loc = np.array([r[0].rsplit("/", 1)[0] for r in ref])
    labels, y = np.unique([r[1].strip() for r in ref], return_inverse=True)
    assert [s.split()[0] for s in labels] == ["Boteti", "Lake", "Okavango", "Xaudum"]
    with zipfile.ZipFile(path / "nash2.docx") as z:
        doc = ET.fromstring(z.read("word/document.xml"))
    assert b[5 + 23][0] == "CC-24"
    pub = {}
    for tbl in doc.findall(".//{*}tbl")[2:]:
        for tr in tbl.findall("{*}tr")[3:]:
            r = ["".join(tc.itertext()).strip() for tc in tr]

            def region(name):
                return next(
                    i
                    for i, s in enumerate(["Boteti", "Ngami", "Okavango", "Xaudum"])
                    if s in name
                )

            pub[r[1].upper().replace("≠", "")] = (
                region(r[2]),
                float(r[6]),
                region(r[7]),
                float(r[9]),
            )
    return (
        x[:86],
        y,
        loc,
        x[86:],
        np.array([pub[r[0]] for r in b[5:]]),
        np.array([r[1] for r in b[5:]]),
    )


def distances(x, y, test, ridge=0):
    # pooled within-region covariance in units of within-region SD
    centers = np.array([x[y == i].mean(0) for i in np.unique(y)])
    dev = x - centers[y]
    scale = np.linalg.norm(dev, axis=0) / np.sqrt(len(x) - len(centers))
    keep = scale > 0
    norm = dev[:, keep] / scale[keep]
    cov = norm.T @ norm / (len(x) - len(centers))
    vals, vecs = np.linalg.eigh(cov)
    use = vals > 1e-10
    w = vecs[:, use] / np.sqrt(vals[use] + ridge)
    c = centers[:, keep] / scale[keep] @ w
    basis = np.linalg.svd(c[1:] - c[0], full_matrices=False)[2].T
    # Recompute the empirical within-region metric after selecting axes.
    projection = w @ basis
    scores = norm @ projection
    pooled = scores.T @ scores / (len(x) - len(centers))
    delta = (
        (test[:, keep] / scale[keep])[:, None, :] - centers[:, keep] / scale[keep]
    ) @ projection
    return np.einsum("ijk,kl,ijl->ij", delta, np.linalg.inv(pooled), delta)


def validate(x, y, loc, ridge):
    d = np.zeros((len(y), 4))
    for site in np.unique(loc):
        m = loc == site
        d[m] = distances(x[~m], y[~m], x[m], ridge)
    return d


def report(path):
    for half in [False, True]:
        x, y, loc, f, pub, sites = load(path, half)
        if not half:
            print("rocks, locations, flakes", len(x), len(set(loc)), len(f))
        if not half:
            print("CC-24 region, distance, runner-up, distance", *pub[23])
            print("site, limit, accepted, also second, second outside southern pair")
            for site in np.unique(sites):
                for limit in [7.815, 11.34]:
                    included = pub[(sites == site) & (pub[:, 1] <= limit)]
                    other = included[included[:, 3] <= limit]
                    print(site, limit, len(included), len(other), sum(other[:, 2] > 1))
        for ridge in [0, 0.1, 1]:
            d = validate(x, y, loc, ridge)
            right = d.argmin(1) == y
            ok = d.min(1) <= 11.34
            print(
                "half",
                half,
                "ridge",
                ridge,
                "nearest right, accepted right, accepted wrong, rejected",
                right.sum(),
                (ok & right).sum(),
                (ok & ~right).sum(),
                (~ok).sum(),
            )
            a = distances(x, y, f, ridge)
            if not half and ridge == 0:
                print(
                    "published distances within .001",
                    sum(abs(a.min(1) - pub[:, 1]) < 0.001),
                )
            for site in np.unique(sites):
                mask = sites == site
                codes = np.where(a.min(1) <= 11.34, a.argmin(1), 4)
                printed = np.where(pub[:, 1] <= 11.34, pub[:, 0], 4)
                print(
                    site,
                    *np.bincount(codes[mask], minlength=5),
                    "agree",
                    sum(codes[mask] == printed[mask]),
                )


if __name__ == "__main__":
    report(Path(sys.argv[1]))
