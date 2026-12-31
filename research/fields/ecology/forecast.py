"""Re-predict Matjes River food signals with alternative groupings."""

import sys
from itertools import combinations
from pathlib import Path

import numpy as np

from maternal import load


def groups(age, prior, low=4000, high=7500):
    middle = (age >= low) & (age <= high)
    return np.where(prior, 1, np.where(middle, 3, 2))


def predict(y, age, labels, method, train):
    out = []
    for i in range(len(y)):
        keep = train & (np.arange(len(y)) != i)
        if method == "mean":
            out.append(y[keep].mean(axis=0))
        elif method == "group":
            same = keep & (labels == labels[i])
            out.append(y[same if same.any() else keep].mean(axis=0))
        elif method == "near":
            gap = np.abs(age[keep] - age[i])
            out.append(y[keep][gap == gap.min()].mean(axis=0))
        elif method == "linear":
            x = age[keep] - age[i]
            out.append(
                np.linalg.lstsq(
                    np.column_stack((np.ones(len(x)), x)), y[keep], rcond=None
                )[0][0]
            )
        else:
            raise ValueError(method)
    return np.array(out)


def losses(y, age, labels, method, train):
    d = np.abs(y - predict(y, age, labels, method, train))
    return np.column_stack([d, np.linalg.norm(d, axis=1)])


def arrays(rows):
    y = np.array([[r.carbon, r.nitrogen] for r in rows]) / 10
    center = np.array([(r.hi + r.lo) / 2 for r in rows])
    branch = np.array([int(r.label[3]) for r in rows])
    return y, center, branch


def source(root):
    import openpyxl

    rows = load(root)[1]
    wb = openpyxl.load_workbook(root / "book.xlsx", read_only=True, data_only=True)
    records = {
        r[0]: r
        for r in wb.worksheets[1].values
        if r[0] and str(r[0]).startswith("Matjes River")
    }
    prior = np.array(["**" in r[4] for r in records.values()])
    assert [r[20].strip() for r in records.values()] == [r.label for r in rows]
    wb.close()
    return rows, prior


def extra(root, rows):
    import hashlib
    import re

    import pymupdf

    pdf = root / "grave.pdf"
    assert (
        hashlib.sha256(pdf.read_bytes()).hexdigest()
        == "85c1ea7dff875ddacbad31a42d82157284a6d189269ae63182d68653004a4cce"
    )
    with pymupdf.open(pdf) as doc:
        text = " ".join(doc[6].get_text().split()).replace("–", "-")
    new = re.findall(r"Grave 1, [AB] (\d+) ± (\d+) OxA-\d+ (-\d+\.\d) (\d+\.\d)", text)
    assert len(new) == 2
    y, _, _ = arrays(rows)
    ages = np.array([r.age for r in rows])
    select = (ages >= 4860) & (ages <= 5560)
    assert select.sum() == 2
    val = np.array(new, dtype=float)
    assert ((val[:, 0] > 4860) & (val[:, 0] < 5560)).all()
    z = val[:, 2:]
    print("Grave 1 | C N mean absolute errors, mean joint distance")
    for title, g in (("middle", y[select]), ("rest", y[~select]), ("all", y)):
        d = z - g.mean(0)
        print(
            title,
            *(
                f"{v:.3f}"
                for v in [*np.abs(d).mean(0), np.linalg.norm(d, axis=1).mean()]
            ),
        )
    print(
        "four measurement ranges C N",
        *np.ptp(np.concatenate([y[select], z]), axis=0).round(2),
    )
    print("minimum conventional gap before and after 2x errors")
    diffs = [
        (abs(a - r.age), abs(a - r.age) - 2 * (e + r.err))
        for a, e in val[:, :2]
        for r in rows
    ]
    print(*(min(v) for v in zip(*diffs, strict=True)))


def report(rows, prior):
    y, t, b = arrays(rows)

    allrows = np.ones(len(b), dtype=bool)
    windows = (t >= 4000) & (t <= 7500)
    assert np.array_equal(groups(t, prior), b)
    print(
        "method, mean absolute C N, mean distance, rms distance, wins ties vs branch, range mean difference dropping one scored error"
    )
    focal = losses(y, t, b, "group", allrows)[:, 2]
    models = [
        ("mean", "mean", b),
        ("linear", "linear", b),
        ("nearest", "near", b),
        (
            "before during after",
            "group",
            np.where(t < 4000, 0, np.where(t > 7500, 2, 1)),
        ),
        ("middle", "group", windows),
        ("regional highstand", "group", (t >= 6000) & (t <= 7300)),
        ("prior", "group", prior),
        ("branch", "group", b),
        ("prior then middle", "group", groups(t, prior)),
    ]

    def split(c, n):
        return np.column_stack(
            (
                losses(y, t, c, "group", allrows)[:, 0],
                losses(y, t, n, "group", allrows)[:, 1],
            )
        )

    for title, method, labels in models:
        d = losses(y, t, labels, method, allrows)
        delta = d[:, 2] - focal
        leave = (delta.sum() - delta) / (len(b) - 1)
        print(
            title,
            *(f"{x:.3f}" for x in [*d.mean(0), np.sqrt(np.mean(d[:, 2] ** 2))]),
            sum(delta < -1e-8),
            sum(abs(delta) < 1e-8),
            f"{leave.min():.3f} {leave.max():.3f}",
        )
    print(
        "chronological partitions | splits, total, no worse vs branch, best median worst mean error"
    )
    order = np.argsort(t)
    for k in (1, 2, 3):
        scores = []
        for cuts in combinations(range(1, 8), k):
            labels = np.searchsorted(cuts, np.argsort(order), side="right")
            if min(np.bincount(labels)) < 2:
                continue
            scores.append(losses(y, t, labels, "group", allrows)[:, 2].mean())
        print(
            k,
            len(scores),
            sum(x <= focal.mean() + 1e-8 for x in scores),
            *(f"{v:.3f}" for v in [min(scores), np.median(scores), max(scores)]),
        )
    for name, c, n in [
        ("prior C and period N", prior, windows),
        ("period C and prior N", windows, prior),
    ]:
        d = split(c, n)
        print(
            name, *(f"{v:.3f}" for v in [*d.mean(0), np.linalg.norm(d, axis=1).mean()])
        )
    print("exclude prior dates | number, MAE C N distance")
    for title, method, labels in models:
        d = losses(y, t, labels, method, ~prior)[~prior]
        print(title, len(d), *(f"{x:.3f}" for x in d.mean(0)))
    print(
        "calendar window | whole intervals inside, centres inside, prior then window agrees, branch assignments changed"
    )
    for lo, hi in [
        (4000, 8000),
        (4000, 7500),
        (4500, 7000),
        (5000, 7000),
        (5500, 7000),
        (6000, 7300),
    ]:
        rule = groups(t, prior, lo, hi)
        print(
            lo,
            hi,
            sum(r.lo >= lo and r.hi <= hi for r in rows),
            sum((t >= lo) & (t <= hi)),
            int(np.array_equal(rule, b)),
            sum(rule != b),
        )


if __name__ == "__main__":
    root = Path(sys.argv[1])
    rows, prior = source(root)
    report(rows, prior)
    extra(root, rows)
