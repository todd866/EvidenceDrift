"""One map of the 100 ka branches, used across all lineage sampling dates."""

import sys
from itertools import combinations, product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from routes import AGES, balanced, graphs, propagate

DATES = (5000, 20000, 40000, 60000, 80000)


def vertex_bounds(d, aa, bb, t):
    # Independent exhaustive solution for small branch sets. Fix all except
    # zero, one or two coordinates at box endpoints for a single date.
    assert aa.shape[0] == 1
    n = len(d)
    m = np.vstack((-aa, bb, np.eye(n), -np.eye(n)))
    rhs = np.r_[-t, 1 - t, np.ones(n), np.zeros(n)]
    vals = []
    for ix in combinations(range(len(m)), n):
        try:
            h = np.linalg.solve(m[list(ix)], rhs[list(ix)])
        except np.linalg.LinAlgError:
            continue
        if np.all(m @ h <= rhs + 1e-8):
            vals.append(d @ h)
    return (min(vals), max(vals)) if vals else None


def solve(now, past, t, check=False):
    arr = np.array(past)
    aa = arr[:, 0, :]
    bb = arr[:, 1, :]
    d = now[0] - now[1]
    active = (now.sum(axis=0) + arr.sum(axis=(0, 1))) > 0
    d = d[active]
    aa = aa[:, active]
    bb = bb[:, active]
    m = np.vstack((-aa, bb))
    rhs = np.r_[np.full(len(aa), -t), np.full(len(aa), 1 - t)]
    exact = vertex_bounds(d, aa, bb, t) if check else None
    limits = []
    for sign in (1, -1):
        res = linprog(sign * d, A_ub=m, b_ub=rhs, bounds=(0, 1))
        if res.status == 2:
            assert exact is None and not limits
            return None
        assert res.success
        # A lower certificate valid for every feasible map.
        w = -res.ineqlin.marginals
        assert min(w) >= 0
        lower = np.minimum(0, sign * d + w @ m).sum() - w @ rhs
        assert abs(lower - res.fun) < 1e-8
        limits.append(sign * res.fun)
    if check:
        np.testing.assert_allclose(limits, exact, atol=1e-8, rtol=0)
    return np.array(limits)


def fmt(v):
    return " ".join(f"{100 * x:.3f}" for x in v) if v is not None else "infeasible"


def relaxed(g, now, old, bounds, age):
    # A conditional habitat weight for each pair (intermediate branch,
    # 100 ka branch). Start with Nama and Gumuz in that order.
    current = propagate(g, ages=[age])[0]
    names = [d.name for d in g.demes]
    mids = ["Nama", "Gumuz"] + [
        name
        for j, name in enumerate(names)
        if current[:, j].sum() > 0 and name not in ("Nama", "Gumuz")
    ]
    weights = current[:, [names.index(x) for x in mids]]
    onward = propagate(g, start=age, ages=[100000], samples=mids)[0]
    np.testing.assert_allclose(onward[:2], old, atol=1e-10)
    np.testing.assert_allclose(weights @ onward, now, atol=1e-10)
    onward = onward[:, onward.sum(axis=0) > 0]
    n, m = onward.shape
    # h_ij in [l_j,l_j+r], r=0 is the shared map.
    v = n * m + m + 1
    gap = np.zeros(v)
    gap[: n * m] = ((weights[0] - weights[1])[:, None] * onward).ravel()
    mat = []
    rhs = []
    for i in range(n):
        for j in range(m):
            row = np.zeros(v)
            row[i * m + j] = 1
            row[n * m + j] = -1
            mat.append(-row)
            row[-1] = -1
            mat.append(row)
            rhs.extend([0, 0])
    for i in range(2):
        row = np.zeros(v)
        row[i * m : (i + 1) * m] = onward[i] * (2 * i - 1)
        mat.append(row)
        rhs.append([-0.8, 0.2][i])
    out = []
    for r in (0, 0.25, 0.5, 0.75, 1):
        res = linprog(gap, A_ub=mat, b_ub=rhs, bounds=[(0, 1)] * (v - 1) + [(0, r)])
        if r == 0 and bounds is None:
            assert res.status == 2
            out.append(None)
            continue
        assert res.success
        if r == 0:
            assert abs(bounds[0] - res.fun) < 1e-8
        out.append(res.fun)
    # With no restriction, the two selected branches have [0.8,1] and
    # [0,0.2] shares, and every other branch can have any share.
    delta = weights[0] - weights[1]
    lo = np.zeros(n)
    hi = np.ones(n)
    lo[0] = 0.8
    hi[1] = 0.2
    assert abs(out[-1] - np.minimum(lo * delta, hi * delta).sum()) < 1e-8
    # Worst-case deviations from the two reference shares among the
    # lineages leading to each present branch. Other intermediate branches
    # keep a single free share, as in the unrestricted r=1 case.
    assert delta[0] > 0 > delta[1]
    slope = weights[:, :2].sum()
    epsilon = out[-1] / slope
    assert 0 < epsilon < 0.8
    ref = np.where(delta >= 0, lo, hi)

    # The second branch could have a negative share and the first a share
    # over one under the linear approximation. Solve the clipped problem.
    def gap(e):
        a, b = ref.copy(), ref.copy()
        a[:2] = np.maximum(0, a[:2] - e)
        b[:2] = np.minimum(1, b[:2] + e)
        return weights[0] @ a - weights[1] @ b

    # Check all breakpoints in the two free reference shares.
    def optimum(e):
        minimum = 0.0
        for j in range(n):
            col = weights[:, j]
            if j >= 2:
                minimum += min(delta[j], 0.0)
                continue
            candidates = [
                lo[j],
                hi[j],
                np.clip(e, lo[j], hi[j]),
                np.clip(1 - e, lo[j], hi[j]),
            ]
            minimum += min(
                col[0] * max(0, x - e) - col[1] * min(1, x + e) for x in candidates
            )
        return minimum

    assert abs(optimum(0) - out[-1]) < 1e-8
    if epsilon <= 0.2:
        assert abs(gap(epsilon)) < 1e-8
    from scipy.optimize import brentq

    threshold = brentq(optimum, 0, 1)
    assert threshold >= epsilon - 1e-8
    # Independent LP with two reference shares, four descendant shares
    # and one deviation bound. All other shares take their worst endpoints.
    mat = [np.r_[0, 0, weights[0, :2], -weights[1, :2], 0]]
    for j in range(2, 6):
        diff = np.eye(7)[j] - np.eye(7)[j % 2]
        mat.extend([diff - np.eye(7)[6], -diff - np.eye(7)[6]])
    check = linprog(
        np.eye(7)[6],
        A_ub=mat,
        b_ub=[-np.minimum(delta[2:], 0).sum()] + [0] * 8,
        bounds=[(0.8, 1), (0, 0.2)] + [(0, 1)] * 5,
    )
    assert check.success and abs(check.fun - threshold) < 1e-8
    return out, threshold


