"""Maras level chronology, using published bone dates and IntCal20."""
import hashlib
from itertools import combinations
from pathlib import Path
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import numpy as np
from scipy.stats import chi2

DIGEST = {
    "7145842.xml": "986982dbe107a05ece18dcc9c2aa3483935f250f37ed2f9c5eb450fe3fc5e029",
    "11372155.xml": "84b8ed7b0ee6d2c2532cbf0b868dd74746f01ae7caa9a1b4cd03c5b8094f8ef3",
    "intcal20.14c": "974a66649f2ac8a53e6c99e256b019ac6982f999b12dcf7193162d4c1c09168e",
}


def fetch(root):
    for name in DIGEST:
        pmc = "PMC" + name.split(".")[0] + ".1"
        url = (f"https://pmc-oa-opendata.s3.amazonaws.com/{pmc}/{pmc}.xml"
               if name.endswith(".xml") else "https://intcal.org/curves/intcal20.14c")
        subprocess.run(["curl", "-fsSL", "--retry", "3", "--max-time", "120",
                        url, "-o", str(root/name)], check=True)


def text(n):
    return " ".join("".join(n.itertext()).split())


def inputs(root):
    for name, digest in DIGEST.items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest
    cord = text(ET.parse(root/"7145842.xml").find(".//body"))
    assert "sample G8 128) from Level 4.2" in cord and "3-ply cord" in cord
    doc = ET.parse(root/"11372155.xml")
    assert "T = 1.238" in text(doc.find(".//body"))
    tables = doc.findall(".//table-wrap")
    def rows(i):
        return [list(map(text, r)) for r in tables[i-1].findall(".//tbody/tr")]
    dates = {}
    for row in rows(2):
        if row[9].startswith("ETH-"):
            dates[row[0]] = (row[1], *(int(v.replace(",", "")) for v in
                                      (row[10], row[11], row[15], row[14])))
    event, = [r for r in rows(7) if r[:2] == ["Event 8", "Phase 4.2"]]
    mode, hi, lo = (int(x.removeprefix("− ").replace(",", "")) for x in event[2:])
    assert len(dates) == 6 and lo < mode < hi
    curve = np.loadtxt(root/"intcal20.14c", delimiter=",", usecols=(0, 1, 2))[::-1]
    assert np.all(np.diff(curve[:, 0]) > 0)
    return dates, (lo, mode, hi), curve


def calibrate(age, error, curve, grid):
    mu, sigma = (np.interp(grid, curve[:, 0], curve[:, i]) for i in (1, 2))
    variance = error**2 + sigma**2
    p = np.exp(-.5*(age-mu)**2/variance)/np.sqrt(variance)
    return p/p.sum()


def common(data):
    age, error = np.array(data, float).T
    mean = np.average(age, weights=1/error**2)
    q = np.sum(((age-mean)/error)**2)
    return q, chi2.sf(q, len(data)-1)


def run(root):
    dates, (lo, mode, hi), curve = inputs(root)
    grid = np.arange(55001)
    print("Event 8 cal BP low mode high", lo, mode, hi)
    print("bone level published95.4 calibrated2.3/50/97.7 mass_inside_event_band")
    for bone, (level, age, error, left, right) in dates.items():
        p = calibrate(age, error, curve, grid)
        quant = grid[np.searchsorted(p.cumsum(), [.023, .5, .977])]
        print(bone, level, left, right, *quant, f"{p[lo:hi+1].sum():.6f}")
    for level in ("4.1", "4.2"):
        keys = [k for k in dates if dates[k][0] == level]
        print("level", level, "bones Q df tail minimum_span_within_printed_ranges")
        for size in range(len(keys), 1, -1):
            for subset in combinations(keys, size):
                q, p = common([dates[k][1:3] for k in subset])
                span = max(dates[k][3] for k in subset)-min(dates[k][4] for k in subset)
                print("+".join(subset), f"{q:.4f}", size-1, f"{p:.6g}", max(0, span))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as d:
            fetch(Path(d))
            run(Path(d))
