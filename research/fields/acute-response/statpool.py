"""Reconstruct overall survival from Figure 2 only. Python 3 with NumPy and SciPy."""

import numpy as np
from scipy.stats import norm

# HR, lower, upper, displayed weight (%). First three rows randomised.
rows = np.array(
    [
        (0.88, 0.57, 1.35, 2.71),
        (0.97, 0.72, 1.29, 3.86),
        (1.03, 0.58, 1.80, 1.54),
        (0.45, 0.23, 0.88, 3.43),
        (0.62, 0.34, 1.07, 3.05),
        (1.07, 0.89, 1.29, 4.92),
        (0.93, 0.90, 0.96, 6.64),
        (0.48, 0.26, 0.92, 3.38),
        (1.20, 0.70, 2.10, 1.24),
        (0.53, 0.23, 1.25, 2.01),
        (0.57, 0.21, 1.51, 1.41),
        (0.76, 0.73, 0.79, 6.64),
        (0.60, 0.41, 0.89, 4.41),
        (0.84, 0.66, 1.07, 4.86),
        (0.47, 0.35, 0.63, 5.69),
        (0.40, 0.27, 0.59, 5.44),
        (0.95, 0.77, 1.18, 4.86),
        (0.75, 0.68, 0.82, 6.41),
        (1.20, 0.87, 1.66, 2.79),
        (0.75, 0.68, 0.83, 6.37),
        (0.62, 0.42, 0.92, 4.29),
        (0.53, 0.29, 0.97, 3.28),
        (0.82, 0.69, 0.99, 5.57),
        (0.60, 0.36, 0.99, 3.54),
    ]
)


def pool(r, log, random=True):
    h, l, u = r[:, :3].T
    if log:
        h, l, u = np.log([h, l, u])
    v = ((u - l) / 3.92) ** 2
    w = 1 / v
    q = sum(w * (h - np.average(h, weights=w)) ** 2)
    tau = max(0, (q - len(w) + 1) / (sum(w) - sum(w * w) / sum(w))) if random else 0.0
    w = 1 / (v + tau)
    mu = np.average(h, weights=w)
    se = sum(w) ** -0.5
    ci = mu + np.array([0, -1.96, 1.96]) * se
    return mu, se, np.exp(ci) if log else ci, 100 * w / sum(w), 1 - (len(w) - 1) / q


from io import BytesIO
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen
import zipfile, xml.etree.ElementTree as ET


def get(local, remote, digest):
    p = Path(local)
    data = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            "https://pmc-oa-opendata.s3.amazonaws.com/PMC10473877.1/" + remote,
            timeout=60,
        ).read()
    )
    if sha256(data).hexdigest() != digest:
        raise ValueError("Source changed")
    return data


get(
    "stmeta.jpg",
    "fonc-13-1234713-g002.jpg",
    "9c46e7010cb1135846f8af3c3a92322cc8bfd9272118259781405e4c72750c1c",
)
doc = get(
    "stmeta.docx",
    "DataSheet_1.docx",
    "2fe0c4a23fecf71d3b9a2712e1c0a861eec115985d5f621ff2f276eb3201cef6",
)
xml = ET.fromstring(zipfile.ZipFile(BytesIO(doc)).read("word/document.xml"))
tab = xml.findall(".//{*}tbl")[5]
cells = [
    ["".join(c.itertext()).replace(" ", "") for c in r.findall("{*}tc")]
    for r in tab.findall("{*}tr")
]
print("S3 omitted rows", len(cells) - 2, [r[:2] for r in cells if "Boegemann" in r[0]])
bp = np.rint(rows[:, 3] * 100).astype(int)
print(
    "weight sum, RCT, max rounding error in percentage points",
    bp.sum() / 100,
    bp[:3].sum() / 100,
    len(bp) * 0.005,
)
assert bp.sum() == 9834 and len(cells) == 26
for log in (False, True):
    allr, trial, obs = [pool(a, log) for a in [rows, rows[:3], rows[3:]]]
    for mu, se, ci, w, i2 in (allr, trial, obs):
        print(log, ci, max(0, i2))
    print(
        "design contrast p",
        2 * norm.sf(abs(trial[0] - obs[0]) / np.hypot(trial[1], obs[1])),
    )
for i in [[14], [15], [14, 15]]:
    print("drop", i, pool(np.delete(rows, i, axis=0), True)[2])
print("including Alarfi", pool(np.vstack([rows[:3], [1.16, 0.70, 1.91, 0]]), True)[2])
