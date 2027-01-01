"""Audit seasonal coverage and two calibration regressions for Bacho Kiro."""

import csv
from pathlib import Path
from statistics import mean, linear_regression
import sys
import pymupdf
import xlrd


def rows(root, name):
    with (root / name).open(newline="") as f:
        return list(csv.DictReader(f))


def strontium(root):
    sr = rows(root, "bksr62.csv")
    with pymupdf.open(root / "bkt61.pdf") as doc:
        table = doc[40].get_text().split("Concentration (ppm)")[-1].split()
    assert len(table) == 64 and len(sr) == 16
    assert sorted(
        (a, b, float(c), float(d)) for a, b, c, d in zip(*[iter(table)] * 4)
    ) == sorted(
        (r["Sample_ID"], r["Layer"], float(r["mean_Sr"]), float(r["mean_conc"]))
        for r in sr
    )
    pairs = {}
    for r in sr:
        pairs.setdefault(r["Tooth"], {})[r["season"]] = round(float(r["mean_Sr"]) * 1e7)
    assert len(pairs) == 8 and all(
        set(p) == {"summer", "winter"} for p in pairs.values()
    )
    return pairs


def coverage(root, pairs):
    raw = rows(root, "bko62.csv")
    ann = rows(root, "bke61.csv")
    assert len(raw) == 179 and len({r["Tooth"] for r in raw}) == 13
    data = {}
    for t in sorted(
        {
            r["Tooth"]
            for r in raw
            if r["Layer_unit"] in ("N1-I & I", "N1-J", "N1-H/I")
            and r["Taxon"].startswith("Equus")
        }
    ):
        selected = [r for r in raw if r["Tooth"] == t]
        peak = max(float(r["mean_d18O"]) for r in selected if r["extremum"] == "summer")
        annual = mean(
            float(r["mean_d18O"])
            for r in ann
            if r["Tooth"] == t and r["averaging_method"] == "unmodelled_2point"
        )
        data[t] = (selected[0]["Layer"], t in pairs, annual, peak)
    return data


def fit(sheet):
    xy = [
        (a, d)
        for a, d in zip(sheet.col_values(0)[26:], sheet.col_values(3)[26:])
        if isinstance(a, float) and isinstance(d, float)
    ]
    a, b = linear_regression(*zip(*xy))
    assert (
        abs(a - sheet.cell_value(8, 3)) < 1e-10
        and abs(b - sheet.cell_value(9, 3)) < 1e-10
    )
    return xy, lambda v: (v - b) / a


def calibration(root):
    book = xlrd.open_workbook(str(root / "bkj62.xls"))
    h = book.sheet_by_name("Z1 Horses")
    w = book.sheet_by_name("Z2 Water-temperature winter")
    horses, water = fit(h)
    sites, temp = fit(w)
    warm = rows(root, "warm62.csv")
    assert len(horses) == 25 and len(sites) == 108
    assert sorted((round(x, 1), y) for x, y in sites) == sorted(
        (float(r["Airtemp"]), float(r["d18O"])) for r in warm
    )
    peaks = h.col_values(10, 37, 39)
    assert abs(mean(peaks) - h.cell_value(34, 10)) < 1e-9
    dw = round(water(mean(peaks)), 1)
    assert dw == w.cell_value(37, 11) and abs(temp(dw) - w.cell_value(37, 12)) < 1e-9
    (published,) = [
        r
        for r in rows(root, "bkt61.csv")
        if r["Layer_unit"] == "N1-J"
        and r["extremum"] == "summer"
        and r["Taxon"] == "Equus"
    ]
    assert [round(v, 1) for v in (dw, temp(dw), w.cell_value(37, 13))] == [
        float(published[k]) for k in ("d18O_dw", "pryor_T", "T_error")
    ]
    inv = rows(root, "bkinv62.csv")
    for v in [*peaks, mean(peaks)]:
        matches = (
            sorted(
                {
                    r["Tooth"]
                    for r in inv
                    if r["Layer_unit"] == "N1-J" and float(r["mean"]) == round(v, 1)
                }
            )
            if v in peaks
            else ["combined"]
        )
        yield v, water(v), temp(water(v)), temp(round(water(v), 1)), matches


def report(root):
    pairs = strontium(root)
    print("Tooth summer winter winter-minus-summer (last column x 1e6)")
    changes = []
    for t, p in pairs.items():
        s, w = p["summer"], p["winter"]
        changes.append((w - s) / 10)
        print(f"{t} {s / 1e7:.7f} {w / 1e7:.7f} {changes[-1]:+.1f}")
    print(f"mean {mean(changes):+.2f}, mean absolute {mean(map(abs, changes)):.2f}")
    data = coverage(root, pairs)
    print("Equids: tooth layer Sr-pair annual summer-peak (per mil)")
    for t, (layer, p, a, b) in data.items():
        print(f"{t} {layer} {p} {a:.3f} {b:.1f}")
    print("J minus I: nJ nI annual summer-peak")
    for label in ["all", "paired", "paired-strict"]:
        groups = [
            [
                r
                for r in data.values()
                if (r[0] == "N1-J") == j
                and (label == "all" or r[1])
                and (label != "paired-strict" or r[0] != "N1-H/I")
            ]
            for j in [True, False]
        ]
        print(
            label,
            *map(len, groups),
            *(
                f"{mean(r[i] for r in groups[0]) - mean(r[i] for r in groups[1]):.3f}"
                for i in [2, 3]
            ),
        )
    print(
        "J model input, water, temperature, temperature rounding water first, possible ID"
    )
    for v, d, a, b, m in calibration(root):
        print(f"{v:.6f} {d:.5f} {a:.3f} {b:.3f}", *m)


if __name__ == "__main__":
    report(Path(sys.argv[1]))
