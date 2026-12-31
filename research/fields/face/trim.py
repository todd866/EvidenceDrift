"""In-memory paired analysis of the swimming experiment, Tables 1 and 2."""

import sys
from hashlib import sha256
from itertools import product
from pathlib import Path
from subprocess import check_output

import numpy as np
import pymupdf

URL = "https://www.teamtermin.com/docs/Underwater_Torque_Drag_Efficiency.pdf"


def extract(raw):
    assert (
        sha256(raw).hexdigest()
        == "9a8a6e9ae93ccf7642ab32856deb238986e4b25081003990943af2e7eed1c506"
    )
    with pymupdf.open(stream=raw, filetype="pdf") as doc:

        def block(page, xmin, ymin, ymax, ncols):
            words = sorted(
                (y, x, t)
                for x, y, _, _, t, *_ in doc[page].get_text("words")
                if x > xmin and ymin < y < ymax
            )
            assert len(words) == ncols * 8
            rows = [words[i : i + ncols] for i in range(0, len(words), ncols)]
            assert all(row[-1][0] - row[0][0] < 3 for row in rows)
            return np.array(
                [
                    [float(t) for _, _, t in sorted(row, key=lambda w: w[1])]
                    for row in rows
                ]
            )

        torque = block(2, 450, 69, 143, 3)
        cost = block(3, 330, 359, 437, 6).reshape(8, 2, 3)
        drag = block(3, 330, 475, 553, 6).reshape(8, 2, 3)
        efficiency = block(3, 330, 591, 669, 6).reshape(8, 2, 3)
        labels = [
            [
                t
                for x, y, _, _, t, *_ in doc[p].get_text("words")
                if lo < x < hi and y0 < y < y1
            ]
            for p, lo, hi, y0, y1 in [(2, 214, 244, 69, 143), (3, 297, 330, 359, 437)]
        ]
        assert len(set(labels[0])) == 8 and labels[0] == labels[1]
    return torque, cost, drag, efficiency


def normal(x):
    return x / x.mean(axis=-1, keepdims=True) - 1


def slope(t, y):
    x = np.broadcast_to(normal(t)[:, None, :], y.shape)
    return (x * normal(y)).sum() / (x * x).sum()


def main(raw):
    t, c, d, e = extract(raw)
    np.testing.assert_allclose(t.mean(axis=0), [12.80, 17.76, 22.19], atol=0.005)
    np.testing.assert_allclose(
        c.mean(axis=0), [[0.41, 0.45, 0.48], [0.47, 0.53, 0.57]], atol=0.005
    )
    print("Mean torque", t.mean(axis=0).round(4).tolist())
    print("Mean surface-normalised cost", c.mean(axis=0).round(5).tolist())
    signs = np.array(list(product((-1, 1), repeat=8)))
    for label, y in [("cost", c), ("drag", d), ("efficiency", e)]:
        x = np.broadcast_to(normal(t)[:, None, :], y.shape)
        r = np.corrcoef(x.ravel(), normal(y).ravel())[0, 1]
        loo = [slope(np.delete(t, i, 0), np.delete(y, i, 0)) for i in range(len(t))]
        print(
            label,
            "slope, r, slope omitting one swimmer",
            *(f"{v:.4f}" for v in (slope(t, y), r, min(loo), max(loo))),
        )

        # Remove the common shift for each tube within each speed.
        def residual(tx, yy):
            xx = normal(tx)
            xx = xx - xx.mean(axis=0)
            zz = normal(yy).mean(axis=1)
            zz = zz - zz.mean(axis=0)
            return (
                (xx * zz).sum() / (xx * xx).sum(),
                np.corrcoef(xx.ravel(), zz.ravel())[0, 1],
                (xx**2).sum() / (normal(tx) ** 2).sum(),
            )

        slopes = [
            residual(np.delete(t, i, 0), np.delete(y, i, 0))[0] for i in range(len(t))
        ]
        print(
            "within condition slope, r, remaining torque fraction, slope omitting one swimmer",
            *(f"{v:.4f}" for v in (*residual(t, y), min(slopes), max(slopes))),
        )
        for a, b in [(0, 2), (0, 1), (1, 2)]:
            # One two-speed mean log contrast per person.
            delta = np.log(y[:, :, b] / y[:, :, a]).mean(axis=1)
            p = np.mean(abs(signs @ delta) >= abs(delta.sum()) - 1e-12)
            print(
                "AWL"[a] + " to " + "AWL"[b],
                "positive",
                int(sum(delta > 1e-12)),
                "of 8, geometric % change",
                round(100 * np.expm1(delta.mean()), 3),
                "two-sided sign flip",
                round(p, 6),
            )
    # Hold the axis fixed at the centre of lung volume, as on the balance.
    print(
        "Change from removal: g, signed lever m, net support N, feet-down moment Nm, illustrative cost %"
    )
    for grams, arm in [(19, -0.30), (500, -0.30), (500, 0.30), (500, 0.90)]:
        force = 9.81 * grams / 1000 * (1 - 1.025 / 1.90)
        dt = -force * arm
        print(
            grams,
            arm,
            *(f"{v:.5f}" for v in [force, dt, 100 * slope(t, c) * dt / t.mean()]),
        )


if __name__ == "__main__":
    main(
        Path(sys.argv[1]).read_bytes()
        if len(sys.argv) > 1
        else check_output(["curl", "-fsSL", "--retry", "2", URL])
    )
