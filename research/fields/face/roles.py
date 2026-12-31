"""Diploid selection thought experiment. All parameters are hypothetical."""

from itertools import product

import numpy as np


def advance(p, roles, hazard, protection, cost, mixing, local):
    # Rows are scenarios. Columns are two roles. Random mating within each
    # after reassignment. Fractions of the protection trait 0, 1/2 and 1.
    loss = hazard
    slope = hazard * protection - cost
    w0 = np.exp(-loss)
    w1 = np.exp(-loss + slope / 2)
    w2 = np.exp(-loss + slope)
    het = p * (1 - p) * w1
    total = (1 - p) ** 2 * w0 + 2 * het + p**2 * w2
    selected = (p**2 * w2 + het) / total
    weighted = roles * np.where(local, 1, total)
    pool = (weighted * selected).sum(axis=1, keepdims=True) / weighted.sum(
        axis=1, keepdims=True
    )
    return (1 - mixing) * selected + mixing * pool


def run(grid, steps, cost_share=None):
    # Role A covers fraction q, bears fraction f of the added hazard.
    q, f, base, extra, protection, cost, mixing, local = grid.T[:, :, None]
    roles = np.hstack([q, 1 - q])
    fractions = np.hstack([f, 1 - f])
    hazard = base + extra * fractions / roles
    assert np.allclose((hazard * roles).sum(axis=1, keepdims=True), base + extra)
    if cost_share is not None:
        # Keep the mean cost fixed. The same role may do more or less water work.
        shares = np.array([cost_share, 1 - cost_share])
        cost = cost * shares / roles
    p = np.full_like(roles, 0.5)
    for _ in range(steps):
        p = advance(p, roles, hazard, protection, cost, mixing, local)
    assert np.all((0 <= p) & (p <= 1))
    return np.column_stack(((p * roles).sum(axis=1), p))


def examples():
    # Fixed private hazard, varying enforcement, assignment and allocation.
    grid = np.array(
        [
            [0.1, f, 0.01, extra, 0.3, 0.01, m, local]
            for extra, f in [(0, 0.1), (0.03, 0.1), (0.03, 0.9)]
            for m, local in [(1, 0), (1, 1), (0.05, 1), (0, 1)]
        ]
    )
    print("extra shareA mixing local | population A B at generation 200")
    for x, y in zip(grid, run(grid, 200), strict=True):
        print(x[3], x[1], x[6], int(x[7]), *(f"{v:.5f}" for v in y))


def sweep():
    params = list(
        product(
            (0.05, 0.1, 0.25),
            (0.005, 0.01, 0.02),
            (0.01, 0.03, 0.06),
            (0.15, 0.3, 0.45),
            (0.005, 0.01, 0.02),
            (0, 0.05, 0.5, 1),
            (0, 1),
        )
    )
    # Force float type even for integer-valued parameters.
    grid = np.array(
        [
            [q, f, base, extra, b, c, m, local]
            for q, base, extra, b, c, m, local in params
            for f in (q, 0.9)
        ],
        dtype=float,
    )
    print("Pairs", len(params))
    for steps in (20, 100, 200):
        result = run(grid, steps)
        even, concentrated = result[::2, 0], result[1::2, 0]
        slope = grid[::2, 4] * (grid[::2, 2] + grid[::2, 3]) - grid[::2, 5]
        predicted = 1 / (1 + np.exp(-steps * slope / 2))
        np.testing.assert_allclose(even, predicted, atol=1e-12, rtol=0)
        # When reassignment is absent both contribution rules coincide.
        np.testing.assert_allclose(
            result[grid[:, 6] == 0][0::4], result[grid[:, 6] == 0][2::4]
        )
        print(
            "steps mixing local | above to below, below to above, abs change >= .05, min and max change"
        )
        for m, local in product((0, 0.05, 0.5, 1), (0, 1)):
            mask = (grid[::2, 6] == m) & (grid[::2, 7] == local)
            d = concentrated[mask] - even[mask]
            a, b = even[mask] - 0.5, concentrated[mask] - 0.5
            print(
                steps,
                m,
                local,
                int(sum((a > 1e-10) & (b < -1e-10))),
                int(sum((a < -1e-10) & (b > 1e-10))),
                int(sum(abs(d) >= 0.05)),
                f"{min(d):.4f}",
                f"{max(d):.4f}",
            )


def allocation():
    grid = np.array(
        [
            [0.1, 0.9, 0.01, 0.03, 0.3, 0.01, m, local]
            for m, local in product((0, 0.05, 0.5, 1), (0, 1))
        ]
    )
    print("Mean cost .01 | mixing local | share A of cost: 0 .1 .5 .9")
    results = [run(grid, 200, s)[:, 0] for s in (0, 0.1, 0.5, 0.9)]
    np.testing.assert_allclose(results[1], run(grid, 200)[:, 0])
    for row, vals in zip(grid, np.column_stack(results), strict=True):
        print(row[6], int(row[7]), *(f"{v:.5f}" for v in vals))
    # Swap role labels. The population result must stay invariant.
    flipped = grid.copy()
    flipped[:, :2] = 1 - grid[:, :2]
    np.testing.assert_allclose(results[-1], run(flipped, 200, 0.1)[:, 0])
    # Zero risk and zero cost give no change.
    grid[:, [2, 3, 5]] = 0
    np.testing.assert_allclose(run(grid, 200), 0.5)


def trajectory():
    # Separate pools, half the cost borne by A. Independent odds check.
    grid = np.array([[0.1, 0.9, 0.01, 0.03, 0.3, 0.01, 0, 1]])
    t = np.arange(0, 2001)
    a = 1 / (1 + np.exp(-t * (0.28 * 0.3 - 0.05) / 2))
    b = 1 / (1 + np.exp(-t * ((0.01 + 0.003 / 0.9) * 0.3 - 0.005 / 0.9) / 2))
    population = 0.1 * a + 0.9 * b
    peak = int(np.argmax(population))
    cross = int(np.flatnonzero(population < 0.5)[0])
    print("Half cost in A, separate pools | generation population A B")
    for step in (20, peak, 200, cross - 1, cross, 500, 2000):
        result = run(grid, step, 0.5)[0]
        np.testing.assert_allclose(
            result, [population[step], a[step], b[step]], atol=1e-12, rtol=0
        )
        print(step, *(f"{v:.6f}" for v in result))


if __name__ == "__main__":
    examples()
    allocation()
    trajectory()
    sweep()
