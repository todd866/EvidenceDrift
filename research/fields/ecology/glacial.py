"""Compare isotope stages under three measures of severity."""

from hashlib import sha256
from subprocess import check_output

import numpy as np

lr = "https://www.lorraine-lisiecki.com/"
noaa = "https://www.ncei.noaa.gov/pub/data/paleo/"


def get(url, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "2", url])
    assert sha256(raw).hexdigest() == digest
    return raw.decode("latin1").splitlines()


bounds = get(
    lr + "LR04_MISboundaries.txt",
    "3e15bfe68e220e48176e685b17645daf0f5a14c1b2c37e6ecdaf43a2b97b2de8",
)
edge = {int(v.split("/")[0]): int(v.split()[1]) for v in bounds[2:35] if "/" in v}
stack = get(
    lr + "LR04stack.txt",
    "7d1a6ca7ffc033e45e20fb76a7f39c8d99df87baa1094260f9dbdc09f0bb8945",
)
sea = get(
    noaa + "contributions_by_author/spratt2016/spratt2016-noaa.txt",
    "02f56f02f709b70ac70fe5e403326272e19b42bf34ee9b1bba3b8322e1375dc1",
)
ice = get(
    noaa + "icecore/antarctica/epica_domec/edc3deuttemp2007.txt",
    "b801fc2e422d427524619be25b50ee86fd63b36eb440eb5044d9bec12a4d1747",
)
bint = get(
    noaa + "contributions_by_author/bintanja2005/bintanja2005.txt",
    "ee6fd316d5a23fd1f164764bbee03630e0f83c029cc06fd91cfba20151d9cd8c",
)
model = np.loadtxt(bint[102:], usecols=(0, 1, 2))[::-1]
assert np.allclose(np.diff(model[:, 0]), 0.1)
marine = np.loadtxt(stack[5:])
level = np.loadtxt([s for s in sea if s and s[0].isdigit()])
temp = np.array(
    [[float(r[2]) / 1000, float(r[4])] for s in ice[92:] if len(r := s.split()) == 5]
)
assert -20 < temp[:, 1].min() < 0 and np.all(np.diff(temp[:, 0]) > 0)
print("ka | marine d18O | long sea m | sigma m | Antarctic anomaly C")
for t in [123, 115, 100, 80, 70, 65, 60, 50, 45, 40, 30, 25, 21, 15, 10, 7]:
    print(
        t,
        *[
            f"{np.interp(t, d[:, 0], d[:, j]):.2f}"
            for d, j in [(marine, 1), (level, 5), (level, 6), (temp, 1)]
        ],
    )
for label, d, j, sign, limit in [
    ("model sea", model, 2, -1, 1000),
    ("model northern land", model, 1, -1, 1000),
    ("marine", marine, 1, 1, 1000),
    ("sea", level, 5, -1, 798),
    ("Dome C", temp, 1, -1, 800),
]:
    grid = np.arange(limit + 1)
    # Integrate each 1 kyr bin by trapezoids including every native knot.
    times = np.unique(np.r_[grid[:-1] + 0.5, d[:, 0]])
    values = np.interp(times, d[:, 0], d[:, j])
    integral = np.r_[0, np.cumsum(np.diff(times) * (values[1:] + values[:-1]) / 2)]
    x = np.r_[0, np.diff(np.interp(grid[:-1] + 0.5, times, integral)), 0]
    assert len(x) == len(grid) and np.all(np.isfinite(x))
    print(label, "MIS | 1, 5, 11 kyr extreme (age of centre)")
    for width in [1, 5, 11]:
        y = np.convolve(x, np.ones(width) / width, mode="same")
        peaks = {}
        for k in range(2, 29, 2):
            if edge[k] > limit:
                continue
            valid = grid[
                (grid >= edge[k - 1] + width // 2) & (grid < edge[k] - width // 2)
            ]
            t = int(valid[np.argmax(sign * y[valid])])
            peaks[k] = t
        order = sorted(peaks, key=lambda k: -sign * y[peaks[k]])
        print(width, " ".join(f"{k}={y[peaks[k]]:.2f}({peaks[k]})" for k in order))

print(
    "Exposure screen | ka interval | depth m | count at or below threshold (minus sigma, central, plus sigma)"
)
assert np.array_equal(level[:, 0], np.arange(799))
for young, old in [(65, 100), (45, 65), (25, 45), (7, 25)]:
    z = level[young:old]
    for depth in (20, 50, 80, 100):
        print(
            young,
            old,
            depth,
            *[int(np.sum(z[:, 5] + s * z[:, 6] <= -depth)) for s in (-1, 0, 1)],
        )
