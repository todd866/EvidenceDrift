"""Symmetric paired patch locations on the archived frontal CT strip."""

import numpy as np
from scipy.sparse.linalg import splu
from scipy.ndimage import label
from rim import scan
from voxel import CORNERS, stiffness

SPACING = np.array([1.0, 1.0, 2.0])


def data():
    return scan()[42:119, 15:71, 9:17]


def variants(mask):
    groups, n = label(mask)
    assert n > 0
    base = groups == 1 + np.bincount(groups.ravel())[1:].argmax()
    assert base.any(axis=1).all()
    front = base.argmax(axis=1, keepdims=True)
    thickness = base.sum(axis=1, keepdims=True)
    offset = np.arange(mask.shape[1])[None, :, None] - front
    packed = (offset >= 0) & (offset < thickness)
    assert np.array_equal(base.argmax(1), packed.argmax(1))
    assert np.array_equal(base.sum(1), packed.sum(1))
    assert label(packed)[1] == 1
    return base, packed


def solve(mask, inset, sites, half=4):
    cells = np.argwhere(mask)
    nodes, index = np.unique(
        (cells[:, None, :] + CORNERS).reshape(-1, 3), axis=0, return_inverse=True
    )
    K, _ = stiffness(index.reshape(-1, 8), SPACING)
    x, y, z = nodes.T
    fixed = (x <= inset) | (x >= mask.shape[0] - inset)
    active = np.repeat(~fixed, 3)
    lu = splu(K[active, :][:, active].tocsc(), permc_spec="MMD_AT_PLUS_A")
    profile = np.full((mask.shape[0] + 1, mask.shape[2] + 1), mask.shape[1])
    np.minimum.at(profile, (x, z), y)
    front = y == profile[x, z]
    loads = np.zeros((len(nodes) * 3, len(sites)))
    depth = []
    for j, s in enumerate(sites):
        p = front & (abs(x - s) <= half) & (abs(z - 4) <= 2)
        assert p.sum() == (2 * half + 1) * 5 and not fixed[p].any()
        loads[1::3, j] = p / p.sum()
        depth.append(int(y[p].sum()))
    disp = np.zeros_like(loads)
    disp[active] = lu.solve(loads[active])
    residual = K @ disp - loads
    assert np.abs(residual[active]).max() < 1e-8
    assert np.allclose(residual[1::3][fixed].sum(0), -1)
    C = loads.T @ disp
    assert np.max(abs(C - C.T)) < 1e-8
    assert np.linalg.eigvalsh(C).min() > 0
    return np.array(depth), C


def pair(C, i, j):
    a, b, c = C[i, i], C[j, j], C[i, j]
    assert a + b - 2 * c > 0
    return (a, b, c, (b - c) / (a + b - 2 * c))


def sweep(slab, threshold, inset, half):
    sites = list(range(10, 35)) + list(range(67, 42, -1))
    base, compact = variants(slab > threshold)
    dep, C = solve(base, inset, sites, half)
    other, D = solve(compact, inset, sites, half)
    assert np.array_equal(dep, other)
    rows = []
    for i, x in enumerate(sites[:25]):
        j = i + 25
        rows.append(
            (
                x,
                (dep[j] - dep[i]) / ((2 * half + 1) * 5),
                *pair(C, i, j),
                *pair(D, i, j),
            )
        )
    return np.array(rows)


def share(a, b, c, travel=4, pad=0):
    # Unit initial gap, equal series compliance at the two patches.
    a, b = a + pad, b + pad
    p = b * travel - c * (travel - 1)
    q = a * (travel - 1) - c * travel
    assert np.all(p > 0) and np.all(a * b > c * c)
    q = np.maximum(0, q)
    return p / (p + q)


def report(r):
    x, g, a, b, c, f, A, B, C, F = r.T
    print(
        "first ahead, ahead at slope .04, softer, fitted share below half",
        *(
            np.count_nonzero(v)
            for v in (g > 0, g > 0.04 * (77 - 2 * x), a > b, f < 0.5)
        ),
    )
    print("ahead and switches majority (base < half, packed > half), by travel")
    for t in (3, 4, 5):
        print(
            t,
            [
                int(v)
                for v in x[
                    (g > 0) & (share(a, b, c, t) < 0.5) & (share(A, B, C, t) > 0.5)
                ]
            ],
        )
    j = 16
    assert x[j] == 26
    for name, u, v, w in [("base", a[j], b[j], c[j]), ("packed", A[j], B[j], C[j])]:
        print(
            name,
            "touch, parity, share at four, padded share (pad = base first compliance)",
            *(
                f"{value:.5f}"
                for value in (
                    u / (u - w),
                    (u + w) / (u - v),
                    share(u, v, w),
                    share(u, v, w, pad=a[j]),
                )
            ),
        )


def main():
    slab = data()
    for t, b, h in [
        (1500, 0, 4),
        (1300, 0, 4),
        (1700, 0, 4),
        (1500, 4, 4),
        (1500, 0, 2),
    ]:
        r = sweep(slab, t, b, h)
        print("threshold, inset, half-width", t, b, h)
        report(r)
        print("x, gap, base a b c fitted_share, packed a b c fitted_share")
        for row in r:
            print(int(row[0]), *(f"{x:.5f}" for x in row[1:]))


if __name__ == "__main__":
    main()
