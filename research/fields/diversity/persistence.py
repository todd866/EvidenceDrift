"""Independent numerical implementation of one-pulse Sahul settlement.
See PERSISTENCE.md for model provenance, assumptions and checks.
"""

from io import BytesIO
from hashlib import sha256
from subprocess import check_output
import numpy as np

BASE = "https://raw.githubusercontent.com/cjabradshaw/SahulHuman/be4a1bc311be35a4eb753f3cabf3f1a63ae262e2/"


def load(name, digest):
    raw = check_output(["curl", "-fsSL", "--retry", "3", BASE + name])
    assert sha256(raw).hexdigest() == digest
    return np.loadtxt(
        BytesIO(raw.replace(b"\r\n", b"\n").replace(b"\r", b"\n")),
        skiprows=1,
        delimiter=",",
    )


def inputs():
    table = load(
        "world2013lifetable.csv",
        "10a61d970eaea2ae98e74a15ad858b5df61e5374c320a74587556e8c8d296fdb",
    )
    climate = load(
        "ClimateSahul_Npp.csv",
        "8009c5e762412a7af472aa80286c5c375e7a065a8a05bf44457c7aae6898fd8e",
    )
    fert = table[:81, -1]
    north = climate[(climate[:, 0] >= -14) & (climate[:, 0] <= 0), 2:]
    print("northern cells", len(north))
    return fert * 2.345 / fert.sum(), np.quantile(north, [0.25, 0.5, 0.75], axis=0)


def capacity(q):
    z = q + abs(q[0].min())
    lo, mid, hi = [
        np.interp(np.arange(120001), np.arange(121) * 1000, v[::-1])
        for v in z / z[1].max()
    ]
    return lo / mid, hi / mid, mid / lo * np.rint(47000 / lo)


def stages(fert):
    age = np.arange(81)
    l = np.rint(
        10000
        * np.exp(
            0.422 / 1.131 * np.expm1(-1.131 * age)
            - 0.013 * age
            - 0.000147 / 0.086 * np.expm1(0.086 * age)
        )
    )
    s = l[1:] / l[:-1]
    model = np.diag(s, -1)
    model[0] = fert
    vals, vecs = np.linalg.eig(model)
    i = np.argmax(abs(vals))
    growth = vals[i].real
    stable = vecs[:, i].real
    stable /= stable.sum()
    r0 = fert @ l / 10000
    gen = np.log(r0) / np.log(growth)
    return s, stable, growth, r0, gen


def simulate(fert, q, n=5000, seed=61913):
    s, stable, growth, r0, gen = stages(fert)
    years = round(100 * gen)
    print("growth, R0, generation, horizon", *np.round([growth, r0, gen], 7), years)
    rng = np.random.default_rng(seed)
    lo, hi, capacity_med = capacity(q)
    start = np.rint(rng.uniform(50000, 60000, n)).astype(int)
    scale = rng.uniform(lo[start], hi[start])
    alpha = s * (s * (1 - s) / 0.05**2 - 1)
    beta = alpha * (1 - s) / s
    assert min(alpha) > 0 and min(beta) > 0
    sizes = np.array([325, 650, 775, 875, 1000, 650, 650, 650, 650])
    labels = ["base"] * 5 + ["no cap", "half shocks", "more shocks", "no shocks"]
    hazard = np.array([0.14] * 6 + [0.07, 0.21, 0.0])[:, None] / gen
    pop = np.broadcast_to(
        sizes[:, None, None] * stable[None, :, None], (len(sizes), 81, n)
    ).copy()
    total = pop.sum(1)
    first = np.full(total.shape, years + 1)
    low = total.copy()
    hit = np.zeros_like(total, dtype=bool)
    prior = hit.copy()
    for year in range(years):
        K = np.rint(scale * capacity_med[start - year])
        limited = total > K
        limited[5] = False
        hit |= limited
        shock = rng.random(n) < hazard
        factor = np.where(limited, 0.98, 1.0) * np.where(shock, 0.5, 1.0)
        f = fert[15:50, None] * rng.normal(1.0, 0.05, n)
        surv = rng.beta(alpha[:, None], beta[:, None], size=(80, n))
        births = np.einsum("ij,kij->kj", f, pop[:, 15:50, :])
        pop[:, 1:] = pop[:, :-1] * surv * factor[:, None, :]
        pop[:, 0] = births
        total = pop.sum(1)
        low = np.minimum(low, total)
        new = (total < 25) & (first > years)
        prior |= new & hit
        first[new] = year + 1
    print(
        "runs",
        n,
        "census scenario | ever below 25, first by 500, first by 1000, still below at end, ever capped, first low after cap",
    )
    for size, label, when, end, h, p in zip(sizes, labels, first, total, hit, prior):
        print(
            2 * size,
            label,
            *[
                int(np.count_nonzero(v))
                for v in [when <= years, when <= 500, when <= 1000, end < 25, h, p]
            ],
        )
    print(
        "risk difference events cap vs unlimited",
        int(sum((low[1] < 25) != (low[5] < 25))),
    )
    print("uncapped below 25 by founder census")
    for size in range(500, 1001, 25):
        print(2 * size, int(sum(low[5] * size / 650 < 25)))
    print("census 1300, base below female thresholds")
    for threshold in (10, 15, 20, 25, 30, 40, 50, 75):
        print(threshold, int(sum(low[1] < threshold)))


if __name__ == "__main__":
    simulate(*inputs())
