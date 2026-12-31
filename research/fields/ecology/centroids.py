"""Sensitivity to the 2013 Table 5 variable list. No coefficients copied."""

from pathlib import Path
import sys
import numpy as np
import openpyxl
from routes import load, distances, validate

COLUMNS = "SiO2 Al2O3 Fe2O3 CaO MgO Na2O K2O Cr2O3 TiO2 MnO P2O5 SrO BaO C S Ba Ce Cr Cs Dy Er Eu Ga Gd Hf Ho La Lu Nb Nd Pr Rb Sn Sr Ta Tb Tm Yb Zr Hg Cu".split()


def subset(path, half=False):
    x, y, loc, f, p, sites = load(path, half)
    rows = list(
        openpyxl.load_workbook(path / "nash1.xlsx", data_only=True).active.values
    )
    keep = [rows[1][3:].index(i) for i in COLUMNS]
    return x[:, keep], y, loc, f[:, keep], p, sites


def call(d):
    return np.where(d.min(1) <= 11.34, d.argmin(1), 4)


def compare(path):
    for half in (False, True):
        x, y, loc, f, p, sites = subset(path, half)
        published = np.where(p[:, 1] <= 11.34, p[:, 0], 4).astype(int)
        d = distances(x, y, f)
        pred = call(d)
        print("below detection", "half" if half else "zero")
        print(
            "nearest region agreements, median absolute squared-distance difference",
            sum(d.argmin(1) == p[:, 0]),
            round(float(np.median(abs(d.min(1) - p[:, 1]))), 3),
        )
        print("rows published, columns refit. Boteti Ngami Okavango Xaudum unassigned")
        print(np.bincount(5 * published + pred, minlength=25).reshape(5, 5))
        folds = []
        for code in np.unique(loc):
            t = loc != code
            folds.append(call(distances(x[t], y[t], f)))
        folds = np.stack(folds)
        print(
            "southern matches per site in each refit: code, rocks removed, Corner, Gi, Rhino"
        )
        for code, z in zip(np.unique(loc), folds):
            print(
                code,
                sum(loc == code),
                *[sum(z[sites == s] < 2) for s in np.unique(sites)],
            )
        print(
            "site, published southern, refit southern, both, southern across full refit and every omission, min-max over folds"
        )
        for site in np.unique(sites):
            m = sites == site
            n = (folds[:, m] < 2).sum(1)
            print(
                site,
                sum(published[m] < 2),
                sum(pred[m] < 2),
                sum((published[m] < 2) & (pred[m] < 2)),
                sum((pred[m] < 2) & (folds[:, m] < 2).all(0)),
                min(n),
                max(n),
            )
        print("withheld rocks, rows actual area, columns predicted")
        h = call(validate(x, y, loc, 0))
        print(np.bincount(5 * y + h, minlength=20).reshape(4, 5))
        print("CC-24 nearest squared distance", round(float(d[23].min()), 3))


if __name__ == "__main__":
    compare(Path(sys.argv[1]))
