"""One to three idealised tidal cycles, high ground to high ground. Not for navigation."""

from pathlib import Path
import ctypes as C
import sys
import numpy as np
from islandcut import read


def kernel(lib):
    fn = C.CDLL(str(Path(lib).resolve())).cycle
    array = np.ctypeslib.ndpointer(dtype=np.float64, ndim=2, flags="C_CONTIGUOUS")
    fn.argtypes = [C.c_int, C.c_int, array, C.c_double, C.c_double, C.c_int, array]
    fn.restype = None
    return fn


def windows(z, low, rise, limit):
    x = (np.asarray(z, dtype=float) - low) / rise
    return np.where(
        x <= 0,
        -1.0,
        np.where(x >= 1, limit, limit * np.arccos(1 - 2 * np.clip(x, 0, 1)) / np.pi),
    )


def run(fn, half, points, speed, diag, period=12, cycles=3):
    limit = period * 1800.0
    a = np.full(half.shape, limit + 1)
    a[points[0]] = -limit
    answers = [None] * (len(points) - 1)
    for k in range(cycles):
        fn(*half.shape, half, limit, 108.0 / speed, diag, a)
        for j, p in enumerate(points[1:]):
            if a[p] <= limit and answers[j] is None:
                answers[j] = k * period + (a[p] + limit) / 3600
        if all(x is not None for x in answers):
            break
    return ["-" if x is None else f"{x:.2f}" for x in answers]


def reachable(fn, half, point, speed, slack=False):
    t = np.full(half.shape, 21601.0)
    t[point] = -21600.0
    fn(*half.shape, half, 21600.0, 108.0 / speed, 1, t)
    if slack:
        return np.where(half >= 21600, 21600 - t, -1.0)
    return (t <= 21600) & (half >= 21600)


def rests(fn, z, p, low, rise, speed):
    from scipy import ndimage as ndi

    half = windows(z, low, rise, 21600.0)
    left = reachable(fn, half, p[0], speed, True)
    right = reachable(fn, half, p[1], speed, True)
    margin = np.minimum(left, right)
    common = margin >= 0
    labels, n = ndi.label(half >= 21600)
    regions = np.unique(labels[common])
    print(
        "rest",
        low,
        rise,
        speed,
        int(common.sum()),
        int((common & (z > 0)).sum()),
        len(regions),
        *(int(labels[i] in regions) for i in p),
        round(float(z[common].max()), 2) if common.any() else "-",
        int((margin >= 1800).sum()),
        int((margin >= 7200).sum()),
        int(((margin >= 1800) & (z > 0)).sum()),
        round(float(margin.max() / 60), 1) if common.any() else "-",
    )


def main(fn, folder):
    z, p = read(folder / "grid.tif", True)
    print("low range period speed diagonal hours-west east south")
    for low, rise, period in [
        (-14, 3.7, 12),
        (-13, 3.7, 12),
        (-12.75, 3.7, 12),
        (-12.5, 3.7, 12),
        (-12.3, 3.7, 12),
        (-12.75, 2, 12),
        (-12.75, 3.7, 12.42),
    ]:
        half = windows(z, low, rise, period * 1800.0)
        for speed in [1.5, 3, 4.5]:
            for diag in (
                [1, 0] if low == -12.75 and period == 12 and rise == 3.7 else [1]
            ):
                print(
                    low,
                    rise,
                    period,
                    speed,
                    diag,
                    *run(fn, half, p, speed, diag, period),
                    flush=True,
                )

    print(
        "Rest low range speed cells present-land components touching source west east south maximum buffer30 buffer120 buffer30above0 maxbufferMin"
    )
    for low, rise in [
        (-14, 3.7),
        (-13, 3.7),
        (-12.75, 3.7),
        (-12.5, 3.7),
        (-12.3, 3.7),
        (-12.75, 2),
    ]:
        for speed in [2, 2.5, 3]:
            rests(fn, z, p, low, rise, speed)


if __name__ == "__main__":
    main(kernel(sys.argv[1]), Path(sys.argv[2]))
