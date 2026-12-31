"""Frontal paired contacts on two surfaces. Sources and assumptions in TRANSFER.md."""
import sys
from itertools import product

import numpy as np

from atlas import BONES, EYES, meshes, eye, surface
from compliant import arrest
from joint import BUDGET, patches
from lobes import envelope, LAYOUT
from rim import front, scan

EPS = 1e-7


def sources(path):
    parts = meshes(path)
    bone = np.concatenate([parts[i] for i in BONES])
    sides = []
    for pair, sign in zip(EYES, (-1, 1)):
        xc, zc, tri = eye(parts, pair, sign)
        centre = np.array([xc, tri[:, :, 1].min(), zc])
        sides.append((surface(bone - centre, .5), surface(tri - centre, .125)))
    yield "atlas", .25, sides
    v = scan()
    for cut in (1500, 1300, 1700):
        x, y, z = front(v, cut).T
        yield f"CT{cut}", 2, [((x-xc, y-50, 92-z), None) for xc in (79, 135)]


def edits(ray, height):
    # Translate each patch centre independently from ±25 to ±height.
    x, y, z = ray
    a = np.stack([patches(x, y, z, 0, s*(height-25), 0)[i]
                  for i, s in enumerate((1, -1))])
    mass = a.sum(1)
    assert min(mass) > 0
    return a * (4 * mass.min() / mass)[:, None]


def onset(centres, r, depth, globe):
    if depth is None:
        return envelope(globe, centres, r).min()
    return depth + 12 - np.sqrt((r+12)**2 - min(x*x+z*z for x, z in centres))


def solve(gap, area):
    c, f, t = arrest(gap, area, 100, BUDGET)
    w = np.maximum(0, t[:, None]-gap)
    np.testing.assert_allclose(area*(w*w).sum(1)+100*c*c, BUDGET)
    np.testing.assert_allclose(area*w.sum(1)+100*c, f)
    cap = area * np.minimum(gap, 0) @ np.minimum(gap, 0)
    assert np.array_equal(c > EPS, BUDGET > cap)
    return c, f


def paths(sides, area, height, depth, layout):
    for ray, globe in sides:
        x, y, z = ray
        shift = edits(ray, height)
        for u, h, r in product((-8, 0, 8), range(-12, 13, 4), (12, 16, 20)):
            centres = [(u+a, h+b) for a, b in LAYOUT[layout]]
            q = np.maximum.reduce([r*r-(x-a)**2-(z-b)**2 for a, b in centres])
            j = q >= 0
            g = y[j]-np.sqrt(q[j])-onset(centres, r, depth, globe)
            base, force = solve(g, area)
            row = [base > EPS]
            for move in shift[:, j]:
                c, f = solve(g-move, area)
                assert np.all(c <= base+EPS)
                row.extend([base-c, (base > EPS) & (c <= EPS),
                            (base > c+EPS) & (f > force+EPS)])
            yield row


def overlap(sides, depth):
    total = 0
    for (x, y, z), _ in sides:
        total += np.count_nonzero(x*x+(y-depth-12)**2+z*z < 144)
    return total


def run(path):
    print("source height depth layout D exposed upper_gain spared higher_force lower_gain spared higher_force")
    for name, area, sides in sources(path):
        depths = [None, 0, -4, 4] if name == "atlas" else [0, -4, 4]
        for depth in (-4, 0, 4):
            print("front_inside_sphere", name, depth, overlap(sides, depth))
        for ht, depth, layout in product((25, 19), depths, ("across", "vertical")):
            data = np.array(list(paths(sides, area, ht, depth, layout)))
            assert data.shape == (126, 7, 3)
            if layout == "vertical" and depth == 0:
                by_height = data[:, :, 1].reshape(2, 3, 7, 3, 7).sum((0, 1, 3))
                for h, row in zip(range(-12, 13, 4), by_height):
                    print("aim", name, ht, h, int(row[0]), round(row[1], 5), round(row[4], 5))
            for d, row in zip((2, 4, 8), data.sum(0).T):
                print(name, ht, depth if depth is not None else "native", layout, d,
                      *(round(x, 4) if j in (1, 4) else int(x) for j, x in enumerate(row)))


if __name__ == "__main__":
    run(sys.argv[1])
