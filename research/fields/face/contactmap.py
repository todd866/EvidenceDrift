"""Aggregate frontal contact sensitivities. No anatomical arrays written."""

from itertools import product
import sys
import numpy as np
from transfer import sources, onset, LAYOUT, BUDGET, arrest


def select(score, fraction):
    # Uniformly split boundary ties. Same integrated displacement per eye.
    target = fraction * len(score)
    edge = np.sort(score)[-int(np.ceil(target))]
    above = score > edge
    tied = score == edge
    ans = above + tied * ((target - above.sum()) / tied.sum())
    assert np.isclose(ans.sum(), target)
    return ans


def profile(g, area):
    c, f, t = arrest(g, area, 100, BUDGET)
    w = np.maximum(0, t[:, None] - g)
    np.testing.assert_allclose(area * (w * w).sum(1) + 100 * c * c, BUDGET)
    np.testing.assert_allclose(area * w.sum(1) + 100 * c, f)
    # Right derivative of compression relief for forward movement.
    return c, f, (c[:, None] > 1e-8) * area * w / f[:, None]


def trials(ray, globe, depth, area, layouts, mask):
    x, y, z = ray
    idx = np.cumsum(mask) - 1
    for layout, u, h, r in product(
        layouts, (-8, 0, 8), range(-12, 13, 4), (12, 16, 20)
    ):
        centres = [(u + a, h + b) for a, b in LAYOUT[layout]]
        q = np.maximum.reduce([r * r - (x - a) ** 2 - (z - b) ** 2 for a, b in centres])
        hit = np.flatnonzero(q >= 0)
        g = y[hit] - np.sqrt(q[hit]) - onset(centres, r, depth, globe)
        keep = g <= 10
        g, hit = g[keep], hit[keep]
        c, f, w = profile(g, area)
        local = np.flatnonzero(mask[hit])
        yield g, c, f, w[:, local], local, idx[hit[local]]


def learn(sides, area):
    records = []
    for sign, (ray, eye) in zip((1, -1), sides, strict=True):
        x, y, z = ray
        mask = (abs(x) <= 20) & (z >= 10) & (z <= 29) & (y <= 27)
        train = np.zeros(mask.sum())
        for _, _, _, w, _, j in trials(ray, eye, 0, area, ("across", "vertical"), mask):
            train[j] += w[1]
        records.append((mask, train, np.column_stack([sign * x[mask], z[mask]])))
    return records


def smooth(records, points, width=3):
    xy = np.concatenate([r[2] for r in records])
    weights = np.concatenate([r[1] for r in records])

    def part(chunk):
        from scipy.spatial.distance import cdist

        A = np.exp(-cdist(chunk, xy, "sqeuclidean") / (2 * width**2))
        return (A @ weights) / A.sum(1)

    return np.concatenate(
        [part(points[i : i + 128]) for i in range(0, len(points), 128)]
    )


def run(sides, area, depth, frac, records, maps):
    values = []
    detail = []
    for sign, (ray, eye) in zip((1, -1), sides, strict=True):
        x, y, z = ray
        index = int(sign < 0)
        mask, train, _ = records[index]
        move = np.stack(
            [
                select(-y[mask], frac),
                select(train, frac),
                np.full(mask.sum(), frac),
                *[select(v, frac) for v in maps[index]],
            ]
        )
        test = np.zeros((3, mask.sum()))
        gains = np.zeros((5, 3))
        more = np.zeros((5, 3))
        helped = np.zeros((5, 3))
        if depth is not None:
            inside = lambda yy: x * x + (yy - 12 - depth) ** 2 + z * z < 144
            assert not inside(y).any()
            for step in move:
                shifted_y = y.copy()
                shifted_y[mask] -= step
                assert not inside(shifted_y).any()
        detail.append(
            [
                [np.average(a[mask], weights=step) for a in (sign * x, z, y)]
                for step in move[:2]
            ]
        )
        base = np.zeros(3)
        for g, c, f, w, k, j in trials(
            ray, eye, depth, area, ("s18a45", "s18a135"), mask
        ):
            test[:, j] += w
            base += c
            for i, step in enumerate(move):
                shifted = g.copy()
                shifted[k] -= step[j]
                new, reaction, _ = arrest(shifted, area, 100, BUDGET)
                helped[i] += c > new + 1e-7
                more[i] += (c > new + 1e-7) & (reaction > f + 1e-7)
                assert np.all(new <= c + 1e-8)
                gains[i] += c - new
        oracle = np.stack([select(row, frac) for row in test])
        best = (oracle * test).sum(1)
        got = move @ test.T
        assert np.all(got <= best + 1e-8)
        values.append(np.vstack([base, test.sum(1), best, got, gains, helped, more]))
    return np.sum(values, axis=0), np.mean(detail, axis=0)


if __name__ == "__main__":
    print(
        "surface depth fraction D | total compression | marginal: all best then five | finite five | helped five | helped with higher reaction five | order: front trained uniform smooth transferred"
    )
    samples = list(sources(sys.argv[1]))
    training = {name: learn(sides, area) for name, area, sides in samples}
    for name, area, sides in samples:
        records = training[name]
        other = training["CT1500" if name == "atlas" else "atlas"]
        maps = [(smooth(records, xy), smooth(other, xy)) for _, _, xy in records]
        for depth, frac in (
            [(0, 0.2)]
            + ([(None, 0.2)] if name == "atlas" else [])
            + (
                [(0, 0.1), (0, 0.4), (-4, 0.2), (4, 0.2)]
                if name in ("CT1500", "atlas")
                else []
            )
        ):
            if name == "atlas" and depth == 4:
                continue
            result, centres = run(sides, area, depth, frac, records, maps)
            if depth == 0 and frac == 0.2:
                print(
                    name,
                    "front then trained centres inward height depth",
                    *(f"{v:.2f}" for v in centres.flat),
                )
            for d, entry in zip((2, 4, 8), result.T):
                print(name, depth, frac, d, *(f"{v:.5f}" for v in entry))
