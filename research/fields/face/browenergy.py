"""Sensitivity of static compliance to local modulus changes in a frontal strip."""

import numpy as np
from scipy.sparse.linalg import splu
from browpairs import variants, SPACING, data
from voxel import stiffness, brick, CORNERS


def choose(score, eligible, count):
    # Stable ties use the voxel enumeration order.
    return np.flatnonzero(eligible)[np.argsort(-score[eligible], kind="stable")[:count]]


def solve(mask, brace, half=4, finite=False):
    cells = np.argwhere(mask)
    nodes, index = np.unique(
        (cells[:, None, :] + CORNERS).reshape(-1, 3), axis=0, return_inverse=True
    )
    elements = index.reshape(-1, 8)
    K, dofs = stiffness(elements, SPACING)
    x, y, z = nodes.T
    fixed = (x == 0) | (x == 77)
    if brace:
        fixed |= (z == 0) | (z == 8)
    active = np.repeat(~fixed, 3)
    front = np.full((78, 9), 56)
    np.minimum.at(front, (x, z), y)
    F = np.zeros((len(active), 3))
    for j, s in enumerate([18, 38, 58]):
        patch = (y == front[x, z]) & (abs(x - s) <= half) & (abs(z - 4) <= 2)
        assert patch.sum() == (2 * half + 1) * 5 and not fixed[patch].any()
        F[1::3, j] = patch / patch.sum()

    def response(A):
        u = np.zeros_like(F)
        u[active] = splu(
            A[active, :][:, active].tocsc(), permc_spec="MMD_AT_PLUS_A"
        ).solve(F[active])
        assert abs((A @ u - F)[active]).max() < 1e-8
        return u, (F * u).sum(0)

    u, c = response(K)
    du = u[dofs]
    energy = (du * (brick(SPACING) @ du)).sum(1)
    assert energy.min() > -1e-10
    np.testing.assert_allclose(energy.sum(0), c, rtol=1e-8)
    fraction = energy / c
    a, b, h = cells.T
    eligible = (a >= 8) & (a < 69)
    n = int(eligible.sum() // 10)
    depth = b - mask.argmax(1)[a, h]
    plans = [choose(-b, eligible, n), choose(-depth * 100 - b, eligible, n)]
    plans.extend(choose(v, eligible, n) for v in [*fraction.T, fraction.mean(1)])
    print("eligible, budget", eligible.sum(), n)
    for name, p in zip(["forward", "surface", "low", "middle", "high", "mix"], plans):
        gain = fraction[p].sum(0)
        print(
            name,
            "front count",
            sum(depth[p] == 0),
            "sensitivity %",
            *(f"{v * 100:.2f}" for v in [*gain, gain.mean()]),
        )
        if finite and name != "surface":
            extra, _ = stiffness(elements[p], SPACING)
            extra.resize(K.shape)
            _, altered = response(K + 0.2 * extra)
            change = 1 - altered / c
            assert np.all(change >= gain / 6 - 1e-8) and np.all(
                change <= gain / 5 + 1e-8
            )
            print("actual %", *(f"{v * 100:.3f}" for v in [*change, change.mean()]))
    print(
        "overlap low-middle, middle-high, low-high, forward-mix",
        *[
            len(set(plans[i]) & set(plans[j]))
            for i, j in [(2, 3), (3, 4), (2, 4), (0, 5)]
        ],
    )


if __name__ == "__main__":
    slab = data()
    for cut, packed, brace, half in [
        (1500, False, False, 4),
        (1500, True, False, 4),
        (1500, False, True, 4),
        (1300, False, False, 4),
        (1700, False, False, 4),
        (1500, False, False, 2),
    ]:
        print(
            "threshold, packed, long edges held, half width", cut, packed, brace, half
        )
        solve(variants(slab > cut)[int(packed)], brace, half, cut == 1500 and half == 4)
