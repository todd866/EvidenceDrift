"""Sensitivity of Jaco Strait through-flow and access to deep water. See JACO.md."""
import csv
import hashlib
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np
import rasterio

BASE = "https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_elev_gtif/ETOPO_2022_v1_15s_N00E120_surface.tif"
DATA = {
    "sl.txt": ("https://www.ncei.noaa.gov/pub/data/paleo/contributions_by_author/spratt2016/spratt2016-noaa.txt", None, "02f56f02f709b70ac70fe5e403326272e19b42bf34ee9b1bba3b8322e1375dc1"),
    "sid.tif": ("https://www.ngdc.noaa.gov/mgg/global/relief/ETOPO2022/data/15s/15s_surface_sid_gtif/ETOPO_2022_v1_15s_N00E120_surface_sid.tif", None, "2d3c502442f492fd309ffe08a23142c66ad49929aa4b5dee71ceea851a2e828f"),
    "header": (BASE, "0-10239", "813da3c9756886cf9a9ee3815d680bbe3ab2d86a812a3f05f8b9b6a4249c4bb4"),
    "region": (BASE, "9812501-9923028", "f4c7206ce01924b097aba045d27bb7efd3bf380111c9830ac02dba02405f0801"),
}


def download(root):
    for name, (url, span, _) in DATA.items():
        cmd = ["curl", "-fsSL", "--retry", "3", "--max-time", "180"]
        if span:
            cmd += ["--range", span]
        subprocess.run(cmd + [url, "-o", str(root/name)], check=True)


def read(root):
    for name, (_, _, digest) in DATA.items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest
    with (root/"sl.txt").open() as stream:
        sea = {int(r["age_calkaBP"]): r for r in csv.DictReader(
            (l for l in stream if not l.startswith("#")), delimiter="\t")}
    # Read only the requested block. A second file contains source IDs.
    window = ((2008, 2034), (1751, 1756))
    with tempfile.TemporaryDirectory() as tmp:
        partial = Path(tmp)/"block.tif"
        with partial.open("wb") as out:
            out.write((root/"header").read_bytes())
            out.seek(9812501)
            out.write((root/"region").read_bytes())
        with rasterio.open(partial) as grid, rasterio.open(root/"sid.tif") as src:
            assert grid.transform == src.transform
            assert np.allclose(grid.xy(2022, 1753), (120+1753.5/240, -2022.5/240))
            depth = -grid.read(1, window=window).astype(float)
            ids = src.read(1, window=window)
    assert np.all(ids[:, 2] == 1)
    return depth, sea


def sill(depth):
    # Every crossing must visit every row. The centre column attains that bound.
    upper = depth.max(axis=1).min()
    lower = depth[:, 2].min()
    assert upper == lower
    return lower


def threshold(sea, age, uplift=.41, stack="short", field="", zero=False):
    key = "SeaLev_"+stack+"PC1"
    shift = float(sea[0][key]) if zero else 0
    return round(shift-float(sea[age][key+field])-age*uplift, 4)


def reach(profile, drop):
    # Offshore from the shallowest point. Linear between grid-cell centres.
    assert profile[0] <= drop and profile[-1] > drop+100
    def at(level):
        i = next(i for i, d in enumerate(profile) if d > level)
        return i-1+(level-profile[i-1])/(profile[i]-profile[i-1])
    return (at(drop+100)-at(drop))*111.2/240


def run(root):
    depth, sea = read(root)
    d = sill(depth)
    print("grid sill m", d, "bottleneck wet cell count", (depth > 0).sum(axis=1).min())
    print("age threshold_m short long short_zero low_water high_water no_uplift regional_uplift")
    for age in [10, 12, 16, 20, 23, 38, 39, 40, 41, 42, 44]:
        print(age, threshold(sea, age), threshold(sea, age, stack="long"),
              threshold(sea, age, zero=True), threshold(sea, age, field="_err_lo"),
              threshold(sea, age, field="_err_up"), threshold(sea, age, 0),
              threshold(sea, age, .5))
    print("age net_depth_24_50_75_100 shore_to_100m_km_N_S")
    mid = int(depth[:, 2].argmin())
    spans = []
    for age in [16, 20, 23, 38, 39, 40, 41, 42, 44]:
        drop = threshold(sea, age)
        if 38 <= age <= 42:
            for column in depth.T:
                for profile in (column[mid::-1], column[mid:]):
                    spans.append(reach(profile, drop))
        print(age, *(round(h-drop, 2) for h in (d, 50, 75, 100)),
              *(round(reach(z, drop), 3) for z in (depth[mid::-1, 2], depth[mid:, 2])))

    print("38-42 ka all five profiles N and S", len(spans), round(min(spans), 3), round(max(spans), 3))
    print("illustrative MIS3 falls 25 40 50 m, net depth at grid sill")
    for age in (38, 40, 42):
        print(age, *(round(d + .41*age - fall, 2) for fall in (25, 40, 50)))
    print("100 ka stress test threshold without uplift, with .41", threshold(sea, 100, 0), threshold(sea, 100))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as tmp:
            download(Path(tmp))
            run(Path(tmp))
