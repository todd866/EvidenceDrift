"""Decode aggregate polar diagrams and compare with independent tables."""

import re
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
import openpyxl
import pymupdf

base = "https://pmc-oa-opendata.s3.amazonaws.com/PMC10654897.1/41467_2023_43237_MOESM"
inputs = {
    "supp.pdf": (
        base + "1_ESM.pdf",
        "78745abf34783c896d58558d364ba5557576a974270f0e9031fb6f649592a349",
    ),
    "data.pdf": (
        base + "4_ESM.pdf",
        "00a74cc3df2d5f2a310a6957eb198cc43506c88733b4597c5051cc726c4b0453",
    ),
    "soft1.xlsx": (
        "https://ars.els-cdn.com/content/image/1-s2.0-S1673852722000728-mmc1.xlsx",
        "011069da93cb6fd67f60715bb2a834c11ac96826a1e0b2a4a8d1094995822c71",
    ),
}
# Segment order from Fig 1a, in the embedded panel's pixel coordinates.
coords = [
    (257, 227),
    (211, 227),
    (303, 227),
    (193, 163),
    (193, 291),
    (322, 291),
    (322, 163),
    (205, 101),
    (131, 175),
    (131, 279),
    (205, 353),
    (310, 353),
    (384, 279),
    (384, 175),
    (310, 101),
]


def decode(page):
    (x,) = [x for x in page.get_images() if x[2:4] == (1379, 685)]
    b = pymupdf.Pixmap(page.parent, x[0])
    dark = (
        np.frombuffer(b.samples, np.uint8)
        .reshape(b.height, b.width, b.n)[:, :, :3]
        .max(axis=2)
        < 120
    )
    yy, xx = np.ogrid[-25:26, -25:26]
    radius = xx**2 + yy**2
    ring = (radius > 400) & (radius < 576)
    hits = set()
    stars = set()
    for j, (x, y) in enumerate(coords, 1):
        edge = dark[y - 25 : y + 26, x - 25 : x + 26][ring].sum()
        assert edge < 200 or edge > 350
        if edge > 350:
            hits.add(j)
            center = dark[y - 6 : y + 7, x - 6 : x + 7].sum()
            assert center < 10 or center > 30
            if center > 30:
                stars.add(j)
    return hits, stars


def run(root):
    import hashlib

    for filename, (url, digest) in inputs.items():
        path = root / filename
        if not path.exists():
            subprocess.run(
                [
                    "curl",
                    "-fsSL",
                    "--retry",
                    "2",
                    "--max-time",
                    "120",
                    "-o",
                    str(path),
                    url,
                ],
                check=True,
            )
        with path.open("rb") as f:
            assert hashlib.file_digest(f, "sha256").hexdigest() == digest
    with pymupdf.open(root / "supp.pdf") as doc:
        table = " ".join(doc[8].get_text().split())
    rows = {r.split()[0]: r.split() for r in re.split("(?=rs[0-9])", table)[1:]}
    with pymupdf.open(root / "data.pdf") as doc:
        pairs = {re.search(r"rs\d+", p.get_text())[0]: decode(p) for p in list(doc)[2:]}
    assert len(rows) == len(pairs) == 30 and rows.keys() == pairs.keys()
    best = {k: int(r[7]) for k, r in rows.items()}
    counts = [sum(j in a for a, _ in pairs.values()) for j in range(1, 16)]
    assert counts == [21, 15, 11, 5, 13, 4, 7, 4, 0, 3, 11, 3, 3, 0, 8]  # Fig 1c
    print("Segment | discoveries | replicated | top discoveries | repeated at top")
    for j, h in enumerate(counts, 1):
        n = sum(j in s for _, s in pairs.values())
        m = sum(j == best[k] and j in s for k, (_, s) in pairs.items())
        print(j, h, n, list(best.values()).count(j), m)
    print("Marker | top | discoveries | replications")
    for k, (a, s) in pairs.items():
        assert best[k] in a and bool(s) == (rows[k][10] == "TRUE")
        print(k, best[k], sorted(a), sorted(s))
    print(
        "Any, strongest, pairs",
        sum(bool(s) for _, s in pairs.values()),
        sum(best[k] in s for k, (_, s) in pairs.items()),
        sum(len(s) for _, s in pairs.values()),
    )
    w = openpyxl.load_workbook(root / "soft1.xlsx", read_only=True, data_only=True)
    mapped = {r[1] for r in list(w["S5"].values)[3:] if r[10] == 1}
    print(
        "Mapped, exact overlap with vault leads",
        len(mapped),
        sorted(mapped & rows.keys()),
    )
    for r in list(w["S6"].values)[3:]:
        if r[2]:
            marker = r[2]
        if r[9] == "skull" and "g" in str(r[11]).split("-"):
            print(marker, r[11], r[13], round(r[14], 3))
    c = {r[1]: r[5:7] for r in list(w["S9"].values)[4:109]}
    face = {r[1]: r[2:4] for r in list(w["S10"].values)[4:109]}
    assert len(c) == 105 and c.keys() == face.keys()
    labels = set(".".join(c).split("."))
    assert len(labels) == 15 and len({frozenset(k.split(".")) for k in c}) == 105
    for name, data in [("Contribution", c), ("Face R2", face)]:

        def mean(keys, data=data):
            return np.mean([data[k] for k in keys], axis=0)

        drop = np.array(
            [mean([k for k in data if l not in k.split(".")]) for l in labels]
        )
        for label, vals in [
            ("all", mean(data)),
            ("glabella", mean([k for k in data if "g" in k.split(".")])),
            ("g.n", data["g.n"]),
            ("omit-one min", drop.min(0)),
            ("omit-one max", drop.max(0)),
        ]:
            print(name, label, *[f"{v:.3f}" for v in vals])


if __name__ == "__main__":
    with TemporaryDirectory() as d:
        run(Path(sys.argv[1] if len(sys.argv) > 1 else d))
