"""Check preselected Figure 2 strips in two encodings. NumPy and PyMuPDF."""

from pathlib import Path
from urllib.request import urlopen
from hashlib import sha256
import pymupdf as pdf
import numpy as np


def source(local, name, digest):
    p = Path(local)
    b = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            "https://pmc-oa-opendata.s3.amazonaws.com/PMC3168480.1/" + name, timeout=45
        ).read()
    )
    if sha256(b).hexdigest() != digest:
        raise ValueError(name)
    return b


jpg = source(
    "hplot.jpg",
    "277_2011_1276_Fig2_HTML.jpg",
    "91f52f0f0ea0ac1d1b9d17810c4773c52fc6bf0a10086cf898f670a044477209",
)
doc = pdf.open(
    stream=source(
        "hus.pdf",
        "PMC3168480.1.pdf",
        "764f613cba711d3c4e00f4eb51b62ee21feba4a7138b8f215e0ea0e8b5b3ab46",
    ),
    filetype="pdf",
)
assert doc[4].get_images()[0][:4] == (41, 0, 497, 792)
# Bottom-axis labelled ticks only. x centre, conservative time floor
# (tenths of months), minimum number of traces above half.
for pm in (pdf.Pixmap(jpg), pdf.Pixmap(doc, 41)):
    a = (
        np.frombuffer(pm.samples, dtype=np.uint8)
        .reshape(pm.height, pm.width, -1)
        .mean(axis=2)
    )
    assert a.shape in [(791, 496), (792, 497)]
    for panel, x0, x1, months, half, strips in [
        ("OS", 62, 440, 100, 192, [(227, 420, 2), (320, 650, 1), (400, 850, 0)]),
        ("PFS", 62, 408, 50, 616, [(190, 170, 2), (315, 350, 1), (433, 520, 0)]),
    ]:
        for x, floor, count in strips:
            # Four pixels each side of centre and two pixels of tick uncertainty.
            low = min(
                (x - 4 - u) * months / (v - u)
                for u in (x0 - 2, x0 + 2)
                for v in (x1 - 2, x1 + 2)
            )
            assert 10 * low >= floor
            for threshold in (100, 150, 180):
                ys = (
                    np.where(
                        a[half - 90 : half + 110, x - 4 : x + 5].min(axis=1) < threshold
                    )[0]
                    + half
                    - 90
                )
                groups = np.split(ys, np.where(np.diff(ys) > 4)[0] + 1)
                assert len(groups) == 2 and all(len(g) > 0 for g in groups)
                assert all(g[-1] < half - 4 or g[0] > half + 4 for g in groups)
                assert sum(g[-1] < half - 4 for g in groups) == count
            print(
                panel,
                x,
                round(low, 2),
                [(int(g[0]), int(g[-1])) for g in groups],
                count,
            )
