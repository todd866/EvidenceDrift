"""Atlas scenarios at Moroccan occupations and fragment subsampling at El Harhoura 2."""

import csv
from math import comb
from pathlib import Path
import sys
import rasterio
from rasterio.warp import transform
from rasterio.windows import Window
from ranges import read


def empty(total, hits, n):
    if not (0 <= hits <= total and 0 <= n <= total):
        raise ValueError
    return comb(total - hits, n) / comb(total, n)


def guild(r):
    if (
        r["Terrestrial"] != "1"
        or r["Marine"] != "0"
        or r["Family.1.2"] == "Phocidae"
        or r["Binomial.1.2"] == "Homo_sapiens"
    ):
        return
    kg = float(r["Mass.g"]) / 1000
    if kg >= 30 and float(r["Diet.Vertebrate"]) >= 70:
        return "hunter"
    if kg >= 100 and float(r["Diet.Plant"]) >= 90:
        return "plant-rich"


def main(path, root):
    rows, sites = read(path)
    focus = [r for r in rows if r["SITE"] == "El Harhoura 2"]
    assert sorted(r["LEVEL"] for r in focus) == ["8", "9"]
    # Table V, main excavation. leopard, spotted hyena
    n = 244 + 60
    for level, total, leopard, hyena in [
        ("3", 4324, 2, 6),
        ("4a", 1183, 0, 2),
        ("4b", 320, 0, 1),
        ("6", 521, 0, 1),
    ]:
        print(level, total, leopard + hyena, round(empty(total, leopard + hyena, n), 4))
    with rasterio.open(root / "Ranges/Current/Panthera_leo.tif") as ref:
        shape, crs, aff = ref.shape, ref.crs, ref.transform
        print("cell metres", aff.a, -aff.e)
        cells = {}
        for name, (lat, lon) in sorted(sites.items()):
            x, y = transform("EPSG:4326", crs, [lon], [lat])
            key = ref.index(x[0], y[0])
            cells.setdefault(key, []).append(name)
    with open(root / "Traits/Trait_data.csv") as f:
        taxa = [(r["Binomial.1.2"], guild(r)) for r in csv.DictReader(f) if guild(r)]
    print("taxa screened in", len(taxa))
    for folder in ["Current", "Present_natural"]:
        print(folder)
        found = {key: [set(), set()] for key in cells}
        for species, g in taxa:
            with rasterio.open(root / "Ranges" / folder / (species + ".tif")) as src:
                assert (src.shape, src.crs, src.transform) == (shape, crs, aff)
                for (i, j), sets in found.items():
                    a = src.read(1, window=Window(j - 1, i - 1, 3, 3))
                    assert a.shape == (3, 3) and set(a.flat) <= {0, 1}
                    for s, hit in zip(sets, [a[1, 1], a.any()]):
                        if hit:
                            s.add((g, species))
        by_name = {name: found[key] for key, names in cells.items() for name in names}
        if folder == "Present_natural":
            coast = by_name["El Harhoura 2"]
            for name in ["Rhafas", "Taforalt"]:
                other = by_name[name]
                extra = {("plant-rich", "Pelorovis_antiquus")}
                if name == "Rhafas":
                    extra.add(("hunter", "Acinonyx_jubatus"))
                assert other[0] - coast[0] == extra and coast[0] <= other[0]
                assert ("plant-rich", "Pelorovis_antiquus") not in coast[1]
            assert (
                len(
                    {
                        frozenset(t for g, t in around if g == "hunter")
                        for _, around in found.values()
                    }
                )
                == 1
            )
        for key, names in cells.items():
            print(", ".join(names))
            for g in ["hunter", "plant-rich"]:
                here, around = [sorted(t for k, t in s if k == g) for s in found[key]]
                print(
                    g,
                    len(here),
                    len(around),
                    " ".join(here),
                    "| extra",
                    " ".join(sorted(set(around) - set(here))) or "-",
                )


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]) / "Data")
