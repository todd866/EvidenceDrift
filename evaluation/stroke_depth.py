"""Follow-up sensitivity to dimension, sparsity and chance after the initial run."""

from fractions import Fraction as F
from math import prod

import numpy as np

from .profile_corners import diffs
from .profile_data import stroke
from .profile_loss import bounds, collapse, evaluate, summary


def conditional(table, seed=19435, reps=10000):
    # Conditional on overall events per arm and on baseline profiles. Null:
    # no prognostic information about the endpoint within either arm.
    rng = np.random.default_rng(seed)
    (a, x), (b, y) = [np.array(arm, dtype=np.int64).T for arm in table]
    if np.min([a, b]) < 10:
        raise ValueError("incomplete profile support")
    u, v = [
        rng.multivariate_hypergeometric(n, int(e.sum()), size=reps, method="marginals")
        for n, e in [(a, x), (b, y)]
    ]
    overall = y.sum() * a.sum() - x.sum() * b.sum()

    def opposite(c, t):
        return np.sum(np.sign(t * a - c * b) * np.sign(overall) < 0, axis=-1)

    null = opposite(u, v)
    return int(opposite(x, y)), np.bincount(null, minlength=9).tolist()


def run():
    three = stroke()
    five = stroke(5)
    for j, t in enumerate(five):
        if [collapse(a, [2, 3, 4]) for a in t] != three[j]:
            raise ArithmeticError("baseline projection")
        print("conditional", j, conditional(three[j]), flush=True)
        for d in range(2, 6):
            tab = [collapse(a, range(5 - d, 5)) for a in t]

            def choices(arm, d=d):
                l, h = bounds(arm, d - 1)[0]
                return h - l + 1

            sizes = [min(x for x, _ in a) for a in tab]
            row = list(evaluate(tab))
            caps = [
                sum(x * y < 0 for _, x, y in diffs(tab, F(k, 100)))
                for k in [1, 2, 5, 10]
            ]
            print(
                j, d, sizes, prod(map(choices, tab)), caps, summary(row, 10), flush=True
            )


if __name__ == "__main__":
    run()
