from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from fractions import Fraction
from xml.etree import ElementTree as ET
import numpy as np
import pymupdf


def source(id, ext, h):
    name = f"PMC{id}.1.{ext}"
    raw = (
        Path(name).read_bytes()
        if Path(name).exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/{name}", timeout=60
        ).read()
    )
    if sha256(raw).hexdigest() != h:
        raise ValueError(name)
    return raw


paper = ET.fromstring(
    source(
        8806414,
        "xml",
        "28989fc2579aaa3be9266c23d17fb060d65ad83b90525bf85f6a0e5ad3c4d4e3",
    )
)
review = ET.fromstring(
    source(
        12536590,
        "xml",
        "684d7a75869004bddbc68c99dfb14fef1dcb7719f43ff4b58f4884ef7766d6a0",
    )
)


def txt(t):
    return " ".join("".join(t.itertext()).split())


assert "48 GC patients and 33 healthy controls" in txt(paper)
assert "120 pairs" in txt(paper)
assert "0.9032" in txt(paper) and "0.9032" in txt(review)
print(txt(review.find(".//table-wrap[@id='t0010']//tbody/tr")))
for cases, controls in [(48, 33), (120, 120)]:
    den = 2 * cases * controls
    print(
        "compatible doubled wins",
        cases,
        controls,
        [k for k in range(den + 1) if 18063 * den <= 20000 * k <= 18065 * den],
    )
for k in [2861, 2862]:
    print(k, float(Fraction(k, 3168)))
doc = pymupdf.open(
    stream=source(
        8806414,
        "pdf",
        "d824819fbfdba6ecac5620305c48d48bae1f667cc4c153e260d19bdd7a7b0124",
    ),
    filetype="pdf",
)
assert 9 in [x[0] for x in doc[3].get_images()]
pix = pymupdf.Pixmap(doc, 9)
rgb = np.frombuffer(pix.samples, np.uint8).reshape(1904, 2339, 3).astype(float)
red = rgb[:, :, 0] - rgb[:, :, 1]


# Independently read axis ticks and compare with the chosen calibration.
def ticks(mask):
    pts = np.where(mask)[0]
    return np.array(
        [v.mean() for v in np.split(pts, np.where(np.diff(pts) > 1)[0] + 1)]
    )


xt = ticks(rgb[1770, 1350:2310].mean(1) < 75) + 1350
yt = ticks(rgb[1130:1760, 1384].mean(1) < 75) + 1130
print("ticks", xt, yt)
assert np.allclose(xt, 1395.5 + 180 * np.arange(6)) and np.allclose(
    yt, 1153.5 + 120 * np.arange(6)
)
# Fixed visual samples on horizontal sections. Vertical centres are manual reads.
xs = [
    1430,
    1498,
    1535,
    1588,
    1638,
    1698,
    1756,
    1814,
    1868,
    1924,
    1990,
    2025,
    2051,
    2080,
    2108,
    2189,
]
vertical = np.array(
    [1515, 1657, 1860, 1875, 1965, 2018, 2033, 2040, 2063, 2100, 2115, 2123, 2288]
)
for threshold in (75, 100, 125):
    levels = np.array(
        [np.where(red[1140:1300, x] > threshold)[0].mean() + 1140 for x in xs]
    )
    print("threshold", threshold, "levels", levels)
    for offsets, span, n in [(yt[-1] - levels, 600, 48), (vertical - xt[0], 900, 33)]:

        def err(k):
            return abs(offsets - np.rint(offsets * k / span) * span / k)

        for k in [n, 120]:
            e = err(k)
            print("grid, median, max, within 2", k, np.median(e), e.max(), sum(e <= 2))
        for tol in [1, 2]:
            print(
                "tolerance, fits up to 180",
                tol,
                [k for k in range(1, 181) if err(k).max() <= tol],
            )
    # Descriptive area, extending first and last plateaus over the plot stroke edges.
    center = np.array(
        [
            np.where(red[1140:1300, x] > threshold)[0].mean() + 1140
            for x in range(1400, 2284)
        ]
    )
    y = np.interp(np.arange(1396, 2296), np.arange(1400, 2284), center)
    print("area approximation", (yt[-1] - y.mean()) / 600)
# Independently recover vertical strokes. Split double-width runs once.
for threshold in [75, 100, 125]:
    mask = (red[1140:1300, 1400:2294] > threshold).sum(0) >= 10
    pts = np.where(mask)[0] + 1400
    vs = [
        s.mean()
        for run in np.split(pts, np.where(np.diff(pts) > 1)[0] + 1)
        if len(run) >= 4
        for s in np.array_split(run, 2 if len(run) >= 12 else 1)
    ]
    offs = np.array(vs) - xt[0]
    print("auto", threshold, vs)
    for k in [33, 120]:
        e = abs(offs - np.rint(offs * k / 900) * 900 / k)
        print(k, np.median(e), e.max(), sum(e <= 2))
    print(
        "fits",
        [
            k
            for k in range(1, 181)
            if max(abs(offs - np.rint(offs * k / 900) * 900 / k)) <= 2
        ],
    )
