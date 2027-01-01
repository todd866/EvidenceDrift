"""Read plotted paths as data. Never execute PostScript."""

import hashlib
import re
import sys
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from browbite import PINS, models

EXTRA = {
    "s15": "18eca0948702ea479634adb73eb7541d8d8013cd3916d262e7a4757880fe661f",
    "s5": "3c7e419d0e7ec9a0bd11336b27e3540f4e141e35176e69c0ae644b103c087ea5",
    "s1": "d4cf03037c9bdb780b999c5c70001c91065143a459721c0fe1ec4a5e4b6432fb",
}


def curves(raw):
    text = raw[:300000].decode("latin1").replace("\r\n", "\n")
    ticks = [
        float(y) for y in re.findall(r"236\.816 ([\d.]+) mo\n255\.42 \1 li\n", text)
    ]
    assert len(ticks) == 8 and all(
        abs(a - b - 253.5) < 1 for a, b in zip(ticks[1:], ticks)
    )
    paths = re.findall(
        r"true sadj\n(326\.354 [\d.]+ mo\n(?:[\d.]+ [\d.]+ li\n){13})false sop\n([.\d ]+) cmyk",
        text,
    )
    assert len(paths) == 3
    result = []
    for (path, color), channel in zip(paths, [3, 1, 0]):
        channels = list(map(float, color.split()))
        assert channels[channel] > 0.8 and (channel != 1 or channels[0] < 0.02)
        points = [list(map(float, row.split()[:2])) for row in path.splitlines()]
        assert all(
            abs(x - 326.354 - 141.284 * i) < 0.02 for i, (x, _) in enumerate(points)
        )
        result.append(
            [(ticks[-1] - y) * 700 / (ticks[-1] - ticks[0]) for _, y in points]
        )
    return result


def forces(path):
    with zipfile.ZipFile(path) as archive:
        root = ET.fromstring(archive.read("word/document.xml"))
    rows = [
        ["".join(c.itertext()) for c in r.findall("{*}tc")]
        for r in root.findall(".//{*}tr")
    ]
    assert len(rows) == 6 and rows[2][0] == "Posterior temporalis"
    total = sum(float(row[1]) for row in rows[1:])
    return total - float(rows[2][1]), total


def contrast(x):
    return max(x[:3]) / min(x[3:5])


def bounds(x, err):
    a, b = max(x[:3]), min(x[3:5])
    assert min(a, b) > err >= 0
    return (a - err) / (b + err), (a + err) / (b - err)


def run(folder):
    for name, pin in {**EXTRA, "s3": PINS["s3"]}.items():
        assert hashlib.sha256((folder / name).read_bytes()).hexdigest() == pin
    table = {k: [r[2] for r in v] for k, v in models(folder / "s3").items()}
    original, beam, added = curves((folder / "s15").read_bytes())
    error = max(abs(a - b) for a, b in zip(table["GRGL"], original))
    print("max original discrepancy", f"{error:.3f}")
    assert error < 1
    force, total = forces(folder / "s5")
    print("per side N", f"{force:.2f} {total:.2f}")
    for name, x in [("original", original), ("beam", beam), ("plusPT", added)]:
        print(
            name,
            "peak brow site",
            1 + x.index(max(x[:3])),
            "ratio and +/-1 envelope",
            *(f"{r:.4f}" for r in (contrast(x), *bounds(x, 1))),
        )
        print("same side ratios", *(f"{x[i] / x[i + 2]:.4f}" for i in [1, 2]))
    print(
        "min peak lead",
        f"{min(max(x[:3]) - sorted(x[:3])[-2] for x in [original, beam, added]):.3f}",
    )
    print(
        "largest PT/base upper ratio +/-1 and force ratio",
        f"{max((c + 1) / (b - 1) for c, b in zip(added, beam)):.4f} {total / force:.4f}",
    )
    print(
        "below original and below beam",
        sum(a < b for a, b in zip(added, original)),
        sum(a < b for a, b in zip(added, beam)),
    )
    print("site changePT_pct perForceChange_pct methodRange sevenRange")
    for i, (a, b, c) in enumerate(zip(original, beam, added)):
        data = [v[i] for v in table.values()]
        print(
            i + 1,
            f"{100 * (c / b - 1):.2f} {100 * (c / b * force / total - 1):.2f} {max(a, b, c) - min(a, b, c):.2f}",
            max(data) - min(data),
        )
    print(
        "seven original ratio range",
        *(
            f"{r:.4f}"
            for r in (
                min(map(contrast, table.values())),
                max(map(contrast, table.values())),
            )
        ),
    )
    for i in range(3):
        others = [x for k, x in table.items() if k != "GRGL"]
        print(
            "site",
            i + 1,
            "other six outside three-method interval",
            sum(
                not min(original[i], beam[i], added[i]) - 1
                <= x[i]
                <= max(original[i], beam[i], added[i]) + 1
                for x in others
            ),
        )


if __name__ == "__main__":
    run(Path(sys.argv[1]))
