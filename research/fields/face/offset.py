"""Paired parallel trajectories around a fixed reference eye. Aggregate output only."""

from itertools import product

import numpy as np

from rim import clearance, front, scan

sizes = (20, 35, 60)


def reach(origin, direction, center, eye):
    # Axial position at which the probe first meets a sphere on its way in.
    delta = center - origin
    axial = delta @ direction
    lateral2 = delta @ delta - axial**2
    chord2 = (np.array(sizes) + eye) ** 2 - lateral2
    assert min(chord2) > 0
    return axial + np.sqrt(chord2)


def compute():
    volume = scan()
    results = []
    for cut in (1300, 1500, 1700):
        points = front(volume, cut)
        x, y, z = points.T
        for side, xc in enumerate((79, 135)):
            w = (
                np.clip((21 - abs(x - xc)) / 8, 0, 1)
                * np.clip((10 - abs(z - 73)) / 6, 0, 1)
                * np.clip((73 - y) / 8, 0, 1)
            )
            projected = points.copy()
            projected[:, 1] -= 4 * w
            for sx, sz in product((-0.35, 0, 0.35), repeat=2):
                d = np.array([sx, -1, sz]) / np.sqrt(1 + sx * sx + sz * sz)
                right = np.array([1, sx, 0]) / np.sqrt(1 + sx * sx)
                up = np.cross(right, d)
                basis = np.stack([right, up, d])
                np.testing.assert_allclose(basis @ basis.T, np.eye(3), atol=1e-12)
                for apex, eye in product((46, 50, 54), (11, 12, 13)):
                    c = np.array([xc, apex + eye, 92])
                    for u, h in product((-8, 0, 8), (-12, -8, -4, 0, 4, 8, 12)):
                        origin = c + u * right + h * up
                        b, p = (
                            clearance(surface, origin, d, sizes, 0) + sizes
                            for surface in (points, projected)
                        )
                        e = reach(origin, d, c, eye)
                        late = reach(origin, d, c + [0, 4, 0], eye)
                        if sx == sz == 0:
                            np.testing.assert_allclose(
                                e, np.sqrt((np.array(sizes) + eye) ** 2 - u * u - h * h)
                            )
                            np.testing.assert_allclose(late, e - 4)
                        for r, m, n, q in zip(
                            sizes, b - e, p - e, b - late, strict=True
                        ):
                            results.append(
                                (cut, side, sx, sz, apex, eye, u, h, r, m, n, q)
                            )
    return np.array(results)


def report(a):
    assert a.shape == (30618, 12)
    cut, side, sx, sz, apex, eye, u, h, r, m, n, q = a.T
    straight = (sx == 0) & (sz == 0)
    centered = (u == 0) & (h == 0)
    assert sum(centered & (m <= 0) & (n > 0)) == 75
    assert sum(centered & straight & (m > 0)) == 105
    np.testing.assert_allclose(q[straight], m[straight] + 4, atol=1e-10)
    assert np.all(n[straight] <= q[straight] + 1e-10)
    assert np.all(n[straight] >= m[straight] - 1e-10)
    special = (m <= 0) & (n > 0) & (q <= 0)
    print("brow only: brow gain >4, eye gain <4, both")
    print(
        *(
            int(sum(special & v))
            for v in (
                n - m > 4 + 1e-9,
                q - m < 4 - 1e-9,
                (n - m > 4 + 1e-9) & (q - m < 4 - 1e-9),
            )
        )
    )
    for group in (straight, ~straight):
        print("crossings with strict margins on both sides, 0.000001 / 0.5 / 1")
        print(*(int(sum(group & (m < -v) & (n > v))) for v in (1e-6, 0.5, 1)))
    print("subset | total bone-first newly-first lost deeper-only shared brow-only")

    def show(name, mask, t=0):
        baseline = m > t
        brow = (n > t) & ~baseline
        deep = (q > t) & ~baseline
        print(
            name,
            *(
                np.count_nonzero(mask & v)
                for v in (
                    True,
                    baseline,
                    brow,
                    baseline & (n <= t),
                    deep & ~brow,
                    deep & brow,
                    brow & ~deep,
                )
            ),
        )

    for k in (-0.35, 0, 0.35):
        show(f"vertical slope {k}", sz == k)
    show("straight", straight)
    for k in np.unique(h):
        show(f"straight height {k:g}", straight & (h == k))
    for label, v in (
        ("lateral", u),
        ("cut", cut),
        ("side", side),
        ("apex", apex),
        ("eye", eye),
        ("probe", r),
    ):
        for k in np.unique(v):
            show(f"straight {label} {k:g}", straight & (v == k))
    for t in (2, 4, 6):
        show(f"straight margin >{t}", straight, t)
    show("straight centered", straight & centered)
    show("all centered", centered)
    show("all", np.ones(len(a), bool))


if __name__ == "__main__":
    report(compute())
