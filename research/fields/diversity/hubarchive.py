"""Audit dated genome metadata outside the hub workbook and two published affinity tables."""

from pathlib import Path
import csv
import openpyxl
import sys
import pymupdf
import numpy as np
from hubcoast import inputs, scenarios
from oahub import arc


def chronology(root):
    import re

    book = openpyxl.load_workbook(root / "post69.xlsx", read_only=True, data_only=True)
    sheet = list(book["A.metadata_ind"].values)
    book.close()
    assert (
        sheet[0][3] == "Sample ID"
        and sheet[0][11] == "Calibrated age BP (95%) (IntCal20)"
    )
    valid = [
        r
        for r in sheet[1:]
        if re.fullmatch(r"\d+-\d+", str(r[11])) and isinstance(r[12], (float, int))
    ]
    source = {r[3]: tuple(map(int, r[11].split("-"))) for r in valid}
    assert len(source) == len(valid)
    pairs = {}
    for path in sorted(root.glob("AADR_v62_1240K_*Ancient*.janno")):
        with path.open() as f:
            for r in csv.DictReader(f, delimiter="\t"):
                k = r["Alternative_IDs"]
                if k in source and "PosthYu" in r["AADR_Publication"]:
                    pairs.setdefault(k, set()).add(
                        tuple(r[f"Date_BC_AD_{x}"] for x in ("Start", "Median", "Stop"))
                    )
    raw = {}
    converted = 0
    consistent = 0
    for k, dates in pairs.items():
        ((start, end),) = {(t[0], t[2]) for t in dates}
        a, b = source[k]
        if (start, end) == (str(-a), str(-b)):
            raw[k] = (a, b)
            consistent += int(all(1950 - a <= float(t[1]) <= 1950 - b for t in dates))
        if (start, end) == (str(1950 - a), str(1950 - b)):
            converted += 1
    print(
        "source intervals, matching keys, converted, unshifted, unshifted with centre inside converted interval, other",
        len(valid),
        len(pairs),
        converted,
        len(raw),
        consistent,
        len(pairs) - converted - len(raw),
    )
    return raw


def cohorts(root, corrections):
    sets = []
    for prefix, regions in [
        ("v54_1_p1", ["BeyondAncient", "EuropeAncient"]),
        ("v62", ["BeyondAncient", "EuropeAncientNorth", "EuropeAncientSouth"]),
    ]:
        selected = {}
        versions = 0
        inconsistent = 0
        for region in regions:
            with (root / f"AADR_{prefix}_1240K_{region}.janno").open() as f:
                for r in csv.DictReader(f, delimiter="\t"):
                    if any(a in r["Group_Name"] for a in ("Neander", "Denisova")):
                        continue
                    first, last = r["Date_BC_AD_Start"], r["Date_BC_AD_Stop"]
                    if (
                        "n/a" in (first, last)
                        or not float(first) <= float(last) < -18050
                    ):
                        continue
                    year = int(r["AADR_Year_First_Publication"])
                    mid = (
                        1950 - float(r["AADR_Date_Mean_BP"])
                        if prefix != "v62"
                        else float(r["Date_BC_AD_Median"])
                    )
                    consistent = float(first) <= mid <= float(last)
                    inconsistent += int(not consistent)
                    age = 1950 - (float(first) + float(last)) / 2
                    versions += 1
                    key = r["Alternative_IDs"]
                    assert key != "n/a"
                    if prefix == "v62" and key in corrections:
                        a, b = corrections[key]
                        assert (float(first), float(last)) == (-a, -b)
                        age = (a + b) / 2
                        consistent = 1950 - a <= mid <= 1950 - b
                    score = (r["AADR_Assessment"] == "PASS", int(r["AADR_SNPs_1240K"]))
                    row = (
                        score,
                        year,
                        age,
                        float(r["Latitude"]),
                        float(r["Longitude"]),
                        r["Date_Type"] == "C14",
                        consistent,
                    )
                    if key not in selected or score > selected[key][0]:
                        selected[key] = row
        sets.append((prefix, versions, inconsistent, selected))
    return sets


