from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
from itertools import combinations
import numpy as np
import pymupdf as pdf
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.signal import fftconvolve
from scipy.optimize import minimize

sources = [
    (
        7017125,
        "cells-09-00087-g008.jpg",
        "b41bc6e5554af3ce271c944856774158500f83e67f45f3a9934c76c6095cbf09",
    ),
    (
        10091620,
        "12885_2023_10690_Fig2_HTML.jpg",
        "3fa128e0df773a3e796e1482170d9e189c6106181a0c11ea67b3bed9cd876f7e",
    ),
    (
        6923952,
        "ol-19-01-0415-g03.jpg",
        "78dcbfaaebe1706817c658a08062ad50ec2a6fa9fbd0d89a8d305b6f655519c9",
    ),
]


def read(id, n, h):
    p = Path(n)
    data = (
        p.read_bytes()
        if p.exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{id}.1/" + n, timeout=45
        ).read()
    )
    if sha256(data).hexdigest() != h:
        raise ValueError(n)
    pix = pdf.Pixmap(data)
    return (
        np.frombuffer(pix.samples, dtype=np.uint8)
        .reshape(pix.height, pix.width, -1)
        .mean(axis=2)
    )


def panels():
    bone, colon, lung = [read(*r) for r in sources]
    m = {"B0": bone[40:179, 34:219], "B1": bone[40:179, 223:408]}
    for i, (x, y) in enumerate([(2, 22), (239, 22), (475, 22), (2, 255), (239, 255)]):
        m["C" + "ABCDE"[i]] = colon[y : y + 173, x : x + 230]
    for i, (x, y) in enumerate(
        [
            (24, 28),
            (226, 28),
            (24, 165),
            (226, 165),
            (24, 339),
            (227, 339),
            (24, 477),
            (227, 477),
        ]
    ):
        m["L" + str(i)] = lung[y : y + 131, x : x + 196]
    return m


def norm(a):
    a = a - a.mean()
    return a / (a.std() + 1e-9)


def search(A, B):
    # Central patch of A, searched in B over orientation, zoom and shift.
    y, x = np.mgrid[-35:36, -48:49]
    a = norm(gaussian_filter(A, 1.2))
    a = a[y + A.shape[0] // 2, x + A.shape[1] // 2]
    best = (-1, None)
    b = norm(gaussian_filter(B, 1.2))
    for f in range(2):
        for r in range(4):
            t = np.rot90(b[:, ::-1] if f else b, r)
            for s in np.arange(0.64, 1.621, 0.04):
                yy, xx = np.mgrid[
                    -int(35 * s) : int(35 * s) + 1, -int(48 * s) : int(48 * s) + 1
                ]
                if yy.shape[0] > t.shape[0] or yy.shape[1] > t.shape[1]:
                    continue
                k = norm(
                    map_coordinates(
                        a, [yy / s + 35, xx / s + 48], order=1, mode="nearest"
                    )
                )
                c = fftconvolve(t, k[::-1, ::-1], mode="valid") / k.size
                idx = np.unravel_index(c.argmax(), c.shape)
                if c[idx] > best[0]:
                    best = (
                        float(c[idx]),
                        (r, f, s, idx[0] + yy.shape[0] // 2, idx[1] + yy.shape[1] // 2),
                    )
    return best


def refine(A, B, r, f, s, cy, cx):
    t = np.rot90(B[:, ::-1] if f else B, r)
    y, x = np.indices(A.shape)
    y -= A.shape[0] // 2
    x -= A.shape[1] // 2
    core = (abs(y) <= 35) & (abs(x) <= 48)

    def objective(p):
        u, v, h, w = p
        look = map_coordinates(
            t, [u + h * y[core], v + w * x[core]], order=1, mode="nearest"
        )
        return -np.mean(norm(A[core]) * norm(look))

    p = minimize(
        objective,
        [cy, cx, s, s],
        bounds=[
            (cy - 4, cy + 4),
            (cx - 4, cx + 4),
            (s - 0.05, s + 0.05),
            (s - 0.05, s + 0.05),
        ],
        method="L-BFGS-B",
    ).x
    u, v, h, w = p
    Y, X = u + h * y, v + w * x
    good = (
        (Y >= 6)
        & (Y < t.shape[0] - 6)
        & (X >= 6)
        & (X < t.shape[1] - 6)
        & (abs(y) < A.shape[0] // 2 - 6)
        & (abs(x) < A.shape[1] // 2 - 6)
    )
    # Compare only pixels outside central search patch, with a buffer.
    outer = good & ((abs(y) > 40) | (abs(x) > 53))
    look = map_coordinates(t, [Y, X], order=1, mode="nearest")

    def corr(mask):
        return np.mean(norm(A[mask]) * norm(look[mask])) if mask.sum() > 100 else np.nan

    return corr(outer), int(outer.sum()), corr(good), p


if __name__ == "__main__":
    m = panels()
    out = []
    for i, j in combinations(m, 2):
        if i[0] == j[0]:
            continue
        v, (r, f, s, cy, cx) = search(m[i], m[j])
        ext, n, allr, p = refine(m[i], m[j], r, f, s, cy, cx)
        out.append((ext, i, j, n, allr, r, f, p))
    for ext, i, j, n, allr, r, f, p in sorted(out, reverse=True):
        print(i, j, round(ext, 4), n, round(allr, 4), r, f, p.round(3))
    assert len(out) == 66 and all(np.isfinite(z[0]) for z in out)
    # Convert fitted centers and scales back to original target crop coordinates.
    T = {}
    for ext, i, j, n, allr, r, f, p in out:
        if ext <= 0.8:
            continue
        assert r in (0, 2)
        u, v, h, w = p
        ay, ax = np.array(m[i].shape) // 2
        H, W = m[j].shape
        mat = np.array([[h, 0, u - h * ay], [0, w, v - w * ax], [0, 0, 1.0]])
        if r == 2:
            mat[0] = np.array([0, 0, H - 1]) - mat[0]
        if bool(f) != (r == 2):
            mat[1] = np.array([0, 0, W - 1]) - mat[1]
        T[i, j] = mat
    for a, b, c in [("B0", "CD", "L7"), ("B1", "CE", "L4")]:
        y, x = np.indices(m[a].shape)
        grid = np.vstack([y.ravel(), x.ravel(), np.ones(y.size)])
        middle = T[a, b] @ grid
        indirect = T[b, c] @ middle
        direct = T[a, c] @ grid
        keep = np.ones(y.size, dtype=bool)
        for label, coords in [(a, grid), (b, middle), (c, indirect), (c, direct)]:
            keep &= (
                (coords[:2] >= 6) & (coords[:2] < np.array(m[label].shape)[:, None] - 6)
            ).all(axis=0)
        distance = np.linalg.norm((direct - indirect)[:2, keep], axis=0)
        print(a, b, c, len(distance), np.median(distance), distance.max())
