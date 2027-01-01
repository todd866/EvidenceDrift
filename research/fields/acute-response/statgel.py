"""Compare two published figures in memory. No figure or patient data exported."""

from hashlib import sha256
from urllib.request import urlopen
from pathlib import Path
import numpy as np
import pymupdf
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.optimize import minimize


def gray(path, url, digest):
    f = Path(path)
    data = f.read_bytes() if f.exists() else urlopen(url, timeout=60).read()
    if sha256(data).hexdigest() != digest:
        raise ValueError("image changed")
    pix = pymupdf.Pixmap(data)
    return (
        np.frombuffer(pix.samples, dtype=np.uint8)
        .reshape(pix.height, pix.width, pix.n)
        .mean(axis=2)
    )


a = gray(
    "gel99.jpg",
    "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/0b21/96811/9fb7af528d82/ii0990084004.jpg",
    "d854f88b097d2d65c0bb414478b4c55ab56b9415ade021259c3c4694048c7531",
)
b = gray(
    "gel12.jpg",
    "https://pmc-oa-opendata.s3.amazonaws.com/PMC3584570.1/IJO-40-04-0935-g00.jpg",
    "b134c4827c1ea208e248a8567645405a34159369d89ce0aa55071044fb0e63f0",
)
assert a.shape == (468, 400) and b.shape == (751, 646)


def corr(x, y):
    return np.corrcoef(x.ravel(), y.ravel())[0, 1]


def sample(params, x, y):
    sx, sy, dx, dy = params
    return map_coordinates(b, [sy * y + dy, sx * x + dx], order=1)


# Fit only on the size marker, omitting text, borders and all experimental lanes.
y, x = np.mgrid[52:430:2, 6:55:2]
fit = minimize(
    lambda p: -corr(a[y, x], sample(p, x, y)),
    [1.575, 1.575, 10, 5],
    method="Nelder-Mead",
    bounds=[(1.53, 1.62), (1.53, 1.62), (5, 15), (-2, 12)],
)
assert fit.success
print("marker fit", fit.x, -fit.fun)
y, x = np.mgrid[50:450, 5:394]
c = a[y, x]
d = sample(fit.x, x, y)


def hp(z):
    return z - gaussian_filter(z, 4)


for pic, other in [(c, d), (hp(c), hp(d))]:
    print(
        "lanes",
        [
            round(corr(pic[:, i - 5 : j - 5], other[:, i - 5 : j - 5]), 5)
            for i, j in [(72, 155), (155, 242), (242, 327), (327, 392)]
        ],
    )
    # Flat inter-lane strips. Leave room for offset controls inside the image.
    mask = (
        (
            ((x >= 60) & (x < 81))
            | ((x >= 145) & (x < 169))
            | ((x >= 229) & (x < 253))
            | ((x >= 314) & (x < 338))
        )
        & (y >= 90)
        & (y < 410)
    )
    shifts = [
        (dy, dx)
        for dy in (-30, -20, -10, 0, 10, 20, 30)
        for dx in (-6, 0, 6)
        if dx or dy
    ]
    print(
        "gaps, max shifted",
        corr(pic[mask], other[mask]),
        max(corr(pic[mask], np.roll(other, v, (0, 1))[mask]) for v in shifts),
    )
# Sensitivity analysis using outer gel edges rather than the marker.
edge = sample([628 / 399, 674 / 428, 9, 68 - 40 * 674 / 428], x, y)
for a1, b1 in [(c, edge), (hp(c), hp(edge))]:
    print(
        "edge map",
        [
            float(round(corr(a1[:, i - 5 : j - 5], b1[:, i - 5 : j - 5]), 5))
            for i, j in [(72, 155), (155, 242), (242, 327), (327, 392)]
        ],
    )
    print(
        "edge gaps, max shifted",
        corr(a1[mask], b1[mask]),
        max(corr(a1[mask], np.roll(b1, v, (0, 1))[mask]) for v in shifts),
    )
