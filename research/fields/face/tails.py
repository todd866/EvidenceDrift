"""Compare the entire ranked compression curve under equal-volume edits."""

from itertools import product
import sys
import numpy as np
from arches import allocation
from transfer import sources, onset, solve, EPS

WEIGHTS = np.array(
    [(0, 0, 0)] + [(i, j, 4 - i - j) for i in range(5) for j in range(5 - i)]
)
LABELS = ["".join(map(str, row)) for row in WEIGHTS]


def budgets(ray, half):
    upper = allocation(ray, half, 19)
    # No lower midline patch. Only actual cheek patches constrain volume.
    x, y, z = ray
    v = np.clip((10 - abs(z + 19)) / 6, 0, 1) * np.clip((27 - y) / 8, 0, 1)
    w = np.stack([v * np.clip((11 - abs(x - a)) / 6, 0, 1) for a in (-half, half)])
    assert min(w.sum(1)) > 0
    lower = (w / w.sum(1)[:, None]).sum(0) * 4 * min(w.sum(1))
    shapes = np.stack([upper[0], upper[-1], lower])
    masses = shapes.sum(1)
    shapes *= min(masses) / masses[:, None]
    shifts = (WEIGHTS @ shapes) / 4
    np.testing.assert_allclose(shifts[1:].sum(1), min(masses))
    assert shifts.min() >= 0 and shifts.max() <= 4 + EPS
    return shifts, min(masses) / masses[0]


def simulate(sides, half, area):
    (x, y, z), _ = sides[0]
    x = x - half
    steps, ratio = budgets((x, y, z), half)
    rows, entry = [], []
    for angle in range(0, 180, 15):
        dx, dz = np.round(
            9 * np.array([np.cos(np.radians(angle)), np.sin(np.radians(angle))]), 12
        )
        for sign in (1, -1):
            shift = 0.002 if sign == -1 and half > 29 else 0
            xx = x + sign * half
            for u, h, r in product((-8, 0, 8, 12), range(-12, 13, 4), (12, 16, 20)):
                centres = [(sign * u + s * dx, h + s * dz) for s in (-1, 1)]
                assert min(abs(2 * half - sign * a) for a, b in centres) > 12 + r
                q = np.maximum.reduce(
                    [r * r - (xx - a) ** 2 - (z - b) ** 2 for a, b in centres]
                )
                mask = q >= 0
                gap = y[mask] - shift - np.sqrt(q[mask]) - onset(centres, r, 0, None)
                entry.append((gap - steps[:, mask]).min(1, initial=np.inf))
                keep = gap <= 12 + EPS
                val = np.array(
                    [solve(gap[keep] - step, area) for step in steps[:, mask][:, keep]]
                )
                assert np.all(val[:, 0] <= val[0, 0] + EPS)
                rows.append(val)
    return np.array(rows), ratio, np.array(entry)


def curve(c):
    return np.cumsum(np.sort(c, axis=0)[::-1], axis=0)


def report(data, entry):
    c, f = data.transpose(2, 0, 1, 3)
    assert c.shape == (2016, 16, 3)
    for i, d in enumerate((2, 4, 8)):
        a = c[:, :, i]
        assert np.allclose(a[entry >= d], d)
        for delta in (-2, 0, 2):
            # Positive delta means eye farther forward.
            clear = entry + delta >= d
            print(
                "ceiling D, advance, base, every allocation, centre/arches/lower",
                d,
                delta,
                clear[:, 0].sum(),
                clear.all(1).sum(),
                *(clear[:, LABELS.index(key)].sum() for key in ("400", "040", "004")),
            )
        ranked = curve(a)
        gain = ranked[:, [0]] - ranked
        print(
            "D",
            d,
            "base max, worst202 mean, mean",
            *(f"{ranked[k - 1, 0] / k:.5f}" for k in (1, 202, 2016)),
        )
        for k in (1, 20, 101, 202, 504, 1008, 2016):
            row = gain[k - 1, 1:]
            print(
                "top",
                k,
                "best",
                ",".join(np.array(LABELS[1:])[row >= row.max() - EPS]),
                f"{row.max():.5f}",
            )
        for key in ("400", "040", "004"):
            j = LABELS.index(key)
            print(
                "pure",
                d,
                key,
                *(f"{gain[k - 1, j]:.5f}" for k in (202, 2016)),
                sum((a[:, j] + EPS < a[:, 0]) & (f[:, j, i] > f[:, 0, i] + EPS)),
            )
        if d == 4:
            print(
                "allocation, summed gains for worst 1/20/101/202/504/all, improved, spared, improved with higher force"
            )
            for j in range(1, len(LABELS)):
                improved = a[:, j] + EPS < a[:, 0]
                print(
                    LABELS[j],
                    *(f"{gain[k - 1, j]:.5f}" for k in (1, 20, 101, 202, 504, 2016)),
                    improved.sum(),
                    ((a[:, 0] > EPS) & (a[:, j] <= EPS)).sum(),
                    (improved & (f[:, j, i] > f[:, 0, i] + EPS)).sum(),
                )
            print("angle centre arches lower gains")
            for angle, row in enumerate((a[:, [0]] - a).reshape(12, 168, 16).sum(1)):
                print(
                    15 * angle,
                    *(
                        f"{row[LABELS.index(label)]:.4f}"
                        for label in ("400", "040", "004")
                    ),
                )
        j = 1 + gain[-1, 1:].argmax()
        print(
            "total winner",
            LABELS[j],
            "also best within tolerance at",
            sum(gain[:, j] + EPS >= gain[:, 1:].max(1)),
            "of",
            len(a),
            "cutoffs",
        )


if __name__ == "__main__":
    for name, area, sides in sources(sys.argv[1]):
        data, ratio, entry = simulate(sides, 29.803925 if name == "atlas" else 28, area)
        print(name, "fraction of original budget", round(ratio, 6))
        report(data, entry)
