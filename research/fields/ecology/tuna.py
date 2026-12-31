"""Reconcile Asitau Kuru phase counts in two excavations and one synthesis."""
from fractions import Fraction as F
import hashlib
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

import pymupdf

SOURCES = {
    "1.src": ("https://openresearch-repository.anu.edu.au/bitstreams/395b3624-7aba-44e8-ae54-08a923e67615/download",
              "75339c188e68e855fbf7407b1b1d68f8227872af01dbb4042f77f662e62d479b"),
    "u.pdf": ("https://discovery.ucl.ac.uk/id/eprint/10197753/1/rwar-2022-0056.pdf",
              "9657e43914a5369bb2e8a0bef30e6dbff6946e20b8e21cfc1e1c7b9d89801957"),
    "3.src": ("https://pmc-oa-opendata.s3.amazonaws.com/PMC13715807.1/PMC13715807.1.xml",
              "31731926a32f0088aa814be35cf9f219efdae5899b431d4bfabb53ee74b0f94f"),
}


def read(root):
    for name, (_, digest) in SOURCES.items():
        assert hashlib.sha256((root/name).read_bytes()).hexdigest() == digest
    with pymupdf.open(root/"1.src") as doc:
        table = " ".join(doc[4].get_text().split()).split("Table 3. MNI")[1]
        def parse(label):
            row = table.split(label)[-1]
            pairs = [(int(n), int(m)) for m, n in re.findall(r"(\d+) \((\d+)\)", row)[:5]]
            assert len(pairs) == 5 and tuple(map(sum, zip(*pairs[:4]))) == pairs[4]
            return pairs[:4]
        assert "84 (403) 24.0" in table and "246 (610) 76" in table
        b = parse("Scombridae"), parse("Subtotal "), parse("Total ")
    with pymupdf.open(root/"u.pdf") as doc:
        def cells(page, y):
            return [w[4] for w in sorted(doc[page-1].get_text("words"))
                    if w[0] > 35 and abs(w[1]-y) < 1.5]
        def family(page, y, label):
            row = cells(page, y)
            assert label in row
            nums = list(map(int, row[-2:] + cells(page+3, y)))
            assert len(nums) == 8
            pairs = list(zip(nums[::2], nums[1::2]))
            assert tuple(map(sum, zip(*pairs[:3]))) == pairs[3]
            return pairs[:3]
        fish = family(40, 262, "Mackerels,")
        jacks = family(39, 360, "Jacks,")
        skip = family(40, 309, "Katsuwonus")
        def text(page):
            return " ".join(doc[page-1].get_text().split()).split("Page ")[0]
        u, n, m = map(int, text(41).split()[-3:])
        v, w, all_u, h, mh, l, ml, all_n, all_m = map(int, text(44).replace("-", "").split()[-9:])
        assert (u+v+w, n+h+l, m+mh+ml) == (all_u, all_n, all_m)
        assert all_n-all_u == 3046
        c = fish, jacks, skip, [(n, m, u), (h, mh, v), (l, ml, w)]
    review = " ".join("".join(ET.parse(root/"3.src").find(".//body").itertext()).split())
    match = re.search(r"Pleistocene/Early Holocene \(NISP = (\d+)\).{0,95}NISP = (\d+)", review)
    return b, c, tuple(map(int, match.groups()))


def needed(a, n, b, m):
    """Minimum new positives in first group for a strict lead, totals fixed."""
    return max(0, b*n//m - a + 1)


def run(root):
    (fish, pelagic, totals), (c, jacks, skip, counts), review = read(root)
    print("B: specimens/minimum individuals, then shares in percent")
    for label, series in [("scombrids", fish), ("pelagic", pelagic)]:
        for i, ((x, y), (n, m)) in enumerate(zip(series, totals), 1):
            print(label, i, x, y, n, m, f"{100*x/n:.2f}", f"{100*y/m:.2f}")
    print("C: phase scombrid jack skipjack all indeterminate | scombrid % all / assigned / minimum")
    for period, (x, y), j, k, (n, m, u) in zip(("P", "H", "N"), c, jacks, skip, counts):
        print(period, x, j[0], k[0], n, u, f"{100*x/n:.2f}", f"{100*x/(n-u):.2f}",
              f"{y}/{m}={100*y/m:.2f}")
    earlier = c[0][0]+c[1][0]
    assert review == (earlier+c[2][0], jacks[2][0])
    print("review", *review, "P+H", earlier, "P+H jacks", sum(a for a, _ in jacks[:2]))
    x, y = c[0][0], c[1][0]
    n, m = counts[0][0], counts[1][0]
    diff = F(x, n)-F(y, m)
    print("P minus H all, percentage points", round(float(100*diff), 4))
    print("additional H assignments for H>P, no extra P", needed(y, m, x, n))
    for rate in (F(0), F(1, 4), F(1, 2), F(1)):
        missing_p, missing_h = counts[0][2], counts[1][2]
        gap = (x+rate*missing_p)*m/n-y-rate*missing_h
        print("common fraction", rate, "P-H points", round(float(100*gap/m), 4),
              "extra H fraction points at tie", round(float(100*gap/missing_h), 4),
              "attainable", gap <= (1-rate)*missing_h)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run(Path(sys.argv[1]))
    else:
        with tempfile.TemporaryDirectory() as d:
            for name, (url, _) in SOURCES.items():
                subprocess.run(["curl", "-fsSL", "--retry", "4", "--max-time", "120",
                                url, "-o", str(Path(d)/name)], check=True)
            run(Path(d))
