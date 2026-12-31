"""Sensitivity of the CT shape ordering to assumed load history."""

from itertools import product
from pathlib import Path

lines = Path(__file__).with_name("voxel.txt").read_text().splitlines()


def profile(start, region):
    out = {}
    for line in lines[start : start + 4]:
        label, *values = line.split()
        out[label] = float(values[region])
    assert list(out) == ["front", "up", "down", "chew"]
    return out


# A dimensionless retrospective cost index, not a fatigue law. All
# contrasts divide by the baseline under the same load and region.
print(
    "region power | broad/baseline cost ratios front up down chew | share up at equality vs front"
)
for region, power in product((0, 3), (1, 2, 4)):
    base = profile(2, region)
    wide = profile(20, region)
    costs = {k: (wide[k] / base[k]) ** power for k in base}
    crossing = (costs["front"] - 1) / (costs["front"] - costs["up"])
    assert 0 < crossing < 1
    assert abs(crossing * costs["up"] + (1 - crossing) * costs["front"] - 1) < 1e-10
    print(
        ("anterior" if region == 0 else "neck"),
        power,
        *(round(v, 3) for v in costs.values()),
        round(crossing, 3),
    )
