"""Re-read Fig S48 and bound reallocation under fixed tract scores."""
import hashlib
from itertools import product
from math import comb
from pathlib import Path
import sys
import pymupdf


def heights(root):
    data = (root / "pnas.2534576123.sapp.pdf").read_bytes()
    assert hashlib.sha256(data).hexdigest() == "df745d721cd559d043a9ce1aca8576ee072b7078fe5e9deb46d46b1d015d0640"
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        assert "equal counts" in doc[86].get_text()
        assert "Figure S48" in doc[88].get_text()
        ((_, mask, w, h, *_),) = doc[88].get_images()
        assert (w, h) == (316, 197)
        alpha = pymupdf.Pixmap(doc, mask)

        def rows(x):
            return [y for y in range(170) if alpha.pixel(x, y)[0] >= 128]

        ticks = rows(71)
        assert ticks == [24, 60, 96, 131, 132, 167, 168]
        base = sum(ticks[-2:]) / 2
        scale = 400000 / (base - ticks[0])
        bars = []
        for x in (100, 139, 178, 217, 256):
            tops = {rows(i)[0] for i in range(x - 6, x + 7)}
            assert len(tops) == 1
            # First opaque row approximates centre of the ~1.5 pixel outline.
            bars.append(base - tops.pop())
        return bars, scale


def stats(bars):
    a, b, c, d, e = bars
    west, east = a + b, d + e
    required = west - east - c
    return (west / east, (west+c) / east, west / (east+c),
            required, required / (sum(bars)+required))


def scores(n, p):
    return [comb(n, i)*p**i*(1-p)**(n-i) for i in range(n+1)]


def wins(n, p, q):
    # Two independent scores in each group. Accumulate strict and cross-group ties.
    a, b = scores(n, p), scores(n, q)
    west = east = pair_w = pair_e = cross = 0.
    for i, (x, y) in enumerate(zip(a, b)):
        u, v = sum(a[:i]), sum(b[:i])
        west += 2*x*u*v*v
        east += 2*y*v*u*u
        pair_w += x*x*v*v
        pair_e += y*y*u*u
        cross += (2*x*u+x*x)*(2*y*v+y*y)
    return west, east, pair_w, pair_e, cross


if __name__ == "__main__":
    bars, scale = heights(Path(sys.argv[1]))
    print("Vi33.19 GN1 Chag8 D5 D17")
    print("pixels", *bars)
    print("approximate thousands", *(round(x*scale/1000) for x in bars))
    corners = [stats([x+y for x, y in zip(bars, delta)])
               for delta in product((-2, 2), repeat=5)]
    for name, value, bounds in zip(
        ["W/E", "(W+C)/E", "W/(E+C)", "extra E to tie (px)", "minimum omitted fraction"],
        stats(bars), zip(*corners)):
        print(f"{name} {value:.4f} [{min(bounds):.4f}, {max(bounds):.4f}]")
    print("synthetic four-reference panel, eastern p=.70")
    print("markers western_p unique_W unique_E tie_W tie_E cross W/E_unique W/E_group")
    for n, p in product((5, 20, 80), (.70, .75, .80, .85)):
        w, e, tw, te, both = wins(n, p, .70)
        print(n, p, *(f"{v:.4f}" for v in (w,e,tw,te,both,w/e,(w+tw)/(e+te))))
