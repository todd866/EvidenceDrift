"""Rainfall coincidence experiment. CHIRPS v3 Africa annual 1981-2024."""

from pathlib import Path
import sys
import hashlib
from math import radians, cos, sin, asin, sqrt
import numpy as np
import rasterio
from rasterio.windows import Window


def read(root):
    data = []
    for year in range(1981, 2025):
        path = root / f"{year}.tif"
        with rasterio.open(path) as src:
            assert src.shape == (1600, 1500) and src.transform.almost_equals(
                rasterio.Affine(0.05, 0, -20, 0, -0.05, 40)
            )
            data.append(src.read(1, window=Window(780, 1400, 171, 120)))
    a = np.stack(data)
    print("window sha256", hashlib.sha256(a.astype("<f4").tobytes()).hexdigest())
    return a


def sites(a, offset=1):
    # Rows 1400..1519, columns 780..950. Distances use nominal cell centres.
    land = (a > 0).all(axis=0)
    shore = 119 - land[::-1].argmax(axis=0) - offset
    assert land[shore, np.arange(171)].all()
    return shore


def distance(a, b):
    x, y = map(radians, a)
    u, v = map(radians, b)
    return 12742 * asin(
        sqrt(sin((y - v) / 2) ** 2 + cos(y) * cos(v) * sin((x - u) / 2) ** 2)
    )


def routes(shore, k, depth=None):
    depth = depth or k

    def point(j, t):
        return (
            19.025 + j * 0.05,
            -30.025 - (int(shore[j]) - t * round(depth / 5.56)) * 0.05,
        )

    groups = []
    for j in range(35, 136, 5):
        for t in (0, 1):
            o = point(j, t)
            pair = []
            for side in (-1, 1):
                d, i = min(
                    (abs(distance(o, point(i, t)) - k), i)
                    for i in range(171)
                    if (i - j) * side > 0
                )
                pair.append((i, t))
            groups.append(((j, t), *pair, (j, 1 - t)))
    dist = [distance(point(*g[0]), point(*p)) for g in groups for p in g[1:3]]
    return groups, (min(dist), max(dist))


def measure(a, k=100, n=11, offset=1, depth=None):
    depth = depth or k
    shore = sites(a, offset)
    groups, d = routes(shore, k, depth)

    def dry(p):
        j, t = p
        x = a[:, shore[j] - t * round(depth / 5.56), j]
        assert min(x) > 0
        cutoff = np.sort(x)[n - 1]
        assert sum(x <= cutoff) == n
        return x <= cutoff

    return np.array([[dry(p) for p in g] for g in groups]).reshape(21, 2, 4, len(a)), d


def failures(q):
    # Counts of no host, averaged over which along-strip partner is retained.
    o, w, e, c = np.moveaxis(q, -2, 0)
    return np.stack(
        [o, o & w & e, ((o & w & c) * 1.0 + (o & e & c)) / 2, o & w & e & c], axis=-1
    )


def viable(q, duration):
    # A household can keep visiting one host across the entire window.
    origins = q[:, :, 0, : q.shape[-1] + 1 - duration]
    options = np.lib.stride_tricks.sliding_window_view(q[:, :, 1:], duration, axis=-1)
    return origins, ~options.any(-1)


def continuity(a):
    print(
        "Fixed inland strip 100 km north. duration reach distances | dry start, same-strip success, third across gain, third farther east/west gain (mean), switch-only extra with three, switch-only extra with two"
    )
    for duration in (1, 2, 3):
        far, _ = measure(a, 150, depth=100)
        _, more = viable(far, duration)
        for k in (50, 100, 150):
            q, d = measure(a, k, depth=100)
            o, can = viable(q, duration)
            along = can[:, :, :2].any(2)
            extra = o & ~along & can[:, :, 2]
            farther = ((o & ~along)[:, :, None, :] & more[:, :, :2]).sum(
                axis=(0, 2, 3)
            ) / 2
            switch = np.lib.stride_tricks.sliding_window_view(
                (~q[:, :, 1:]).any(2), duration, axis=-1
            ).all(-1)
            switch_pair = np.lib.stride_tricks.sliding_window_view(
                (~q[:, :, 1:3]).any(2), duration, axis=-1
            ).all(-1)
            vals = np.stack(
                [
                    o.sum((0, 2)),
                    (o & along).sum((0, 2)),
                    extra.sum((0, 2)),
                    farther,
                    (o & ~can.any(2) & switch).sum((0, 2)),
                    (o & ~along & switch_pair).sum((0, 2)),
                ]
            )
            print(duration, k, *[round(x, 2) for x in d], *vals.T.flatten())


def sensitivity(a):
    print(
        "start end n offset duration | across farther min max worst-year excluding windows touching one year"
    )
    for start, x, n, b in [
        (1981, a, 11, 1),
        (1981, a, 5, 1),
        (1981, a, 16, 1),
        (1981, a, 11, 2),
        (1981, a[:22], 5, 1),
        (2003, a[22:], 5, 1),
    ]:
        assert np.array_equal(sites(x, b), sites(a, b))
        q, _ = measure(x, 100, n, b)
        far, _ = measure(x, 150, n, b, 100)
        for h in (1, 3):
            o, c = viable(q, h)
            _, f = viable(far, h)
            need = o & ~c[:, :, :2].any(2)
            across = (need & c[:, :, 2]).sum(0)
            farther = (need * f[:, :, :2].mean(2)).sum(0)
            delta = across - farther
            drop = np.stack(
                [
                    delta[
                        :,
                        (np.arange(delta.shape[1]) > i)
                        | (np.arange(delta.shape[1]) + h <= i),
                    ].sum(1)
                    for i in range(len(x))
                ],
                axis=1,
            )
            print(
                start,
                start + len(x) - 1,
                n,
                b,
                h,
                *np.stack(
                    [
                        across.sum(1),
                        farther.sum(1),
                        drop.min(1),
                        drop.max(1),
                        start + drop.argmin(1),
                    ],
                    axis=1,
                ).flatten(),
            )


def main(root):
    a = read(root)
    continuity(a)
    sensitivity(a)
    print(
        "km/dry years/offset along km | home dry, both along dry, mixed dry (avg), all three dry | coast then inland"
    )
    for k, n, b in [
        (50, 11, 1),
        (100, 11, 1),
        (150, 11, 1),
        (100, 5, 1),
        (100, 16, 1),
        (100, 11, 2),
    ]:
        q, d = measure(a, k, n, b, depth=100)
        f = failures(q)
        print(k, n, b, *[round(x, 2) for x in d], *f.sum(axis=(0, 2)).flatten())
        if k == 100 and n == 11 and b == 1:
            for t in (0, 1):
                z = f[:, t]
                diff = z[:, :, 1] - z[:, :, 2]
                print(
                    "mixed advantage by origin +/0/-",
                    *[int(np.sum(np.sign(diff.sum(1)) == i)) for i in (1, 0, -1)],
                )
                print(
                    "year halves", *z.reshape(21, 2, 22, 4).sum(axis=(0, 2)).flatten()
                )
                print(
                    "worst year by triple",
                    1981 + z[:, :, 1].sum(0).argmax(),
                    z[:, :, 1].sum(0).max(),
                )


if __name__ == "__main__":
    main(Path(sys.argv[1]))
