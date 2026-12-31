"""BodyParts3D 4.0, 99% polygon reduction archive. Supply local ZIP path."""

import hashlib
from itertools import product
import sys
import zipfile

import numpy as np

from compliant import compare, DEPTH

BONES = (
    3200,
    3269,
    3375,
    3272,
    3378,
    3287,
    3392,
    3199,
    3394,
    3265,
    3371,
    3273,
    3379,
    3395,
)
EYES = ((1340, 1368), (1289, 1317))


def meshes(path):
    digest = hashlib.sha256()
    parts = {}
    with zipfile.ZipFile(path) as archive:
        for i in sorted(BONES + sum(EYES, ())):
            data = archive.read(f"isa_BP3D_4.0_obj_99/FJ{i}.obj")
            digest.update(data)
            v, f = [], []
            for line in data.splitlines():
                if line.startswith(b"v "):
                    v.append(line.split()[1:4])
                if line.startswith(b"f "):
                    f.append([int(a.split(b"/")[0]) - 1 for a in line.split()[1:]])
            v = np.array(v, float)
            f = np.array(f)
            assert f.shape[1] == 3 and f.min() >= 0 and f.max() < len(v)
            parts[i] = v[f]
    assert (
        digest.hexdigest()
        == "1c6886b602fcafb416d4f710188cfafd7b935f9aa3c9e936517c97cbe836fd10"
    )
    return parts


def surface(tri, step):
    """First y along each grid ray. Include shared edges, ignore edge-on triangles."""
    lo = np.ceil(tri[:, :, [0, 2]].min(1) / step).astype(int)
    hi = np.floor(tri[:, :, [0, 2]].max(1) / step).astype(int)
    n = hi - lo + 1
    count = n.prod(1)
    idx = np.repeat(np.arange(len(tri)), count)
    local = np.arange(len(idx)) - np.repeat(count.cumsum() - count, count)
    x, z = (lo[idx] + np.stack([local % n[idx, 0], local // n[idx, 0]], 1)).T
    a, b, c = tri.transpose(1, 0, 2)
    dx, dy, dz = a[idx].T
    u, v, w = (b - a)[idx].T
    p, q, r = (c - a)[idx].T
    det = u * r - p * w
    with np.errstate(divide="ignore", invalid="ignore"):
        s = ((x * step - dx) * r - (z * step - dz) * p) / det
        t = ((z * step - dz) * u - (x * step - dx) * w) / det
        keep = (abs(det) > 1e-12) & (s >= -1e-10) & (t >= -1e-10) & (s + t <= 1 + 1e-10)
    pixel, inv = np.unique(np.stack((x[keep], z[keep]), 1), axis=0, return_inverse=True)
    y = np.full(len(pixel), np.inf)
    np.minimum.at(y, inv, dy[keep] + s[keep] * v[keep] + t[keep] * q[keep])
    return pixel[:, 0] * step, y, pixel[:, 1] * step


def eye(parts, pair, sign):
    filtered = []
    for i in pair:
        a = parts[i]
        keep = (a[:, :, 0] * sign > 0).all(1)
        assert (a[~keep, :, 0] * sign < 0).all()
        print(i, "opposite side excluded", sum(~keep))
        filtered.append(a[keep])
    sclera = filtered[-1].reshape(-1, 3)
    xc, _, zc = (sclera.min(0) + sclera.max(0)) / 2
    return xc, zc, np.concatenate(filtered)


def run(parts):
    bone = np.concatenate([parts[i] for i in BONES])
    x, y, z = surface(bone, 0.5)
    results = {}
    for pair, sign in zip(EYES, (-1, 1)):
        xc, zc, tri = eye(parts, pair, sign)
        ex, ey, ez = surface(tri, 0.125)
        apex = tri[:, :, 1].min()
        for u, h, r in product((-8, 0, 8), range(-12, 13, 4), (20, 35, 60)):
            d = (x - xc - u) ** 2 + (z - zc - h) ** 2
            j = d <= r * r
            entry = y[j] - np.sqrt(r * r - d[j])
            de = (ex - xc - u) ** 2 + (ez - zc - h) ** 2
            k = de <= r * r
            contact = (ey[k] - np.sqrt(r * r - de[k])).min()
            sphere = apex + 12 - np.sqrt((r + 12) ** 2 - u * u - h * h)
            for label, centre, dx, dz, offset, e in [
                ("atlas", 25, 1, 2, 0, contact),
                ("fine", 25, 0.5, 0.5, 0, contact),
                ("phase", 25, 1, 2, 0.5, contact),
                ("low", 19, 1, 2, 0, contact),
                ("lower", -25, 1, 2, 0, contact),
                ("sphere", 25, 1, 2, 0, sphere),
            ]:
                select = ((x[j] - offset) % dx == 0) & ((z[j] - offset) % dz == 0)
                gaps = entry[select] - e
                shift = (
                    4
                    * np.clip((21 - abs(x[j][select] - xc)) / 8, 0, 1)
                    * np.clip((10 - abs(z[j][select] - zc - centre)) / 6, 0, 1)
                    * np.clip((27 - (y[j][select] - apex)) / 8, 0, 1)
                )
                for depth in (-4, -2, -1, 0, 1, 2, 4) if label == "atlas" else (0,):
                    v = gaps - depth
                    before, after, f, g, c, b = compare(v, shift, dx * dz, 100, True)
                    down = before - after > 1e-8
                    results.setdefault((label, depth), []).append(
                        np.array(
                            [
                                before > 1e-8,
                                (before > 1e-8) & (after <= 1e-8),
                                down,
                                down & (g > f + 1e-8),
                                (before > 1e-8)
                                & (after <= 1e-8)
                                & (v.min() >= 0)
                                & ((v - shift).min() < 0),
                                before - after,
                                c + 0 * DEPTH,
                                b + 0 * DEPTH,
                            ]
                        )
                    )
    print(
        "model depth D exposed spared reduced reduced+higher spared+flip max_reduction"
    )
    for (label, depth), rows in results.items():
        assert len(rows) == 126
        a = np.array(rows)
        for i, d in enumerate(DEPTH):
            if (label, depth) == ("atlas", 0) or d == 4:
                print(
                    label,
                    depth,
                    d,
                    *a[:, :5, i].sum(0).astype(int),
                    f"{a[:, 5, i].max():.4f}",
                )
    for name in ("atlas", "lower"):
        a = np.array(results[name, 0]).reshape(2, 3, 7, 3, 8, 6)
        print(name, "D=4 counts by height from -12 through 12")
        for col in (1, 2, 3):
            print(*a[:, :, :, :, col, 3].sum((0, 1, 3)).astype(int))
    from compliant import BUDGET

    for radius in (0, 1, 2, 4):
        old = np.array(results["atlas", radius])[:, 6]
        new = np.array(results["atlas", -radius])[:, 7]
        print(
            "spared throughout +/-", radius, *((old < BUDGET) & (BUDGET <= new)).sum(0)
        )


if __name__ == "__main__":
    run(meshes(sys.argv[1]))
