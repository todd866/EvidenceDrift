"""Finite two-site settlement scenarios. Published aggregate inputs in persistence.py."""

import numpy as np
from persistence import inputs, stages, capacity

# One opportunity per decade. First site axis is origin.
LABELS = (
    "closed",
    "regular0",
    "regular5",
    "regular10",
    "need0",
    "need5",
    "need10",
    "evacuate5",
)
LOSS = np.array([0, 0, 0.05, 0.1, 0, 0.05, 0.1, 0.05])


def permitted(size):
    larger = size > 2 * size[:, ::-1]
    allowed = larger.copy()
    allowed[0] = False
    allowed[1:4] = True
    allowed[-1] = larger[-1, ::-1]
    return allowed


def relocate(x, rng):
    before = x.sum(2)
    eligible = permitted(before)
    leaving = rng.binomial(x, 0.1) * eligible[:, :, None]
    lost = rng.binomial(leaving, LOSS[:, None, None, None])
    x -= leaving
    x += (leaving - lost)[:, ::-1]
    assert np.array_equal(before.sum(1), x.sum((1, 2)) + lost.sum((1, 2)))
    return leaving.sum((1, 2)), lost.sum((1, 2))


def run(fert, q, n=1200, matched=False):
    groups = 2 if matched else len(LABELS)
    s, stable, _, _, gen = stages(fert)
    years = round(100 * gen)
    env, dem, move = [np.random.default_rng(seed) for seed in (57263, 92109, 3771)]
    lo, hi, med = capacity(q)
    start = np.rint(env.uniform(50000, 60000, n)).astype(int)
    scale = env.uniform(lo[start], hi[start])
    concentration = s * (1 - s) / 0.0025 - 1
    initial = dem.multinomial(325, stable, size=(2, n)).transpose(0, 2, 1)
    x = np.broadcast_to(initial, (groups, 2, 81, n)).copy()
    total = x.sum(2)
    regional = np.zeros((groups, n), bool)
    local = regional.copy()
    vacant = regional.copy()
    before500 = regional.copy()
    departures = np.zeros_like(regional, dtype=np.int64)
    deaths = departures.copy()
    personyears = departures.copy()
    for year in range(years):
        personyears += total.sum(1)
        shock = env.random((2, n)) < 0.14 / gen
        k = np.rint(med[start - year] * scale) / 2
        annual = np.where(shock, 0.5, 1.0) * np.where(total > k, 0.98, 1.0)
        f = fert[15:50, None] * env.normal(1.0, 0.05, n)
        surv = env.beta(
            (s * concentration)[:, None],
            ((1 - s) * concentration)[:, None],
            size=(80, n),
        )
        births = dem.poisson(np.einsum("ij,klij->klj", f, x[:, :, 15:50, :]))
        x[:, :, 1:] = dem.binomial(x[:, :, :-1], surv * annual[:, :, None, :])
        x[:, :, 0] = births
        if (year + 1) % 10 == 0:
            trips, fatal = contrast(x, move) if matched else relocate(x, move)
            departures += trips
            deaths += fatal
        total = x.sum(2)
        regional |= total.sum(1) < 25
        local |= total.min(1) < 13
        vacant |= total.min(1) == 0
        if year == 499:
            before500 = regional.copy()
    assert np.all(~regional | local)
    extinct = total.sum(1) == 0
    assert np.all(~extinct | regional)
    if matched:
        report(regional, local, vacant, extinct, departures, deaths, personyears)
        return
    print("trials", n, "years", years, "seed 57263 92109 3771")
    print(
        "regional by 500, regional ever, local ever, site empty ever, both empty at end, trips and losses per 1000 female-years"
    )
    for j, label in enumerate(LABELS):
        print(
            label,
            *[int(m[j].sum()) for m in (before500, regional, local, vacant, extinct)],
            *[
                round(float(1000 * m[j].sum() / personyears[j].sum()), 5)
                for m in (departures, deaths)
            ],
        )
    print("paired regional differences in pp and Monte Carlo 95% normal limits")
    for i, j in [
        (1, 0),
        (2, 0),
        (3, 0),
        (4, 0),
        (5, 0),
        (6, 0),
        (7, 0),
        (5, 2),
        (5, 7),
        (6, 3),
    ]:
        diff = 100 * (regional[i].astype(float) - regional[j])
        d = diff.mean()
        h = 1.96 * diff.std(ddof=1) / np.sqrt(n)
        print(LABELS[i], LABELS[j], *np.round([d, d - h, d + h], 3))


def contrast(x, rng):
    before = x.sum(2)
    chance = np.empty_like(before, dtype=float)
    chance[0] = 0.0045
    chance[1] = 0.1 * (before[1] > 2 * before[1, ::-1])
    out = rng.binomial(x, chance[:, :, None])
    lost = rng.binomial(out, 0.05)
    x -= out
    x += (out - lost)[:, ::-1]
    assert np.array_equal(before.sum(1), x.sum((1, 2)) + lost.sum((1, 2)))
    return out.sum((1, 2)), lost.sum((1, 2))


def report(regional, local, vacant, extinct, departures, deaths, personyears):
    print(
        "matched",
        regional.shape[1],
        "trials, regional local vacant empty, transfers and deaths per 1000 female-years",
    )
    for j, label in enumerate(["thin regular", "need"]):
        print(
            label,
            *[int(m[j].sum()) for m in (regional, local, vacant, extinct)],
            *[
                round(float(1000 * m[j].sum() / personyears[j].sum()), 5)
                for m in (departures, deaths)
            ],
        )
    delta = 100 * (regional[1].astype(float) - regional[0])
    d = delta.mean()
    h = 1.96 * delta.std(ddof=1) / np.sqrt(len(delta))
    print("need minus thin regular pp and limits", *np.round([d, d - h, d + h], 3))


if __name__ == "__main__":
    import sys
    run(*inputs(), matched="--matched" in sys.argv)
