"""Stress test Peters flags under two no-effect mechanisms, no missing trials.

MA 419 matches all nine source rows. Use 200,000 replicates at alpha .10.
The observed p threshold is a separate post hoc tail diagnostic.
"""

from collections import defaultdict
from math import sqrt

from .direction import peters_lower

SEED = 914570
REPLICATES = 200000
BATCH = 2000


def pvalue(a, n, b, m):
    import numpy as np
    from scipy.special import stdtr

    v = a + b
    total = n + m
    valid = (v > 0) & (v < total)
    half = 0.5 * ((a == 0) | (b == 0) | (a == n) | (b == m))
    y = np.log(((a + half) * (m - b + half)) / ((b + half) * (n - a + half)))
    w = v * (total - v) / total
    x = 1 / total
    div = w.sum(1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        xc = x - (w * x).sum(1, keepdims=True) / div
        yc = y - (w * y).sum(1, keepdims=True) / div
        xx = (w * xc * xc).sum(1)
        slope = (w * xc * yc).sum(1) / xx
        rss = (w * (yc - slope[:, None] * xc) ** 2).sum(1)
        df = valid.sum(1) - 2
        pv = stdtr(df, slope * np.sqrt(df * xx / rss))
    if not np.all(np.isfinite(pv)):
        raise ValueError("undefined regression")
    return pv, valid.sum(1)


def run(trials, reps=REPLICATES, seed=SEED):
    import numpy as np

    if (
        len(trials) != 9
        or sum(map(len, trials)) != 18
        or any(len({r[2:] for r in g}) != 1 for g in trials)
        or reps < 1
    ):
        raise ValueError("unexpected trial structure")
    observed = peters_lower([r for g in trials for r in g])
    n = np.array([o[1] for g in trials for o in g])
    m = np.array([g[0][3] for g in trials])
    group = np.repeat(np.arange(len(trials)), [len(g) for g in trials])
    first = np.unique(group, return_index=True)[1]
    all_n = np.add.reduceat(n, first)
    events = np.array([sum(q[0] for q in g) + g[0][2] for g in trials])
    out = []
    for variant, rate in (
        ("common", np.full(len(m), events.sum() / (all_n + m).sum())),
        ("per_trial", events / (all_n + m)),
    ):
        rng = np.random.default_rng(seed)
        result = defaultdict(lambda: np.zeros(6, dtype=np.int64))
        for start in range(0, reps, BATCH):
            size = min(BATCH, reps - start)
            a = rng.binomial(n, rate[group], (size, len(n)))
            placebo = rng.binomial(m[group], rate[group], (size, len(n)))
            shared = placebo[:, first]
            cases = {
                "split_shared": (a, n, shared[:, group], m[group]),
                "split_independent": (a, n, placebo, m[group]),
                "combined": (np.add.reduceat(a, first, axis=1), all_n, shared, m),
                "first_arm": (a[:, first], n[first], shared, m),
            }
            for name, args in cases.items():
                pv, usable = pvalue(*args)
                yes = pv < 0.10
                if name == "split_shared":
                    reference = yes
                result[name] += [
                    size,
                    yes.sum(),
                    (pv <= observed).sum(),
                    (usable >= 10).sum(),
                    (reference & ~yes).sum(),
                    (yes & ~reference).sum(),
                ]
        for name, values in result.items():
            k, hits, tail, passes, lost, gained = map(int, values)
            fraction = hits / k
            diff = (lost - gained) / k
            out.append(
                {
                    "model": variant,
                    "layout": name,
                    "seed": seed,
                    "replicates": k,
                    "flags": hits,
                    "fraction": fraction,
                    "mcse": sqrt(fraction * (1 - fraction) / k),
                    "as_small_as_observed": tail,
                    "ten_rows": passes,
                    "only_shared": lost,
                    "only_other": gained,
                    "difference": diff,
                    "paired_mcse": sqrt(((lost + gained) / k - diff**2) / k),
                }
            )
    return out
