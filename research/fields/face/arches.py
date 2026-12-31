"""Equal added surface volume above the eye or near the facial midline."""

import sys
from itertools import product
import numpy as np
from transfer import sources, onset, LAYOUT, EPS, solve


def edits(ray, mid, height):
    x, y, z = ray
    vertical = np.clip((10 - abs(z - height)) / 6, 0, 1) * np.clip((27 - y) / 8, 0, 1)
    weights = np.stack(
        [vertical * np.clip((11 - abs(x - xc)) / 6, 0, 1) for xc in (0, mid)]
    )
    mass = weights.sum(1)
    assert min(mass) > 0 and not (weights[0] * weights[1]).any()
    move = weights * (4 * min(mass) / mass)[:, None]
    np.testing.assert_allclose(move.sum(1), move.sum(1)[0])
    return move


def outcome(g, move, area):
    first = g.min(initial=np.inf)
    c0, f0 = solve(g, area)
    out = []
    for step in move:
        shifted = g - step
        start = shifted.min(initial=np.inf)
        c, f = solve(shifted, area)
        assert np.all(c <= c0 + EPS)
        earlier = min(0, start) < min(0, first) - EPS
        intercept = first > EPS and start < -EPS
        out.append(
            np.stack(
                [
                    np.full(3, earlier),
                    np.full(3, intercept),
                    c0 - c,
                    (c0 > EPS) & (c <= EPS),
                    (c0 > c + EPS) & (f > f0 + EPS),
                    (c0 > c + EPS) & (not earlier),
                ]
            )
        )
    return np.array(out)


def allocation(ray, half, height, offset=0):
    # One common surface centred halfway between the eyes.
    x, y, z = ray
    vertical = np.clip((10 - abs(z - height)) / 6, 0, 1) * np.clip((27 - y) / 8, 0, 1)
    w = np.stack(
        [
            vertical * np.clip((11 - abs(x - xc)) / 6, 0, 1)
            for xc in (-half, offset, half)
        ]
    )
    assert ((w > 0).sum(0) <= 1).all()
    mass = w.sum(1)
    assert min(mass) > 0
    left, centre, right = w * (4 * min(mass) / mass)[:, None]
    fractions = np.linspace(0, 1, 5)[:, None]
    moves = fractions * (left + right) / 2 + (1 - fractions) * centre
    np.testing.assert_allclose(moves.sum(1), 4 * min(mass))
    return moves


def paths(sides, name, area, layout, height, depth):
    # Half inter-eye distance, using the scleral box centres or CT proxy.
    half = 29.803925 if name == "atlas" else 28
    x0, y0, z0 = sides[0][0]
    common = (x0 - half, y0, z0)
    splits = allocation(common, half, height)
    if height == 19 and depth == 0:
        splits = np.vstack(
            [splits, *[allocation(common, half, height, d)[[0, -1]] for d in (-2, 2)]]
        )
    for (ray, globe), sign in zip(sides, (1, -1), strict=True):
        y_offset = 0.002 if sign == -1 and name == "atlas" else 0
        x, y, z = common[0] + sign * half, y0 - y_offset, z0
        ray = x, y, z
        moves = np.vstack([edits(ray, sign * half, height), splits])
        for u, h, r in product((-8, 0, 8, 12), range(-12, 13, 4), (12, 16, 20)):
            centres = [(sign * u + a, h + b) for a, b in LAYOUT[layout]]
            assert min(abs(2 * half - sign * a) for a, b in centres) > 12 + r
            q = np.maximum.reduce(
                [r * r - (x - a) ** 2 - (z - b) ** 2 for a, b in centres]
            )
            j = q >= 0
            g = y[j] - np.sqrt(q[j]) - onset(centres, r, depth, globe)
            keep = g <= 12 + EPS
            yield u, h, outcome(g[keep], moves[:, j][:, keep], area)


def report(path):
    print(
        "surface layout height depth band D | arch then midline: earlier intercept gain spared higher_force later_gain_count"
    )
    for name, area, sides in sources(path):
        for layout, height, depth in product(
            ("vertical", "across"), (19, 25), ([0, None] if name == "atlas" else [0])
        ):
            rows = list(paths(sides, name, area, layout, height, depth))
            assert len(rows) == 168
            bands = {"all": rows}
            if depth == 0 and height == 19 and name in ("CT1500", "atlas"):
                bands.update(
                    {
                        "inner": [t for t in rows if t[0] > 0],
                        "outer": [t for t in rows if t[0] <= 0],
                        "high": [t for t in rows if t[1] >= 8],
                        "low": [t for t in rows if t[1] < 8],
                    }
                )
            for label, subset in bands.items():
                values = sum(t[2] for t in subset)
                for i, d in enumerate((2, 4, 8)):
                    if i != 1 and label != "all":
                        continue
                    if label == "all":
                        print(
                            "endpoints",
                            name,
                            layout,
                            height,
                            "native" if depth is None else depth,
                            d,
                            *(f"{v:.4f}" for v in values[[2, 6], 2, i]),
                            *(int(v) for v in values[[2, 6], 3:5, i].flat),
                        )
                        if len(values) > 7:
                            print(
                                "offsets",
                                name,
                                layout,
                                height,
                                depth,
                                d,
                                *(f"{v:.4f}" for v in values[7:, 2, i]),
                            )
                    if i == 1:
                        print(
                            "split",
                            name,
                            layout,
                            height,
                            "native" if depth is None else depth,
                            label,
                            *(f"{v:.4f}" for v in values[2:7, 2, i]),
                        )
                    print(
                        name,
                        layout,
                        height,
                        "native" if depth is None else depth,
                        label,
                        d,
                        *(
                            f"{v:.4f}" if k % 6 == 2 else int(v)
                            for k, v in enumerate(values[:2, :, i].flat)
                        ),
                    )


if __name__ == "__main__":
    report(sys.argv[1])
