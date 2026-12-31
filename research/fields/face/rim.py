"""Static orbital clearance sensitivity. No CT images or person-level outputs."""

import tarfile
from hashlib import sha256
from io import BytesIO
from itertools import product
from subprocess import check_output

import numpy as np
from scipy.ndimage import label


def scan():
    raw = check_output(
        [
            "curl",
            "-fsSL",
            "--retry",
            "2",
            "--max-time",
            "120",
            "https://graphics.stanford.edu/data/voldata/CThead.tar.gz",
        ]
    )
    assert (
        sha256(raw).hexdigest()
        == "b176037ed1bde45eaff3b94fce1e02037680c515009df5bf00747210b449bbfa"
    )
    with tarfile.open(fileobj=BytesIO(raw)) as archive:
        return np.stack(
            [
                np.frombuffer(archive.extractfile(f"CThead.{i}").read(), ">u2").reshape(
                    256, 256
                )[15:110, 28:185]
                for i in range(20, 73)
            ]
        ).transpose(2, 1, 0)


def front(v, cut):
    groups, n = label(v > cut)
    assert n > 0
    bone = groups == 1 + np.bincount(groups.ravel())[1:].argmax()
    x, z = np.where(bone.any(axis=1))
    return np.column_stack(
        (x + 28, bone.argmax(axis=1)[x, z] + 15, 2 * (z + 20))
    ).astype(float)


def clearance(points, center, normal, radii, eye):
    # Ray from the orbital centre towards the exterior. Larger t means
    # earlier contact with an object moving in from outside.
    delta = points - center
    axial = delta @ normal
    lateral = (delta**2).sum(axis=1) - axial**2
    answer = []
    for r in radii:
        keep = lateral <= r * r
        entry = axial[keep] + np.sqrt(r * r - lateral[keep])
        answer.append(entry.max() - r - eye)
    return np.array(answer)


def run():
    # One axial point three units beyond the globe.
    sizes = [20, 35, 60]
    np.testing.assert_allclose(
        clearance(
            np.array([[0.0, -15.0, 0.0]]),
            np.zeros(3),
            np.array([0.0, -1.0, 0.0]),
            sizes,
            12,
        ),
        3,
    )
    v = scan()
    rows = []
    for cut in (1300, 1500, 1700):
        points = front(v, cut)
        for side, xc in enumerate((79, 135)):
            x, y, z = points.T
            # Taper to zero outside the superior rim. Do not shift the nose.
            weight = (
                np.clip((21 - abs(x - xc)) / 8, 0, 1)
                * np.clip((10 - abs(z - 73)) / 6, 0, 1)
                * np.clip((73 - y) / 8, 0, 1)
            )
            for shift in (-4, 0, 2, 4, 6):
                surface = points.copy()
                surface[:, 1] -= weight * shift
                moved = surface
                for apex, eye, sx, sz in product(
                    (46, 50, 54), (11, 12, 13), (-0.35, 0, 0.35), (-0.35, 0, 0.35)
                ):
                    normal = np.array([sx, -1, sz]) / np.sqrt(1 + sx * sx + sz * sz)
                    center = np.array([xc, apex + eye, 92])
                    margin = np.sqrt(((moved - center) ** 2).sum(axis=1).min()) - eye
                    clear = clearance(moved, center, normal, sizes, eye)
                    for size, c in zip(sizes, clear, strict=True):
                        rows.append(
                            (cut, side, apex, eye, sx, sz, size, shift, c, margin)
                        )
    a = np.array(rows)

    def report(key, mask):
        sub = a[mask]
        groups = []
        ref = None
        for shift in (-4, 0, 2, 4, 6):
            g = sub[sub[:, 7] == shift]
            if ref is not None:
                np.testing.assert_equal(g[:, :7], ref)
            else:
                ref = g[:, :7]
            groups.append(g[:, 8])
        d = np.stack(groups)
        gain = d[3] - d[1]
        print(
            key,
            d.shape[1],
            *[int(sum(q > 0)) for q in d],
            *[round(float(x), 2) for x in np.quantile(gain, [0, 0.5, 1])],
            int(sum(gain > 1e-8)),
            int(sum((d[1] <= 0) & (d[3] > 0))),
            int(sum((d[1] > 0) & (d[3] <= 0))),
        )

    print(
        "group n | positive clearance for shifts -4 0 2 4 6 | gain at +4 min median max | improved, crossed up, crossed down"
    )
    report("all", a[:, 0] > 0)
    margin = np.vstack([a[a[:, 7] == s, 9] for s in (-4, 0, 2, 4, 6)]).min(axis=0)
    print("minimum sampled eye to bone gap", round(float(margin.min()), 3))
    if (margin > 0).any():
        report("no overlap", np.tile(margin.reshape(-1, 243), (1, 5)).ravel() > 0)
    # Match the middle assumed globe position with the deeper one on the
    # unchanged skull. Same radii and direction, shifted path as well as target.
    pick = a[:, 2] == 50
    original = a[pick & (a[:, 7] == 0), 8]
    forward = a[pick & (a[:, 7] == 4), 8]
    deeper = a[(a[:, 2] == 54) & (a[:, 7] == 0), 8]
    print(
        "middle apex n, baseline, +4 brow, +4 deeper eye",
        len(original),
        *[int(sum(v > 0)) for v in (original, forward, deeper)],
    )
    print("baseline nonpositive: brow alone, deeper alone, either works, neither")
    print(
        *[
            int(sum((original <= 0) & ((forward > 0) == f) & ((deeper > 0) == g)))
            for f, g in [(True, False), (False, True), (True, True), (False, False)]
        ]
    )
    print("deeper eye lost", int(sum((original > 0) & (deeper <= 0))))
    for reserve in (0, 2, 4, 6):
        base = a[a[:, 7] == 0, 8]
        more = a[a[:, 7] == 4, 8]
        print(
            "reserve",
            reserve,
            "baseline, projected, added",
            int(sum(base > reserve)),
            int(sum(more > reserve)),
            int(sum((base <= reserve) & (more > reserve))),
        )
    for i, name in [
        (0, "cut"),
        (1, "orbit"),
        (2, "apex"),
        (3, "radius"),
        (5, "vertical"),
        (6, "probe"),
    ]:
        for value in sorted(set(a[:, i])):
            report(f"{name}={value:g}", a[:, i] == value)
    report("straight", (a[:, 4] == 0) & (a[:, 5] == 0))
    report("central", (a[:, 0] == 1500) & (a[:, 2] == 50) & (a[:, 3] == 12))


if __name__ == "__main__":
    run()
