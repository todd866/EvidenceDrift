"""Initial pose sensitivity with the original spring weights and contact layouts."""

from itertools import product
import sys
import numpy as np
from contactmap import learn, select
from transfer import sources, onset, LAYOUT
from recoil import load


def rotate(y, z, deg):
    a = np.deg2rad(deg)
    return y * np.cos(a) - z * np.sin(a), y * np.sin(a) + z * np.cos(a)


def offset(deg, above=12, behind=85):
    return -rotate(behind, above, deg)[1]


def poses(sides, area, deg):
    for (ray, eye), (mask, train, _) in zip(sides, learn(sides, area), strict=True):
        x, y, z = ray
        edit = np.zeros_like(y)
        edit[mask] = select(train, 0.2)
        clouds = [rotate(y - 12 - d, z, deg) for d in (0, edit)]
        for layout, u, h, r in product(
            ("s18a45", "s18a135"), (-8, 0, 8), range(-12, 13, 4), (12, 16, 20)
        ):
            centres = [(u + a, h + b) for a, b in LAYOUT[layout]]
            start = onset(centres, r, 0, eye)
            pair = []
            for depth, height in clouds:
                q = np.maximum.reduce(
                    [r * r - (x - a) ** 2 - (height - b) ** 2 for a, b in centres]
                )
                hit = q >= 0
                pair.append((depth[hit] + 12 - np.sqrt(q[hit]) - start, height[hit]))
            yield pair


def stats(y):
    d = y[:, 1] - y[:, 0]
    helped = d[:, 0] < -1e-4
    up = d[:, 2] > 1e-4
    down = d[:, 2] < -1e-4
    return np.column_stack(
        (helped, d[:, 0] > 1e-4, helped & up, helped & down, up, down)
    )


def report(run, path):
    for name, area, sides in sources(path):
        if name not in ("atlas", "CT1500"):
            continue
        print(
            name,
            "pose above behind offset | baseline relief | helped worse helped-up helped-down up down | angle drift | changed flags relief delta",
        )
        records = {}
        for deg in (-12, -6, 0, 6, 12):
            pairs = list(poses(sides, area, deg))
            assert len(pairs) == 252
            for above, behind in [(12, 85), (5, 85), (20, 85)] + (
                [(12, 70), (12, 100)] if abs(deg) == 12 else []
            ):
                h = offset(deg, above, behind)

                def simulate(step):
                    return np.array(
                        [
                            [
                                run(g, z, area, offset=h, radius=72, step=step)
                                for g, z in pair
                            ]
                            for pair in pairs
                        ]
                    )

                y = simulate(0.004)
                gain = lambda a: (a[:, 0, 0] - a[:, 1, 0]).sum()
                check = "-"
                if above == 12 and behind == 85:
                    records[deg] = y
                    fine = simulate(0.002)
                    check = f"{np.count_nonzero(stats(fine) != stats(y))} {gain(fine) - gain(y):.6f}"
                print(
                    deg,
                    above,
                    behind,
                    f"{h:.2f} | {y[:, 0, 0].sum():.4f} {gain(y):.4f} |",
                    *stats(y).sum(0),
                    f"| {y[:, :, 4].max() / 72:.4f} {y[:, :, 3].max():.2g} |",
                    check,
                )

        print(
            "pose | mean paired spin change all | helped here and level, spin up here down level, down here up level"
        )
        for deg, y in records.items():
            a, b = stats(y), stats(records[0])
            print(
                deg,
                f"{(y[:, 1, 2] - y[:, 0, 2]).mean():.6f}",
                *(
                    np.count_nonzero(a[:, i] & b[:, j])
                    for i, j in [(0, 0), (2, 3), (3, 2)]
                ),
            )


if __name__ == "__main__":
    report(load(sys.argv[1]), sys.argv[2])
