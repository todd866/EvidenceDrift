"""Recalculate the printed angle summaries and check the table denominators."""

from math import sqrt

from scipy.stats import t, ttest_ind_from_stats

low, high = 133.35, 148.56
sd1, sd2 = 3.87, 5.49
n = 60
a, b = sd1**2 / n, sd2**2 / n
df = (a + b) ** 2 / ((a * a + b * b) / (n - 1))
ci = t.interval(0.95, df, loc=high - low, scale=sqrt(a + b))
test = ttest_ind_from_stats(high, sd2, n, low, sd1, n, equal_var=False)
print(
    "Welch conditional mean difference, CI, t, df, p",
    *(round(x, 3) for x in [high - low, *ci, test.statistic, df]),
    f"{test.pvalue:.3g}",
)
print("gap between sample ranges", round(140.51 - 139.88, 2))
# Table 1, tenths of a percent. A partition of five rounded values
# can be at most 2.5 tenths away from 100 percent.
for site, values in [
    ("Christchurch", [408, 43, 296, 173, 78]),
    ("Bristol", [413, 294, 266, 14, 14]),
    ("Stockholm", [48, 750, 72, 56, 64]),
]:
    print(
        site,
        sum(values) / 10,
        "compatible with partition rounding",
        abs(sum(values) - 1000) <= 2.5,
    )
print(
    "Stockholm abstract percentages if disjoint and complete",
    *(round(100 * x / (6 + 74 + 17), 2) for x in (6, 74)),
)

# Compare like-for-like locations under all six load cases in Table 1 of
# 10.1073/pnas.0808730106. SDs are across nodes, not independent animals.
import csv
from pathlib import Path

with Path(__file__).with_name("feeding.tsv").open() as f:
    rows = list(csv.DictReader(f, delimiter="\t"))
loads = ["molar", "all", "premolar", "max_molar", "max_all", "max_premolar"]
assert len(rows) == 8
for a, m in zip(rows[:4], rows[4:]):
    assert a["region"] == m["region"]
    differences = [float(m[k]) - float(a[k]) for k in loads]
    assert min(differences) > 0
    print(
        a["region"],
        "macaque minus africanus range",
        round(min(differences), 2),
        round(max(differences), 2),
    )
