"""Landing access, shared survey lineage and loss of a single stop."""

from pathlib import Path
import sys
import numpy as np
from scipy import ndimage
import rasterio
from hashlib import sha256
from fordata import grid, graph, best

PINS = {
    "sid": "2d3c502442f492fd309ffe08a23142c66ad49929aa4b5dee71ceea851a2e828f",
    "t2022": "1b6eb21626b11adc88b9a9fc2c2be9af8f9061b664eb880fd3931a9a86b53d96",
    "t2025": "f84aeb3826ab2eec0d6e32bbea06e177d3f7fdf7cabf1b7a1a8b3ead75eed4aa",
    "g120": "c03d1780ff33b0e41a6fd2b2e3e94aacf5f9960efaee775cc1434f3d87acf94a",
    "g130": "ecf05478cbe2504f39a3077f46b5c0092db1ecc04bb8fb490ec364d26c6f53fc",
}


def read(root, key, bounds, size, window=None):
    f = root / key
    with f.open("rb") as stream:
        assert sha256_file(stream) == PINS[key]
    with rasterio.open(f) as src:
        assert src.shape == (size, size) and np.allclose(
            src.bounds, bounds, rtol=0, atol=1e-10
        )
        return src.read(1, window=window)


def sha256_file(stream):
    digest = sha256()
    for block in iter(lambda: stream.read(1 << 20), b""):
        digest.update(block)
    return digest.hexdigest()


def failure(d, sizes, minimum):
    """Worst optimal leg cap after one intermediate stop closes, with rerouting."""
    _, cap, _, path = best(d, sizes, minimum)
    worst = cap
    for node in path[1:-1]:
        left = sizes.copy()
        left[node] = 0
        worst = max(worst, best(d, left, minimum)[1])
    return cap, worst


def bank(z, h):
    labels, n = ndimage.label(z > h)
    k = labels[796, 946]
    if not k:
        return None, None
    aru, ford = labels[528, 1320], labels[728, 709]
    ids = [aru, ford] + [i for i in range(1, n + 1) if i not in (aru, ford)]
    return ids.index(k), labels == k


def run(root):
    old = grid(root)
    new = np.hstack(
        [read(root, f"g{x}", (x, -10, x + 10, 0), 2400) for x in (120, 130)]
    )[960:, 2160:4320]
    sid = read(root, "sid", (120, -15, 135, 0), 3600)[960:2400, 2160:]
    print(
        "grid level cells TID17 TID40 other direct best noBank worstOne best500 worstOne500"
    )
    for year, z in [(2022, old), (2025, new)]:
        tid = read(
            root, f"t{year}", (90, -90, 180, 0), 21600, ((960, 2400), (9360, 11520))
        )
        for h in [-53, -54, -70, -80, -90, -100, -120]:
            d, s, _, _ = graph(z, h, 1)
            k, mask = bank(z, h)
            remaining = s.copy()
            counts = [0] * 4
            if k is not None:
                assert k >= 2 and s[k] == mask.sum() and not mask[:, 1440:].any()
                if year == 2022:
                    assert (sid[mask[:, :1440]] == 1).all()
                remaining[k] = 0
                t = tid[mask]
                counts = [
                    len(t),
                    sum(t == 17),
                    sum(t == 40),
                    sum(~np.isin(t, [17, 40])),
                ]
            cap, worst = failure(d, s, 1)
            large, worstlarge = failure(d, s, 500)
            metrics = [d[0, 1], cap, best(d, remaining, 1)[1], worst, large, worstlarge]
            print(year, h, *counts, *(f"{x:.2f}" for x in metrics), flush=True)
            if h in (-70, -80, -90):
                path = best(d, s, 500)[-1]
                labels, n = ndimage.label(z > h)
                ids = [
                    i
                    for i in range(1, n + 1)
                    if i not in (labels[528, 1320], labels[728, 709])
                ]
                print(
                    "# 500-cell legs km",
                    *(f"{d[i, j]:.2f}" for i, j in zip(path, path[1:])),
                )
                for i in path[1:-1]:
                    mask = labels == ids[i - 2]
                    assert mask.sum() == s[i]
                    y, x = (np.argwhere(mask).mean(axis=0) + 0.5) / 240 + [4, 129]
                    left = s.copy()
                    left[i] = 0
                    print(
                        "# stop S E cells capWithout",
                        f"{y:.2f} {x:.2f}",
                        s[i],
                        f"{best(d, left, 500)[1]:.2f}",
                    )


if __name__ == "__main__":
    run(Path(sys.argv[1]))
