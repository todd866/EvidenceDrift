"""Distance from the published rounded Blombos location to connected sea."""

from pathlib import Path
import sys
import numpy as np
from shelfarea import R, grid, ocean, levels

LAT = 34 + 25 / 60
LON = 21 + 13 / 60


def geometry(shape, factor):
    rad = np.pi / 180
    lat = (32.5 + (np.arange(shape[0]) + 0.5) * factor / 240) * rad
    lon = (19.5 + (np.arange(shape[1]) + 0.5) * factor / 240) * rad
    a = (
        np.sin((lat[:, None] - LAT * rad) / 2) ** 2
        + np.cos(LAT * rad) * np.cos(lat[:, None]) * np.sin((lon - LON * rad) / 2) ** 2
    )
    return 2 * R * np.arcsin(np.sqrt(a))


def distances(path, factor, depths):
    z, _, _ = grid(path, factor)
    d = geometry(z.shape, factor)
    # The minimum over all sea cells lies on the shoreline for an inland point.
    return {
        h: float(np.min(d, where=ocean(z, -h), initial=np.inf))
        for h in sorted(set(depths))
    }


def report(path):
    stack = levels(path)
    age = {
        int(s.split()[0]): list(map(float, s.split()[1:5]))
        for s in (path / "spratt2016.txt").read_text(encoding="latin1").splitlines()
        if s and s[0].isdigit() and s.split()[0] in ("71", "72")
    }
    depths = [
        0,
        *range(40, 81),
        -stack[100][0],
        *[-v[i] for v in age.values() for i in [0, 2, 3]],
    ]
    a, b = [distances(path, k, depths) for k in (1, 2)]
    print("metres below zero, km to wet centre 15 arcsec, 30 arcsec")
    for h in a:
        print(h, f"{a[h]:.3f}", f"{b[h]:.3f}")
    print("first integer depth in 40-80 m exceeding distance km, fine then coarse")
    for r in (5, 10, 12, 15):
        print(r, *(next(h for h in range(40, 81) if x[h] > r) for x in (a, b)))
    print("age ka, global central, low, high water distance km")
    for t, row in age.items():
        print(t, *(f"{a[-row[i]]:.3f}" for i in (0, 2, 3)))
    print("depth, km, round trip hours plus 2.5 h collection at 3, 4, 5 km/h")
    for h in (50, 60, 72):
        print(h, f"{a[h]:.2f}", *(f"{2 * a[h] / s + 2.5:.2f}" for s in [3, 4, 5]))
    return a, b


def chart(a, b):
    def x(h):
        return 80 + (h - 40) * 18

    def y(km):
        return 420 - km * 10

    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 510" role="img" aria-labelledby="title desc">',
        '<title id="title">How far was Blombos from the sea?</title>',
        '<desc id="desc">The modern seabed suggests a rapid rise in distance beyond 60 metres of sea level fall. Local geological estimates give longer distances at the same levels.</desc>',
        '<rect width="880" height="510" fill="#faf8ef"/>',
        '<g font-family="sans-serif" fill="#17303c" font-size="16">',
    ]

    def label(u, v, s, size=16, anchor="start"):
        out.append(
            f'<text x="{u}" y="{v}" font-size="{size}" text-anchor="{anchor}">{s}</text>'
        )

    label(44, 40, "Blombos and the retreating sea", 26)
    label(44, 69, "Distance from the cave to the nearest sea (km)")
    for k in range(0, 31, 5):
        out.append(f'<path d="M80 {y(k)}H800" stroke="#d3d5ce"/>')
        label(64, y(k) + 5, k, 15, "end")
    for h in range(40, 81, 5):
        label(x(h), 446, h, 15, "middle")
    label(440, 485, "Sea level below present (m)", 18, "middle")
    for v, col, dash in [(a, "#086662", "none"), (b, "#53708b", "5 5")]:
        points = " ".join(f"{x(h)},{y(v[h]):.1f}" for h in range(40, 81))
        out.append(
            f'<polyline points="{points}" stroke="{col}" stroke-width="3" stroke-dasharray="{dash}" fill="none"/>'
        )
    for i, (name, col) in enumerate(
        [("15″ grid", "#086662"), ("30″ grid", "#53708b"), ("Local study", "#b34920")]
    ):
        u = 80 + i * 165
        out.append(f'<rect x="{u}" y="87" width="18" height="10" fill="{col}"/>')
        label(u + 25, 98, name)
    for h, k in [(50, 3.5), (60, 5.7), (72, 16)]:
        out.append(f'<circle cx="{x(h)}" cy="{y(k)}" r="5" fill="#b34920"/>')
        label(x(h) - 9, y(k) - 8, str(k) if h != 72 else "16–30 km", 15, "end")
    out.append(
        '<path d="M656 260 V120 M650 120 H662" stroke="#b34920" stroke-width="2"/></g></svg>'
    )
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    a, b = report(Path(sys.argv[1]))
    Path(sys.argv[2]).write_text(chart(a, b))
