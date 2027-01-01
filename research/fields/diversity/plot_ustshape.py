"""Draw the first batch from the printed fit results."""

from pathlib import Path
import sys

rows = (
    Path(sys.argv[1])
    .read_text()
    .split("id / single", 1)[1]
    .split("screen", 1)[0]
    .splitlines()[1:]
)
data = {a: list(map(int, v[:6])) for a, *v in (s.split() for s in rows)}
assert len(data) == 12
print(
    '<svg xmlns="http://www.w3.org/2000/svg" width="800" height="445" viewBox="0 0 800 445">'
)
print(
    "<title>Single decay rate by upper distance limit for the observed curve and eleven simulations</title>"
)
print(
    '<rect width="800" height="445" fill="#fafafa"/><g font-family="sans-serif" font-size="16" fill="#263849">'
)


def label(x, y, s, color="#263849", anchor="middle"):
    print(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="{color}">{s}</text>')


def xy(x, y):
    return 96 + 70 * (x - 1), 365 - y


label(80, 30, "Fitted rate per Morgan", anchor="start")
for v in range(0, 251, 50):
    y = 365 - v
    print(f'<path d="M75 {y}h676" stroke="#dce1e6"/>')
    label(51, y + 5, v)
xs = [1, 2, 4, 6, 8, 10]
for x in xs:
    label(xy(x, 0)[0], 391, x)
label(408, 427, "Maximum distance included (cM)")
for name, color, x in [
    ("Published curve refit", "#005686", 168),
    ("Simulation 1652", "#b53e07", 398),
    ("Other ten simulations", "#647484", 635),
]:
    label(x, 65, name, color)
for name in sorted(data, key=lambda a: a in ["observed", "1652"]):
    color = {"observed": "#005686", "1652": "#b53e07"}.get(name, "#9dacba")
    bold = name in ["observed", "1652"]
    points = [xy(x, v) for x, v in zip(xs, data[name], strict=True)]
    coords = " ".join(f"{x},{y}" for x, y in points)
    print(
        f'<polyline points="{coords}" fill="none" stroke="{color}" stroke-width="{4 if bold else 1.4}"/>'
    )
    if bold:
        for x, y in points:
            print(f'<circle cx="{x}" cy="{y}" r="4" fill="{color}"/>')
print("</g></svg>")