def run(root):
    scenarios = []
    hidden = {age: [] for age in DATES}
    for path, g in graphs(root):
        f = path.split("/")[-1]
        if "without" in f or "single_origin" in f:
            continue

        def at(age, g=g):
            return propagate(g, age)[list(AGES[AGES > age]).index(100000)]

        now = at(0)
        past = [at(age) for age in DATES]
        score = balanced(*past[0])
        bounds = solve(now, past[:1], 0.8, True)
        assert (bounds is not None) == (score >= 0.8)
        joint = solve(now, past, 0.8)
        mixing = (score - 0.8) / (2 * score - 1) if score >= 0.8 else None
        if mixing is not None:
            np.testing.assert_allclose(mixing + (1 - 2 * mixing) * score, 0.8)
        maps = np.array(
            list(product((0.0, 1.0), repeat=int(sum(past[0].sum(axis=0) > 0))))
        )
        a, b = past[0][:, past[0].sum(axis=0) > 0]
        binary = bool(np.any((maps @ a >= 0.8) & (maps @ b <= 0.2)))
        print(
            path,
            "5ka",
            fmt(bounds),
            "joint",
            fmt(joint),
            "mix",
            fmt([mixing] if mixing is not None else None),
            "binary",
            int(binary),
        )
        for age, old in zip(DATES, past, strict=True):
            result = relaxed(g, now, old, solve(now, [old], 0.8), age)
            hidden[age].append(result)
            if path.startswith("model_fits/"):
                print(
                    age,
                    "hidden",
                    *(
                        fmt([v]) if v is not None else "-"
                        for v in [*result[0], result[1]]
                    ),
                )
        scenarios.append((now, past, score, binary))
    assert len(scenarios) == 20
    print("age r feasible min and max lower bound count permitting gap<=0")
    for age, results in hidden.items():
        for j, r in enumerate((0, 0.25, 0.5, 0.75, 1)):
            vals = [x[j] for x, _ in results if x[j] is not None]
            print(
                age,
                r,
                len(vals),
                fmt([min(vals), max(vals)]),
                int(sum(v <= 1e-9 for v in vals)),
            )
        thresholds = [v for _, v in results if v is not None]
        if thresholds:
            print(
                "minimum bias for gap<=0 range", fmt([min(thresholds), max(thresholds)])
            )
    print(
        "threshold, ages ka, feasible, minimum and maximum present gap, max of lower bounds"
    )
    for t in (0.6, 0.7, 0.75, 0.8, 0.85, 0.9):
        for indexes in ([0], [1], [2], [3], [4], list(range(5))):
            values = [solve(n, [p[j] for j in indexes], t) for n, p, _, _ in scenarios]
            valid = [v for v in values if v is not None]
            print(
                t,
                "+".join(str(DATES[j] // 1000) for j in indexes),
                len(valid),
                fmt(
                    [
                        min(v[0] for v in valid),
                        max(v[1] for v in valid),
                        max(v[0] for v in valid),
                    ]
                    if valid
                    else None
                ),
            )
    for mix in (0, 0.025, 0.05, 0.1, 0.15, 0.2):
        print(
            "mix floor",
            mix,
            "feasible",
            sum(int(mix + (1 - 2 * mix) * s >= 0.8) for _, _, s, _ in scenarios),
        )
    print("binary feasible", sum(z for _, _, _, z in scenarios))


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else None)
