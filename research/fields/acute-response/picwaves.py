"""Published aggregates only. Source and table map in PICWAVES.md."""
from pathlib import Path
import contextlib
import hashlib
import io
import math
import runpy

from scipy.stats import t

src = Path(__file__).resolve().parents[1] / "selection" / "screenmix.py"
assert hashlib.sha256(src.read_bytes()).hexdigest() == "6ac7c2c347d24a5271afe716e8e364c1c8ec2f54559a7405e3394060da0eba2d"
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(src))
rows = prior["subset"]
for group in [rows, rows[:3]]:
    weights = {name: (3.92/math.log(hi/lo))**2 for name, _, _, lo, hi in group}
    print("Wells share", weights["Wells"]/sum(weights.values()))
    for omit in (False, True):
        fit = prior["pool"]([(math.log(o), (math.log(hi/lo)/3.92)**2)
                             for name, _, o, lo, hi in group if not omit or name != "Wells"])
        if not omit:
            assert fit[5] == 0
        print("omit Wells", omit, "OR, CI, guarded CI", fit[:5])

# Nine-year Methods, survey waves. Synthetic IDs exhibit feasible margins.
n, baseline, year, two, five, nine = 1356, 1187, 1126, 1159, 991, 805
assert 443 + 424 + 489 == n and 421 + 397 + 451 == 1269
print("response fractions", [nine/d for d in (1088, 1269, n)])
universe = set(range(n))
early = set(range(five))
second = set(range(two))
for frame in (n, two):
    bounds = []
    for overlap in range(five + nine - frame, nine + 1):
        late = set(range(five - overlap, five + nine - overlap))
        shared = sorted(early & late)
        assert len(late) == nine and len(shared) == overlap and max(late) < frame
        for minimal in (True, False):
            if minimal:
                b = universe - set(shared[:n-baseline])
                y = universe - set(shared[n-baseline:2*n-baseline-year])
            else:
                b, y = set(range(baseline)), set(range(year))
            assert (len(b), len(y)) == (baseline, year)
            bounds.append((overlap, len(b & y & second & early & late)))
    print("frame, minimum and maximum (late overlap, all waves)", frame, min(bounds), max(bounds))
    assert min(bounds) == (five+nine-frame, five+nine-frame-(n-baseline)-(n-year))
    assert max(bounds) == (nine, nine)

# Nine-year Table 2, printed two-decimal statistic and 42 df.
print("MHI5 contrasts", 60.74-64.91, 61.87-64.91)
print("two-sided p range", [2*t.sf(x, 42) for x in (2.025, 2.015)])
