"""Simulated changes to BodyParts3D geometry. See JOINT.md for attribution."""

import sys
from itertools import product
import numpy as np
from atlas import BONES, EYES, meshes, eye, surface
from compliant import arrest

ANGLES = ((0, 0), (20, 0), (-20, 0), (0, 20), (0, -20))
LABELS = ("base", "upper", "lower", "split", "both")
BUDGET = np.array([400.0, 1600.0, 6400.0])


def frame(pitch, yaw):
    a, b = np.radians([pitch, yaw])
    c, s = np.cos(a), np.sin(a)
    d, t = np.cos(b), np.sin(b)
    return np.array([[d, -t, 0], [t, d, 0], [0, 0, 1]]) @ np.array(
        [[1, 0, 0], [0, c, -s], [0, s, c]]
    )


def patches(x, y, z, xc, zc, apex):
    scale = np.clip((21 - abs(x - xc)) / 8, 0, 1) * np.clip((27 - y + apex) / 8, 0, 1)
    return np.stack(
        [scale * np.clip((10 - abs(z - zc - h)) / 6, 0, 1) for h in (25, -25)]
    )


def entry(ray, u, h, r):
    x, y, z = ray
    q = r * r - (x - u) ** 2 - (z - h) ** 2
    keep = q >= 0
    return y[keep] - np.sqrt(q[keep])


def paths(parts, step):
    bone = np.concatenate([parts[i] for i in BONES])
    front = surface(bone, 0.5)
    for pair, sign in zip(EYES, (-1, 1)):
        xc, zc, tri = eye(parts, pair, sign)
        apex = tri[:, :, 1].min()
        centre = np.array([xc, apex, zc])
        area = patches(*front, xc, zc, apex).sum(axis=1) * 0.25
        height = 4 * area.min() / area
        print(
            "side",
            sign,
            "effective areas",
            *area.round(3),
            "peak shifts",
            *height.round(4),
        )
        a, b = patches(*bone.transpose(2, 0, 1), xc, zc, apex) * height[:, None, None]
        for pitch, yaw in ANGLES:
            rot = frame(pitch, yaw * sign)
            globe = surface((tri - centre) @ rot, 0.125)
            surfaces = []
            for move in (0, a, b, (a + b) / 2, a + b):
                shape = bone - centre
                shape[:, :, 1] -= move
                surfaces.append(surface(shape @ rot, step))
            for u, h, r in product((-8, 0, 8), range(-12, 13, 4), (20, 35, 60)):
                e = entry(globe, u * sign, h, r).min()
                result = []
                for ray in surfaces:
                    gaps = entry(ray, u * sign, h, r) - e
                    gaps = gaps[gaps <= 16]
                    weights = []
                    for w in (25, 100, 400):
                        compression, force, t = arrest(gaps, step**2, w, BUDGET)
                        dent = np.maximum(t[:, None] - gaps, 0)
                        np.testing.assert_allclose(
                            step**2 * (dent**2).sum(1) + w * compression**2,
                            BUDGET,
                            rtol=1e-8,
                        )
                        np.testing.assert_allclose(
                            step**2 * dent.sum(1) + w * compression, force, rtol=1e-8
                        )
                        weights.append([compression, force])
                    result.append(weights)
                yield (pitch, yaw, h, r), result


def run(parts, step):
    m, data = zip(*paths(parts, step))
    pitch, yaw, h, r = np.array(m).T
    values = np.array(data)
    assert values.shape == (630, 5, 3, 2, 3)
    print(
        "step",
        step,
        "label n | baseline positive, down, up, avoided, added, down and reaction up, summed decrease",
    )

    def report(name, mask, w=1, d=1, indices=range(1, 5)):
        a, f = values[mask, 0, w, :, d].T
        for i in indices:
            b, g = values[mask, i, w, :, d].T
            down = a - b > 1e-7
            print(
                name,
                LABELS[i],
                len(a),
                *(
                    int(v.sum())
                    for v in (
                        a > 1e-7,
                        down,
                        b - a > 1e-7,
                        (a > 1e-7) & (b <= 1e-7),
                        (a <= 1e-7) & (b > 1e-7),
                        down & (g - f > 1e-7),
                    )
                ),
                round(float(sum(a - b)), 4),
            )

    all_paths = h == h
    report("all", all_paths)
    for p, y in ANGLES:
        report(f"pitch{p}yaw{y}", (pitch == p) & (yaw == y))
    for k in sorted(set(h)):
        report(f"aim{k}", h == k)
    for w, d in product(range(3), repeat=2):
        report(f"eye{[25, 100, 400][w]}D{[2, 4, 8][d]}", all_paths, w, d)
        base, upper, lower, split, both = values[:, :, w, 0, d].T
        print(
            "both beats better single, split beats both singles, split loses to both singles, joint only elimination",
            *(
                int(v.sum())
                for v in (
                    both + 1e-7 < np.minimum(upper, lower),
                    split + 1e-7 < np.minimum(upper, lower),
                    split > np.maximum(upper, lower) + 1e-7,
                    (np.minimum(upper, lower) > 1e-7) & (both <= 1e-7),
                )
            ),
        )
    for cutoff in (0.01, 0.1, 0.5, 1.0, 2.0):
        print(
            "reduction above",
            cutoff,
            "upper lower split both",
            *np.sum(values[:, 0:1, 1, 0, 1] - values[:, 1:, 1, 0, 1] > cutoff, axis=0),
        )
    gain = values[:, 2, 1, 0, 1] - values[:, 1, 1, 0, 1]
    up = -gain[pitch == 20].sum()
    down = gain[pitch == -20].sum()
    print(
        "rising fraction at tie, upper versus lower",
        round(float(down / (up + down)), 5),
    )
    return values[:, :, 1, 0, 1]


if __name__ == "__main__":
    parts = meshes(sys.argv[1])
    coarse = run(parts, 1.0)
    fine = run(parts, 0.5)
    print("max absolute difference", round(float(abs(coarse - fine).max()), 5))
    for a, b in zip(LABELS[1:], range(1, 5)):

        def saves(x):
            return (x[:, 0] > 1e-7) & (x[:, b] <= 1e-7)

        print(
            a,
            "avoided on both grids, one grid",
            sum(saves(coarse) & saves(fine)),
            sum(saves(coarse) ^ saves(fine)),
        )
