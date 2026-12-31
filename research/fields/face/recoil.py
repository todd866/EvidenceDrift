"""Recoil and pitch in the diagonal tests of contactmap.py."""

import ctypes as ct
from itertools import product
import sys
import numpy as np
from contactmap import learn, select
from transfer import sources, onset, LAYOUT, arrest


def load(path):
    fun = ct.CDLL(path).pulse
    arr = np.ctypeslib.ndpointer(np.float64, ndim=1, flags="C_CONTIGUOUS")
    fun.argtypes = [ct.c_int, arr, arr] + [ct.c_double] * 6 + [arr]

    def run(g, z, area, offset=10, radius=55, mass=2, pitch=True, speed=4, step=0.004):
        if g.shape != z.shape:
            raise ValueError("unpaired geometry")
        order = np.argsort(g)
        result = np.empty(6)
        k = fun(
            g.size,
            np.ascontiguousarray(g[order], float),
            np.ascontiguousarray((z[order] + offset) / radius, float),
            area / 100,
            offset / radius,
            1 / mass,
            int(pitch) / mass,
            speed,
            step,
            result,
        )
        if k < 0:
            raise ValueError(k)
        return result

    return run


def paths(sides, area):
    for (ray, eye), (mask, train, _) in zip(sides, learn(sides, area), strict=True):
        x, y, z = ray
        edit = np.zeros_like(y)
        edit[mask] = select(train, 0.2)
        for layout, u, h, r in product(
            ("s18a45", "s18a135"), (-8, 0, 8), range(-12, 13, 4), (12, 16, 20)
        ):
            centres = [(u + a, h + b) for a, b in LAYOUT[layout]]
            q = np.maximum.reduce(
                [r * r - (x - a) ** 2 - (z - b) ** 2 for a, b in centres]
            )
            hit = q >= 0
            g = y[hit] - np.sqrt(q[hit]) - onset(centres, r, 0, eye)
            yield (g, g - edit[hit]), z[hit]


def report(run, path):
    for name, area, sides in sources(path):
        if name not in ("atlas", "CT1500"):
            continue
        samples = list(paths(sides, area))
        assert len(samples) == 252
        print(
            name,
            "peak eye sum, relief, helped, worse, helped with higher peak reaction / spin / impulse, max angle, energy drift",
        )
        for label, kwargs in [
            ("fixed", dict(mass=np.inf)),
            ("slide", dict(pitch=False)),
            ("pitch", {}),
            ("light", dict(mass=1)),
            ("heavy", dict(mass=4)),
            ("level", dict(offset=0)),
            ("low", dict(offset=20)),
            ("above5", dict(offset=-5)),
            ("above", dict(offset=-10)),
            ("above15", dict(offset=-15)),
            ("reverse", dict(offset=-20)),
            ("matched", dict(speed=4 * np.sqrt(1.5))),
        ]:

            def responses(dt):
                return np.array(
                    [
                        [run(g, z, area, step=dt, **kwargs) for g in pair]
                        for pair, z in samples
                    ]
                )

            y = responses(0.004)
            if label in ("fixed", "slide"):
                budget = np.array([1600 / (1 + 1 / kwargs.get("mass", 2))])
                exact = np.array(
                    [
                        [
                            [a[0], b[0] / 100]
                            for a, b, _ in [arrest(g, area, 100, budget) for g in pair]
                        ]
                        for pair, z in samples
                    ]
                )
                assert np.max(abs(exact - y[:, :, :2])) < 0.00005
                print(
                    "max static error",
                    label,
                    *np.max(abs(exact - y[:, :, :2]), axis=(0, 1)).round(7),
                )
            if label == "pitch":
                fine = responses(0.002)
                assert np.max(abs(y - fine)[:, :, [0, 1, 2, 5]]) < 0.00005
                print(
                    "max refinement change eye force spin impulse",
                    *np.max(abs(y - fine), axis=(0, 1))[[0, 1, 2, 5]].round(7),
                )
            assert y[:, :, 3].max() < 2e-5
            change = y[:, 1] - y[:, 0]
            print(
                label,
                round(y[:, 0, 0].sum(), 5),
                round(-change[:, 0].sum(), 5),
                end=" ",
            )
            for tol in (1e-4, 1e-3):
                better = change[:, 0] < -tol
                print(
                    better.sum(),
                    (change[:, 0] > tol).sum(),
                    *((better & (change[:, k] > tol)).sum() for k in (1, 2, 5)),
                    end=" | ",
                )
            print(round(y[:, :, 4].max() / 55, 5), round(y[:, :, 3].max(), 7))
            if label.startswith("above") or label in (
                "pitch",
                "low",
                "level",
                "reverse",
            ):
                print(
                    "lever",
                    kwargs.get("offset", 10),
                    "paired median spin change",
                    round(np.median(change[change[:, 0] < -1e-4, 2]), 6),
                )
            if label == "pitch":
                better = change[:, 0] < -1e-4
                fine_change = fine[:, 1] - fine[:, 0]
                for tol in (1e-4, 1e-3):

                    def classify(delta):
                        return (delta > tol).astype(int) - (delta < -tol).astype(int)

                    print(
                        "refinement sign class changes",
                        tol,
                        *(classify(change) != classify(fine_change)).sum(0)[
                            [0, 1, 2, 5]
                        ],
                    )
                    helped = fine_change[:, 0] < -tol
                    print(
                        "fine improved with higher reaction / spin / impulse",
                        helped.sum(),
                        *(
                            (helped & (fine_change[:, k] > tol)).sum()
                            for k in (1, 2, 5)
                        ),
                    )
                for k, metric in enumerate(
                    ("compression", "force", "spin", "drift", "angle", "impulse")
                ):
                    if k in (3, 4):
                        continue
                    print(
                        metric,
                        "median before after paired change, p10 p90 change among improved",
                        *np.round(
                            [
                                *np.median(y[better, :, k], axis=0),
                                *np.quantile(change[better, k], [0.5, 0.1, 0.9]),
                            ],
                            6,
                        ),
                    )
                print("fine gain", round((fine[:, 0, 0] - fine[:, 1, 0]).sum(), 5))
                print(
                    "spin up / down all",
                    *((sign * change[:, 2] > 1e-4).sum() for sign in (1, -1)),
                )


if __name__ == "__main__":
    report(load(sys.argv[1]), sys.argv[2])
