"""Climate source chain, measurement units and fusion constraints at Bacho Kiro."""

import csv, hashlib, re, sys
from itertools import combinations
from pathlib import Path
from statistics import mean
import pymupdf

FILES = {
    "bkt61.csv": "363886a32a66db325885d7506956fde4ca5559617f84cb6be5e768540e13c35d",
    "bke61.csv": "7a5ff080bf0bfe50ec996a14fa8536bdada886b15c0dd94893a2b67bac2f0c94",
    "bkmain61": "6fc102099279fe6bcd3f0da30b34cf0571058236ab0c5342e242d7f61d83ad36",
    "bks61.pdf": "59afc08e001c7a929591fdc5f1d1f01916b5f62767438d622c45ed3ee1a86ed7",
    "flint60": "b724a7a589b08cc79da57cd9c3a74eddb71ed396463268ce631dd7cfd42d4ed2",
}
I = "N1-I & I"
J = "N1-J"
METHOD = "unmodelled_2point"


def read(root):
    for name, digest in FILES.items():
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == digest
    with pymupdf.open(root / "bks61.pdf") as doc:
        parts = [
            doc[i].get_text().rsplit("SLFD", 1)[1].split("Fusion data")[0]
            for i in [39, 40]
        ]
        text = " ".join(doc[47].get_text().split())
        assert "Layer I: mean annual temperature -3.4" in text
    bones = []
    for block in parts:
        for unit, animal, element, a, b in re.findall(
            r"(?m)^(I(?:/J)?) *\n([^\n]+)\n([^\n]+)\n1 *\n(\d+) *\n(\d+)", block
        ):
            bones.append((unit, animal.strip(), element.strip(), int(a), int(b)))
    assert len(bones) == 12
    assert "slightly higher at 3.4 ± 2.5°C" in (root / "flint60").read_text()
    script = (root / "bkmain61").read_text()
    assert "Bos/Bison" in script and "unmodelled_year" in script

    def rows(name):
        return list(csv.DictReader((root / name).read_text().splitlines()))

    return rows("bkt61.csv"), rows("bke61.csv"), bones


def plotted(rows):
    return {
        (r["Layer_unit"], r["extremum"]): r
        for r in rows
        if r["averaging_method"] not in ("modelled_2point", "unmodelled_year")
        and (r["Layer_unit"] != I or r["Taxon"] == "Bos/Bison and Equus")
    }


def tooth_means(rows, unit):
    d = {}
    for r in rows:
        if (
            r["averaging_method"] == METHOD
            and r["Layer_unit"] == unit
            and r["Taxon"].startswith("Equus")
        ):
            d.setdefault(r["Tooth"], []).append(float(r["mean_d18O"]))
    return {k: mean(v) for k, v in d.items()}


def months(limit, birth=5):
    return {(birth - 1 + i) % 12 + 1 for i in range(limit)}


def run(data):
    temps, raw, bones = data
    p = plotted(temps)
    assert len(p) == 12
    for layer in (I, J):
        for season in ("summer", "mean annual", "winter"):
            r = p[layer, season]
            print(
                layer,
                season,
                *[r[k] for k in ("pryor_T", "T_error", "N_data_points", "N_teeth")],
            )
    annual = [
        r for r in raw if r["averaging_method"] == METHOD and r["Layer_unit"] == I
    ]
    print("I annual rows and teeth", len(annual), len({r["Tooth"] for r in annual}))
    for r in temps:
        if r["averaging_method"] == METHOD and r["Layer_unit"] == I:
            print("I temperature", r["Taxon"], r["pryor_T"], r["T_error"], r["N_teeth"])
    for k in sorted({r["Tooth"] for r in annual}):
        rr = [r for r in annual if r["Tooth"] == k]
        print(
            k,
            rr[0]["Layer"],
            len(rr),
            round(mean(float(r["mean_d18O"]) for r in rr), 4),
        )
    a, b = tooth_means(raw, I), tooth_means(raw, J)
    print(
        "equid tooth means I J", round(mean(a.values()), 4), round(mean(b.values()), 4)
    )
    print("I minus J after each deletion, per mil")
    for drop in [None, *a, *b]:
        print(
            drop,
            round(
                mean(v for k, v in a.items() if k != drop)
                - mean(v for k, v in b.items() if k != drop),
                4,
            ),
        )
    vals = list(a.values()) + list(b.values())
    print(
        "partitions as low as I",
        sum(sum(c) <= sum(a.values()) + 1e-10 for c in combinations(vals, len(a))),
        "of",
        len(list(combinations(vals, len(a)))),
    )
    layer = [r for r in bones if r[0] == "I"]
    print("layer I first/last fusion ages (months)", [(r[3], r[4]) for r in layer])
    for j in (3, 4):
        sets = [months(r[j]) for r in layer if r[4] > 0]
        print(
            "before",
            ("first" if j == 3 else "last"),
            "fusion: shared possible months",
            sorted(set.intersection(*sets)),
            "whole cycle allowed",
            sum(len(v) == 12 for v in sets),
        )
    print("unfused age examples at May births")
    for ages in [
        [12, 12, 12, 24, -1, 0, 0, 24, 0, 0],
        [12, 3, 7, 24, -1, 4, 0, 24, 3, 7],
    ]:
        assert all(
            age < r[3] and (age < 0) == (r[4] == 0)
            for age, r in zip(ages, layer, strict=True)
        )
        print(ages, sorted({(4 + age) % 12 + 1 for age in ages}))


if __name__ == "__main__":
    run(read(Path(sys.argv[1])))
