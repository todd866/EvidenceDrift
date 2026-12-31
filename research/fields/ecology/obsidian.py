"""Measure plotted widths only. Downloads remain in memory."""

from hashlib import sha256
from io import BytesIO
from subprocess import check_output
from statistics import median
import numpy as np
from PIL import Image

BASE = "https://ars.els-cdn.com/content/image/1-s2.0-S0305440316301613-gr7"
PINS = {
    "_lrg": "157cb4d91d9c69e0dbc8475d95d89c8df360ddf513dff02f6b735abdd07dacec",
    "": "f358d5bc560707ae06cdb7b75c17a15f936385349fda523dd8fd894a22c86e93",
}


def widths(mask, x, first):
    """Median contiguous run through the middle half of each bar."""
    ys = np.flatnonzero(mask[:, x])
    bands = np.split(ys, np.flatnonzero(np.diff(ys) > 1) + 1)
    result = {}
    for band in bands:
        if len(band) < mask.shape[1] * 0.005:
            continue

        def run(row):
            a = np.flatnonzero(~row[:x])
            b = np.flatnonzero(~row[x:])
            return int(x + b[0] - a[-1] - 1)

        result[first + len(result)] = median(
            run(mask[y]) for y in band[len(band) // 4 : len(band) - len(band) // 4]
        )
    return result


def measure(suffix):
    data = check_output(
        ["curl", "-fsSL", "--max-time", "60", "--retry", "2", BASE + suffix + ".jpg"]
    )
    assert sha256(data).hexdigest() == PINS[suffix]
    arr = np.array(Image.open(BytesIO(data)), dtype=np.int16)
    r, g, b = arr.transpose(2, 0, 1)
    w = arr.shape[1]
    x = round(0.51 * w)
    blue = widths((b - r > 75) & (b - g > 30), x, 2)
    green = widths((g - b > 85) & (r - b > 55), x, 2)
    red = widths((r - g > 120) & (r - b > 120), x, 2)
    grey = widths((abs(r - 180) < 30) & (abs(b - 180) < 30), round(0.278 * w), 4)
    assert (len(blue), len(green), len(red), len(grey)) == (11, 11, 12, 9)
    return blue, green, grey, red[13]


def bounds(a, b, c, d, e):
    assert min(a, b, c, d) > e
    return (
        (a - e) * (b - e) / ((c + e) * (d + e)),
        (a + e) * (b + e) / ((c - e) * (d - e)),
    )


def selection(f, g, scale, layers):
    # Three bins. The final bin includes every unallocated remainder.
    p = np.array([[f[i], g[i], scale - f[i] - g[i]] for i in layers]) / scale
    assert (p >= 0).all()
    peak = p.max(axis=0)
    common = peak / peak.sum()
    cap = 1 / peak.sum()
    print("layers", len(layers), "max common sampling fraction", f"{cap:.5f}")
    print("common shares", *(f"{v:.5f}" for v in common))
    for c in (0.26, cap):
        rates = c * p / common
        assert rates.max() <= 1 + 1e-12
        retained = rates * common
        np.testing.assert_allclose(retained.sum(axis=1), c)
        np.testing.assert_allclose(retained / c, p)
        print("selection range", f"{c:.5f}", f"{rates.min():.5f}", f"{rates.max():.5f}")


def run():
    for suffix in PINS:
        f, g, total, scale = measure(suffix)
        print("scale", scale, "layer, group1 %, group2 %, all obsidian width")
        for i in f:
            print(
                i,
                f"{100 * f[i] / scale:.2f}",
                f"{100 * g[i] / scale:.2f}",
                total.get(i, "-"),
            )
        selection(f, g, scale, [7, 8, 10])
        selection(f, g, scale, list(f))
        for i, j in [(7, 8), (10, 8), (7, 10)]:
            for name, terms in [
                ("source ratio", (f[i], g[j], f[j], g[i])),
                ("scaled quantity", (f[i], total[i], f[j], total[j])),
            ]:
                print(
                    i,
                    j,
                    name,
                    *(f"{v:.4f}" for v in [bounds(*terms, 0)[0], *bounds(*terms, 2)]),
                )


if __name__ == "__main__":
    run()