def tables(root):
    with pymupdf.open(root / "fus69.pdf") as doc:
        for i, n in [(33, 11), (34, 6)]:
            t = (
                " ".join(doc[i].get_text().split())
                .split("D(X, Y; Ostuni1, Mbuti)")[1]
                .split("X/Y")[1]
                .split()
            )
            a = np.array(t[n : n + n * (n + 1)]).reshape(n, n + 1)
            scores = np.where(a[:, 1:] == "NA", "nan", a[:, 1:]).astype(float)
            np.testing.assert_allclose(scores, -scores.T, equal_nan=True)
            yield list(t[:n]), scores


def main(root):
    names, data, z, series = inputs(root)
    sets = cohorts(root, chronology(root))
    book = openpyxl.load_workbook(root / "hub.xlsx", read_only=True, data_only=True)
    passing = {
        r[0] for r in list(book["Supplementary Data 11"].values)[3:] if r[4] >= 0.75
    }
    records = [
        r
        for r in list(book["Supplementary Data 1"].values)[3:]
        if r[12] in passing and r[3] > 0
    ]
    book.close()
    assert all(r[2] != "Ostuni1" for r in records)
    for t in (0, 20000):
        snps = [r[9] for r in records if r[3] > t]
        print("retained, age above", t, "n, min markers", len(snps), min(snps))
    minimum = min(snps)
    geo = np.array(
        [[r[2], r[3], r[4], 0, 0] for _, _, _, s in sets for r in s.values()]
    )
    maps = scenarios(geo, z, series, True)
    offset = 0
    for prefix, versions, inc, s in sets:
        print(
            prefix,
            "rows, out-of-range centres before cross-check, keys",
            versions,
            inc,
            len(s),
        )
        i = slice(offset, offset + len(s))
        offset += len(s)
        dist = maps["central"][i]
        ok, num = np.array([r[0] for r in s.values()]).T
        year, age, y, x, dated, consistent = np.array([r[1:] for r in s.values()]).T
        for label, j in [
            ("all", age > 0),
            ("PASS", ok == 1),
            ("PASS 50k", (ok == 1) & (num >= 50000)),
            ("PASS 700k", (ok == 1) & (num >= 700000)),
            ("PASS older panel min", (ok == 1) & (num >= minimum)),
            ("PASS 100k", (ok == 1) & (num >= 100000)),
            ("PASS 100k C14", (ok == 1) & (num >= 100000) & (dated == 1)),
            (
                "PASS 100k C14 consistent",
                (ok == 1) & (num >= 100000) & (dated == 1) & (consistent == 1),
            ),
            ("PASS 100k by 2020", (ok == 1) & (num >= 100000) & (year <= 2020)),
        ]:
            print(
                label,
                "n, central <=50/100/200, lower/upper <=100",
                sum(j),
                *[sum(j & (dist <= cut)) for cut in (50, 100, 200)],
                *[sum(j & (maps[m][i] <= 100)) for m in ["lower", "upper"]],
            )
        near = dist <= 100
        print(
            "near by version publication year",
            np.unique(year[near].astype(int), return_counts=True),
        )
        print(
            "near high marker PASS and C14, inconsistent count",
            sum(near & (ok == 1) & (num >= minimum) & (dated == 1) & (consistent == 0)),
        )
        print(
            "near, number of distinct reported coordinate pairs",
            len(set(zip(y[near], x[near]))),
        )
        j = list(s).index("Ostuni1")
        assert set(
            np.array(list(s))[near & (ok == 1) & (num >= 100000) & (year <= 2020)]
        ) == {"Ostuni1"}
        print(
            "Ostuni1 markers, km central/lower/upper/modern/-80",
            int(num[j]),
            *[round(m[i][j], 1) for m in maps.values()],
        )
        site = geo[i][j, 1:3]
        target = data[names == "Vestonice16"][0]
        print(
            "Ostuni1 to Vestonice16 km, date gap",
            round(arc(site[None], target[None, 1:3])[0, 0]),
            target[0] - age[j],
        )
    for cols, m in tables(root):
        row = m[cols.index("Vestonice16")]
        q = row[np.isfinite(row)]
        upper = m[np.triu_indices(len(cols), 1)]
        print(
            "matrix size, finite Vestonice16 comparisons, range, max absolute Z across pairs",
            len(cols),
            len(q),
            q.min(),
            q.max(),
            np.nanmax(abs(upper)),
        )
        print("unique finite pairs", np.isfinite(upper).sum())


if __name__ == "__main__":
    main(Path(sys.argv[1]))
