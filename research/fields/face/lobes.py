"""Linked rounded contacts on BodyParts3D. See LOBES.md for attribution."""
import sys
from itertools import product
import numpy as np
from atlas import BONES, EYES, meshes, eye, surface
from joint import patches, BUDGET
from compliant import arrest

LAYOUT = {
    "single": [(0, 0)],
    "across": [(-9, 0), (9, 0)],
    "vertical": [(0, -9), (0, 9)],
    "out": [(0, 0), (18, 0)],
    "in": [(0, 0), (-18, 0)],
    "up": [(0, 0), (0, 18)],
    "down": [(0, 0), (0, -18)],
}


for spacing in (12, 18, 24):
    for angle in (0, 45, 90, 135):
        if spacing == 18 and angle in (0, 90):
            continue
        a = np.radians(angle)
        LAYOUT[f"s{spacing}a{angle}"] = [
            (d*np.cos(a), d*np.sin(a)) for d in (-spacing/2, spacing/2)
        ]


def envelope(ray, centres, r):
    x, y, z = ray
    # A single spring per ray, even where the lobes overlap.
    q = np.maximum.reduce([r**2 - (x-u)**2 - (z-h)**2 for u, h in centres])
    j = q >= 0
    return y[j] - np.sqrt(q[j])


def simulate(parts, step):
    bone = np.concatenate([parts[i] for i in BONES])
    front = surface(bone, 0.5)
    for pair, sign in zip(EYES, (-1, 1)):
        xc, zc, tri = eye(parts, pair, sign)
        apex = tri[:, :, 1].min()
        centre = np.array([xc, apex, zc])
        area = patches(*front, xc, zc, apex).sum(axis=1)
        height = 4 * area.min() / area
        a, b = patches(*bone.transpose(2, 0, 1), xc, zc, apex) * height[:, None, None]
        globe = surface(tri - centre, 0.125)
        rays = []
        for move in (0, a, b):
            shape = bone - centre
            shape[:, :, 1] -= move
            x, y, z = surface(shape, step)
            j = (abs(x) < 60) & (abs(z) < 60)
            rays.append((x[j], y[j], z[j]))
        for u, h, r in product((-8, 0, 8), range(-12, 13, 4), (12, 16, 20)):
            for label, offsets in LAYOUT.items():
                centres = [(sign*(u+dx), h+dz) for dx, dz in offsets]
                e = envelope(globe, centres, r).min()
                result = []
                for ray in rays:
                    v = envelope(ray, centres, r) - e
                    c, f, t = arrest(v, step**2, 100, BUDGET)
                    d = np.maximum(t[:, None] - v, 0)
                    np.testing.assert_allclose(step**2*(d*d).sum(1)+100*c*c, BUDGET)
                    np.testing.assert_allclose(step**2*d.sum(1)+100*c, f)
                    result.append([c, f])
                yield label, r, result, e


def run(parts, step):
    labels, radii, data, onset = zip(*simulate(parts, step))
    print("grid", step, "radius layout D exposed upper/lower sums spared higher-reaction-with-reduction")
    def select(label):
        j = np.array(labels) == label
        return np.array(data)[j, 0, 0, 1], np.array(onset)[j]

    for left, right in [("across", "vertical")] + [("single", k) for k in ("out", "in", "up", "down")]:
        x, ex = select(left)
        y, ey = select(right)
        worse = y > x + 1e-7
        earlier = ey < ex - 1e-7
        if left == "single":
            assert np.all(ey <= ex + 1e-9)
            assert np.all(~worse | earlier)
            assert np.all(y - x <= ex - ey + 1e-7)
        print(left, "to", right, "D4 earlier increased reduced new eliminated",
              earlier.sum(), worse.sum(), (x > y+1e-7).sum(),
              ((x <= 1e-7) & (y > 1e-7)).sum(), ((y <= 1e-7) & (x > 1e-7)).sum())
    for r in (0, 12, 16, 20):
        for label in LAYOUT:
            j = (np.array(labels) == label) & ((np.array(radii) == r) | (r == 0))
            c, f = np.array(data)[j].transpose(2, 1, 0, 3)
            assert c.shape[1] == (126 if r == 0 else 42)
            for i in (range(3) if r == 0 else [1]):
                gain = c[0, :, i] - c[1:, :, i]
                spared = (c[0, :, i] > 1e-7) & (c[1:, :, i] <= 1e-7)
                more = (gain > 1e-7) & (f[1:, :, i] > f[0, :, i] + 1e-7)
                print(r, label, 2**(i+1), (c[0, :, i] > 1e-7).sum(),
                      *gain.sum(1).round(4), *spared.sum(1), *more.sum(1))


if __name__ == "__main__":
    parts = meshes(sys.argv[1])
    for step in (1.0, 0.5):
        run(parts, step)
