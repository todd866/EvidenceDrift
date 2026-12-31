"""Minimum rigid plane separation over all directions, in atlas units."""

import sys
import numpy as np
from scipy.spatial import ConvexHull
from atlas import BONES, EYES, eye, meshes


def margin(bone, globe):
    hull = ConvexHull(bone)
    # A linear functional over a triangle attains its maximum at a vertex.
    # scipy reports outward unit normals and negative offsets inside.
    normals = hull.equations[:, :3]
    offsets = hull.equations[:, 3]
    np.testing.assert_allclose(np.linalg.norm(normals, axis=1), 1)
    support = np.array([maxrow(globe, n) for n in normals])
    gaps = -offsets - support
    j = gaps.argmin()
    n = normals[j]
    direct = maxrow(bone, n) - maxrow(globe, n)
    np.testing.assert_allclose(direct, gaps[j], atol=1e-8)
    return gaps[j], n


def maxrow(points, n):
    return (points @ n).max()


def interval(tri, x, z, r, tol=0.001):
    """Bracket first centre y by inflating vertex radii using triangle diameter."""
    upper = np.inf
    for _ in range(18):
        d = (tri[:, :, 0] - x) ** 2 + (tri[:, :, 2] - z) ** 2
        spread = (
            np.max(np.sum((tri - np.roll(tri, 1, axis=1)) ** 2, axis=2), axis=1) / 3
        )

        def entry(m):
            return np.where(m >= 0, tri[:, :, 1] - np.sqrt(np.maximum(m, 0)), np.inf)

        upper = min(upper, entry(r * r - d).min())
        lower = entry(r * r + spread[:, None] - d).min(axis=1)
        if lower.min() >= upper - tol:
            assert np.isfinite(upper)
            return upper - tol, upper
        a, b, c = tri[lower < upper - tol].transpose(1, 0, 2)
        ab, bc, ca = (a + b) / 2, (b + c) / 2, (c + a) / 2
        tri = (
            np.array([[a, ab, ca], [ab, b, bc], [ca, bc, c], [ab, bc, ca]])
            .transpose(0, 2, 1, 3)
            .reshape(-1, 3, 3)
        )
    raise ArithmeticError("unresolved interval")


def weight(vertices, xc, zc, apex):
    x, y, z = vertices.T
    return (
        np.clip((21 - abs(x - xc)) / 8, 0, 1)
        * np.clip((10 - abs(z - zc - 25)) / 6, 0, 1)
        * np.clip((27 - (y - apex)) / 8, 0, 1)
    )


def swept(bone, globe, xc, zc):
    from itertools import product

    modified = bone.copy()
    modified[:, :, 1] -= 4 * weight(
        bone.reshape(-1, 3), xc, zc, globe[:, :, 1].min()
    ).reshape(-1, 3)
    for radius in (20, 35, 60):
        pairs = []
        ranges = []
        for u, h in product((-8, 0, 8), range(-12, 13, 4)):
            e, b, m = [
                interval(t, xc + u, zc + h, radius) for t in (globe, bone, modified)
            ]

            def first(v):
                if e[1] < v[0]:
                    return 1
                if v[1] < e[0]:
                    return 0
                raise ArithmeticError("overlapping brackets")

            pairs.append((first(b), first(m)))
            ranges.append((m[1] - e[0], b[0] - e[1], m[0] - e[1], b[1] - e[0]))
            if pairs[-1] == (1, 0):
                print(
                    "switch u h depth window",
                    u,
                    h,
                    f"{ranges[-1][0]:.4f}",
                    f"{ranges[-1][1]:.4f}",
                )
        print(
            "radius",
            radius,
            "eye first before/after",
            *np.sum(pairs, axis=0),
            "switches",
            pairs.count((1, 0)),
            pairs.count((0, 1)),
        )

        low, high, possible_low, possible_high = np.array(ranges).T
        for delta in (-2, -1, 0, 1, 2):
            sure = ((low < delta) & (delta < high)).sum()
            possible = ((possible_low < delta) & (delta < possible_high)).sum()
            print("depth", delta, "switch bounds", sure, possible)
        print("robust +/-1", ((low < -1) & (high > 1)).sum())


def run(parts):
    b = {i: np.unique(parts[i].reshape(-1, 3), axis=0) for i in BONES}
    for pair, sign in zip(EYES, (-1, 1)):
        xc, zc, tri = eye(parts, pair, sign)
        g = np.unique(tri.reshape(-1, 3), axis=0)
        swept(np.concatenate([parts[i] for i in BONES]), tri, xc, zc)
        bone = np.concatenate(list(b.values()))
        w = weight(bone, xc, zc, g[:, 1].min())
        for label, cloud in [
            ("base", bone),
            ("rear4", bone + np.outer(w, [0, 4, 0])),
            ("forward4", bone - np.outer(w, [0, 4, 0])),
            ("delete_patch", bone[w == 0]),
            (
                "omit_nasals",
                np.concatenate([v for i, v in b.items() if i not in (3272, 3378)]),
            ),
            ("omit_frontal", np.concatenate([v for i, v in b.items() if i != 3200])),
            (
                "omit_zygomas",
                np.concatenate([v for i, v in b.items() if i not in (3287, 3392)]),
            ),
        ]:
            gap, n = margin(cloud, g)
            print(label, f"{gap:.5f}", *(f"{a:.4f}" for a in n))


if __name__ == "__main__":
    run(meshes(sys.argv[1]))
