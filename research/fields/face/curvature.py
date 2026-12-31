"""Cross-surface comparison of aggregate twin maps and model contact, see CURVATURE.md."""

import sys
from itertools import product
from io import BytesIO
from hashlib import sha256
from subprocess import check_output
import numpy as np
from scipy.spatial import cKDTree
from contactmap import learn, select, trials
from transfer import sources, arrest, BUDGET

HASHES = [
    "b70e6608e4c86558f9af13c0b4c7fb9df328a8f6fb0d4c12277e9b96f985214e",
    "30e403ec889be5ffa31e435ab466dc586017bb2f3cd4a344a01000d0a0a0889d",
    "f5f4532dbda59d05088f3bb9848ab972609ef696f95b7c5978a2f026c337dc5e",
    "64c5edb46eca19f8061af5b4abf81b7d93c9359e6f5718636bd0fc74f8607722",
    "cdcfaec000c768b4071718bb8e237c014135ad170d234b44a054cb68bccb4915",
]
LABELS = ("mean", "Gaussian", "curvedness", "shape", "raw_shape")
GRID = [(30, 37, 1.2)] + [
    p
    for p in product((25, 30, 35), (32, 37, 42), (1.0, 1.2, 1.4))
    if p != (30, 37, 1.2)
]


def maps():
    values = []
    for suffix, digest in zip(
        ("ssh", "ssh2", "ssh3", "ssh4", "csh4"), HASHES, strict=True
    ):
        url = f"https://heritabilitymaps.info/map_files/files/{suffix}.ply"
        raw = check_output(["curl", "-fsSL", "--retry", "2", "--max-time", "120", url])
        assert sha256(raw).hexdigest() == digest
        a = np.loadtxt(BytesIO(raw), skiprows=15, max_rows=4249)
        assert a.shape == (4249, 8)
        if values:
            np.testing.assert_array_equal(xyz, a[:, :3])
        else:
            xyz = a[:, :3]
        values.append(a[:, 7])
    h = np.array(values).T
    assert np.all((0 <= h[:, :4]) & (h[:, :4] <= 1))
    return cKDTree(xyz[:, [0, 2]]), h


def interpolate(tree, h, xy, setting):
    level, width, scale = setting
    inward, height = xy.T
    sides = []
    for sign in (-1, 1):
        p = np.column_stack(
            [level + scale * height, 35 + sign * (width - scale * inward)]
        )
        d, j = tree.query(p, k=4)
        w = 1 / np.maximum(d, 1e-8) ** 2
        sides.append(np.einsum("nk,nki->ni", w / w.sum(axis=1, keepdims=True), h[j]))
    return np.mean(sides, axis=0).T


def row_control(move, z):
    out = np.empty_like(move)
    for h in np.unique(z):
        out[:, z == h] = move[:, z == h].mean(1, keepdims=True)
    return out


def evaluate(sides, area, m):
    scores = []
    finite = []
    for (ray, eye), (mask, train, xy) in zip(sides, learn(sides, area), strict=True):
        x, z = xy.T
        weight = np.zeros_like(train)
        edits = []
        for setting in GRID:
            raw = interpolate(*m, xy, setting)
            high = np.stack([select(r, 0.2) for r in raw])
            edits.append(
                np.vstack(
                    [
                        high,
                        row_control(high, z),
                        row_control(high, x),
                        [select(-r, 0.2) for r in raw],
                    ]
                )
            )
        control = np.stack(
            [np.full_like(weight, 0.2), select(train, 0.2), select(-abs(x), 0.2)]
        )
        primary = np.vstack([control, edits[0]])
        np.testing.assert_allclose(primary.mean(1), 0.2)
        gain = np.zeros(len(primary))
        for g, c, f, w, k, j in trials(ray, eye, 0, area, ("s18a45", "s18a135"), mask):
            weight[j] += w[1]
            for t, move in enumerate(primary):
                shifted = g.copy()
                shifted[k] -= move[j]
                new, _, _ = arrest(shifted, area, 100, BUDGET)
                gain[t] += c[1] - new[1]
        scores.append((control @ weight, np.array(edits) @ weight))
        finite.append(gain)
    return sum(a for a, b in scores), sum(b for a, b in scores), sum(finite)


def report(path):
    m = maps()
    for name, area, sides in sources(path):
        control, gains, finite = evaluate(sides, area, m)
        print(
            name,
            "uniform trained central marginal",
            *control.round(5),
            "finite",
            *finite[:3].round(5),
        )
        print(
            "map | marginal high row column low | finite high row column low | marginal high range | wins over uniform row column low /27"
        )
        a, b, d, c = np.split(gains, 4, axis=1)
        for i, label in enumerate(LABELS):
            print(
                label,
                *gains[0, i::5].round(5),
                "|",
                *finite[i + 3 :: 5].round(5),
                "|",
                *np.round([a[:, i].min(), a[:, i].max()], 5),
                "|",
                *((a > v + 1e-8).sum(0)[i] for v in (control[0], b, d, c)),
            )


if __name__ == "__main__":
    report(sys.argv[1])
