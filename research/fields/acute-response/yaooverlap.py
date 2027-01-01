"""Exact feasibility for the two invasion splits in Yao et al., Table 2.
No patient data. Only the four group summaries for each of two markers.
"""

from fractions import Fraction as F
from pathlib import Path
from urllib.request import urlopen
import re, html

source = Path("PMC5527481.source")
body = (
    source.read_text()
    if source.exists()
    else urlopen("https://pmc.ncbi.nlm.nih.gov/articles/PMC5527481/", timeout=40)
    .read()
    .decode()
)
table = re.findall(r"<table\b.*?</table>", body, re.S)[1]
s = " ".join(html.unescape(re.sub(r"<[^>]*>", " ", table)).split())
s = s[s.index("Vascular invasion") : s.index("Differentiation")]
target = [
    (int(n), tuple(map(F, (a, b, c, d))))
    for n, a, b, c, d in re.findall(
        r"(?:Positive|Negative) (\d+) (0\.\d+) ± (0\.\d+).*?(0\.\d+) ± (0\.\d+)", s
    )
]
assert [n for n, _ in target] == [74, 28, 80, 22]
eps = F(1, 2000)


# Each pair stores the first and second raw sums.
def subtract(a, b):
    return (a[0] - b[0], a[1] - b[1])


def summary(i, j, e=0, sem=True):
    n, v = target[i]
    m, r = v[2 * j : 2 * j + 2]
    return n * (m + e), n * (m + e) ** 2 + (n - 1) * (n if sem else 1) * (r + e) ** 2


def fits(i, j, z):
    n, v = target[i]
    m, r = v[2 * j : 2 * j + 2]
    a, b = z
    return (
        abs(a / n - m) < eps
        and (r - eps) ** 2 < (b - a * a / n) / (n * (n - 1)) < (r + eps) ** 2
    )


def possible(n, z, positive):
    a, b = z
    if n == 0:
        return a == b == 0
    # Fixed sum a: equal entries minimize squares. For nonnegative
    # values one concentrated entry maximizes them. Interpolate.
    if n == 1:
        return b == a * a and (not positive or a >= 0)
    return a * a <= n * b and (not positive or (a >= 0 and b <= a * a))


for sem in (True, False):
    lo = summary(3, 0, -eps, sem)[1] - summary(1, 0, eps, sem)[1]
    assert lo > 0  # no nesting even with signed values
    print("SEM" if sem else "SD", "minimum excess in sum of squares", float(lo))
gap = summary(3, 0, -eps)[0] - summary(1, 0, eps)[0]
cap = summary(3, 0, eps)[1] - summary(1, 0, -eps)[1]
assert gap == F(2497, 1000) and cap == F(3810801, 1000000) and gap**2 > cap


def witness(k, j, override=None):
    total = [(F("42.19"), F("46.2")), (F("54.41"), F("96.8"))][j]
    vi, mvi = summary(1, j), summary(3, j)
    if k < 9:
        v = [F(".4"), F(".2")][j]
        shared = (k * v, k * v * v)
    elif k <= 20:
        shared = [(F("10.27"), F("12.1264")), (F("4.8"), F("3.32"))][j]
    else:
        v = [F("2.6"), F(".3")][j]
        shared = subtract(mvi, (v, v * v))
    if override is not None:
        shared = override
    only_v = subtract(vi, shared)
    only_m = subtract(mvi, shared)
    neither = subtract(subtract(total, vi), only_m)
    cells = [(k, shared), (28 - k, only_v), (22 - k, only_m), (52 + k, neither)]
    for n, z in cells:
        assert possible(n, z, k <= 20), (k, j, n, z)
    for i, z in enumerate([subtract(total, vi), vi, subtract(total, mvi), mvi]):
        assert fits(i, j, z), (k, j, i, z)
    return cells


for k in range(22):
    for j in range(2):
        witness(k, j)
print(
    "Both markers fit overlaps 0..20 for nonnegative real values, 0..21 for signed real values."
)
# Keep k and the linear RNA fixed, change the circular RNA allocation.
for a, b in [("1.5", ".3"), ("3.5", "1.5")]:
    cells = witness(10, 1, (F(a), F(b)))
    m1 = cells[0][1][0] / 10
    m0 = cells[1][1][0] / 18
    print("MVI+ vs MVI- inside VI+", m1, m0, "contrast", m1 - m0)
    assert (m1 < m0) == (a == "1.5")
