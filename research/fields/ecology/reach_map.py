"""Render exact central-grid cells as horizontal runs in an SVG."""

from pathlib import Path

import numpy as np


def render(path, step, wet, now, base, lost):
    sx = 2
    sy = sx / np.cos(np.deg2rad(35))
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1040" height="866" viewBox="0 0 1040 866" role="img" aria-labelledby="title desc">',
        '<title id="title">Two stretches of the Cape coast 100,000 years ago</title>',
        '<desc id="desc">The modern ocean covers a belt of former coastal ground. Orange cells show submerged shore work areas accessible from the dark green candidate bases on surviving land.</desc>',
        '<rect width="1040" height="866" fill="#faf8ef"/><g font-family="sans-serif" fill="#183432" font-size="16">',
    ]

    def label(x, y, t, size=16):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}">{t}</text>')

    label(40, 42, "Where the camp could survive and the shore disappear", 29)
    label(
        40,
        73,
        "Southern Cape  ·  100,000 years ago  ·  central sea level  ·  five kilometres on foot  ·  north up",
        18,
    )
    for x, y, col, name in [
        (40, 105, "#dbe5cc", "Land today"),
        (205, 105, "#f4ce91", "Now submerged"),
        (420, 105, "#94c6d9", "Sea at the time"),
        (40, 134, "#005447", "Possible base on surviving land"),
        (420, 134, "#b53916", "Submerged work ground within reach of such a base"),
    ]:
        lines.append(
            f'<rect x="{x}" y="{y - 13}" width="19" height="14" fill="{col}"/>'
        )
        label(x + 28, y, name)
    for top, west, north in [(182, 21, 34.00), (510, 23, 33.80)]:
        r = round((north - 32.5) * 240)
        c = round((west - 19.5) * 240)
        label(40, top - 9, f"{west}° E  ·  {north:.2f}° S")
        label(516, top - 9, f"{west + 1}° E")
        label(943, top - 9, f"{west + 2}° E")
        lines.append(
            f'<g transform="translate(40 {top}) scale({sx} {sy:.6f})" shape-rendering="crispEdges"><rect width="480" height="116" fill="#dbe5cc"/>'
        )
        for mask, color in [
            (now, "#f4ce91"),
            (wet, "#94c6d9"),
            (base, "#005447"),
            (lost, "#b53916"),
        ]:
            for i, row in enumerate(mask[r : r + 116, c : c + 480]):
                runs = np.flatnonzero(np.diff(np.r_[False, row, False])).reshape(-1, 2)
                if runs.size:
                    d = "".join(f"M{j} {i}H{k}v1H{j}Z" for j, k in runs)
                    lines.append(f'<path fill="{color}" d="{d}"/>')
        lines.append("</g>")
    label(
        40, 829, "Modelled terrain and access. No settlement locations are assumed.", 17
    )
    w = 20 * sy / step
    lines.append(f'<path stroke="#183432" stroke-width="3" d="M790 818v9h{w:.1f}v-9"/>')
    label(917, 829, "20 km")
    lines.append("</g></svg>")
    Path(path).write_text("\n".join(lines) + "\n")
