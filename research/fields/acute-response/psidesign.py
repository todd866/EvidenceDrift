"""Reconstruct the scale test from Psychiatry International 7:137 Figure 4."""
from math import isclose

# Cohort, scale, week, Cohen d, displayed percent weight (sums to 100.01).
rows = [
    ("Carhart-Harris", "QIDS", 6, .35, 10.41),
    ("Hopkins", "GRID", 1, 2.30, 4.84),
    ("Hopkins", "GRID", 4, 2.30, 4.84),
    ("Hopkins", "GRID", 5, 2.50, 2.92),
    ("Goodwin", "MADRS", 3, .57, 20.04),
    ("Raison", "MADRS", 1, 1.01, 14.24),
    ("Raison", "MADRS", 2, .91, 14.24),
    ("Raison", "MADRS", 4, 1.09, 14.24),
    ("Raison", "MADRS", 6, .93, 14.24),
]


def regression(data, by_scale):
    # Fit a shared slope after centring week and effect within each group.
    groups = {}
    for _, scale, week, d, w in data:
        groups.setdefault(scale if by_scale else "all", []).append((week, d, w))
    means, centered = {}, []
    for key, group in groups.items():
        total = sum(w for x, y, w in group)
        mx = sum(w*x for x, y, w in group)/total
        my = sum(w*y for x, y, w in group)/total
        means[key] = mx, my
        centered.extend((x-mx, y-my, w) for x, y, w in group)
    slope = sum(w*x*y for x, y, w in centered)/sum(w*x*x for x, y, w in centered)
    rss = sum(w*(y-slope*x)**2 for x, y, w in centered)
    return rss, {key: y-slope*x for key, (x, y) in means.items()}


def check(data):
    reduced, _ = regression(data, False)
    full, intercept = regression(data, True)
    df = len(data)-4
    f = ((reduced-full)/2)/(full/df)
    p = (df/(df+2*f))**(df/2)  # F(2, df) survival under row-level assumptions
    delta = [intercept[k]-intercept["GRID"] for k in ("MADRS", "QIDS")]
    avg = sum(r[3]*r[4] for r in data)/sum(r[4] for r in data)
    print(len(data), "rows", "F", f, "df", df, "nominal p", p, "B", delta, "mean", avg)
    return [round(f, 2), *(round(a, 2) for a in delta)]


assert isclose(sum(r[4] for r in rows), 100.01)
assert check(rows) == [23.44, -1.47, -2.02]
check(rows[:1]+rows[3:])
for trial in sorted({r[0] for r in rows}):
    scales = {r[1] for r in rows if r[0] == trial}
    assert len(scales) == 1
    print(trial, next(iter(scales)))
