"""Two landing sites sharing the same annual vital rates, scenario analysis."""

import numpy as np
from persistence import inputs, stages, capacity


def exchange(a, b, fraction):
    transfer = (a - b) * fraction
    a -= transfer
    b += transfer


def run(fert, q, n=2500):
    s, stable, growth, r0, gen = stages(fert)
    years = round(100 * gen)
    rng = np.random.default_rng(6259)
    lo, hi, med = capacity(q)
    start = np.rint(rng.uniform(50000, 60000, n)).astype(int)
    scale = rng.uniform(lo[start], hi[start])
    concentration = s * (1 - s) / 0.0025 - 1
    # Shared hazards, independent hazards, independent with exchange,
    # halfway shared with exchange, shared hazard including newborns.
    pop = np.broadcast_to(325 * stable[:, None], (5, 2, 81, n)).copy()
    total = pop.sum(2)
    ever = np.zeros((5, n), bool)
    local = ever.copy()
    for year in range(years):
        u, v, w = rng.random((3, n))
        one = u < 0.14 / gen
        two = v < 0.14 / gen
        events = np.stack([one, two, two, np.where(w < 0.5, one, two), one])
        shock = np.stack((np.broadcast_to(one, events.shape), events), axis=1)
        k = np.rint(med[start - year] * scale) / 2
        scale_year = np.where(total > k, 0.98, 1) * np.where(shock, 0.5, 1)
        f = fert[15:50, None] * rng.normal(1, 0.05, n)
        surv = rng.beta(
            (s * concentration)[:, None],
            ((1 - s) * concentration)[:, None],
            size=(80, n),
        )
        births = np.einsum("ij,klij->klj", f, pop[:, :, 15:50, :])
        births[-1] *= np.where(one, 0.5, 1.0)
        pop[:, :, 1:] = pop[:, :, :-1] * surv * scale_year[:, :, None, :]
        pop[:, :, 0] = births
        exchange(pop[2:4, 0], pop[2:4, 1], 0.01)
        total = pop.sum(2)
        ever |= total.sum(1) < 25
        local |= total.min(1) < 12.5
    print(
        "trials",
        n,
        "regional <25, either site <12.5, regional below at end, averted vs shared, added vs shared",
    )
    for j, label in enumerate(
        [
            "shared",
            "separate",
            "separate plus exchange",
            "half shared plus exchange",
            "shared including births",
        ]
    ):
        print(
            label,
            *[
                int(np.count_nonzero(m))
                for m in (
                    ever[j],
                    local[j],
                    total[j].sum(0) < 25,
                    ever[0] & ~ever[j],
                    ~ever[0] & ever[j],
                )
            ],
        )
    assert np.array_equal(ever[0], local[0])
    assert np.array_equal(pop[0, 0], pop[1, 0])


if __name__ == "__main__":
    run(*inputs())
