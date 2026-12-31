"""Common Binford coordinates, data and distance to modern shore."""

import json
from hashlib import sha256

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree


def unit(v):
    x, y = np.radians(np.asarray(v)[:, :2]).T
    return np.column_stack((np.cos(y) * np.cos(x), np.cos(y) * np.sin(x), np.sin(y)))


def distance(root, points):
    # Densify along unit-sphere chords then reproject, about 1 km maximum spacing.
    segments = []
    for f in json.loads((root / "coast.json").read_text())["features"]:
        g = f["geometry"]
        for line in (
            [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        ):
            u = unit(line)
            segments.append(np.stack([u[:-1], u[1:]], axis=1))
    ends = np.concatenate(segments)
    a, b = ends[:, 0], ends[:, 1]
    n = np.maximum(1, np.ceil(6371 * np.linalg.norm(b - a, axis=1)).astype(int))
    cloud = [a, b]
    for k in np.unique(n[n > 1]):
        v, w = a[n == k], b[n == k]
        cloud.extend(v + (w - v) * j / k for j in range(1, k))
    x = np.concatenate(cloud)
    x /= np.linalg.norm(x, axis=1)[:, None]
    d = cKDTree(x).query(unit(points))[0]
    return 12742 * np.arcsin(d / 2)


def locations(root):
    for f, digest in {
        "data.csv": "856511f78c8cd9c968fac65a5046ec5c6acac4d77a00942277aa87a08b9f6c56",
        "societies.csv": "60872533ec5fd3586bfc46c64033fe32faac1ff82b38aad4fee5cf764d62e35c",
        "coast.json": "6f75ae0e0de157b14946e2255eb1f5486d9a13819032e26d4610852d296788f6",
    }.items():
        assert sha256((root / f).read_bytes()).hexdigest() == digest

    s = pd.read_csv(root / "societies.csv").set_index("ID")
    d = pd.read_csv(root / "data.csv")
    fields = ["B003", "B004", "B005", "B009", "B029", "B031", "B034", "B037"]
    t = (
        d[d.Var_ID.isin(fields)]
        .pivot(index="Soc_ID", columns="Var_ID", values="Value")
        .join(s)
    )
    assert (
        len(t) == 339
        and not t[fields[:-1] + ["Latitude", "Longitude", "region"]].isna().any().any()
    )
    t["km"] = distance(root, t[["Longitude", "Latitude"]])
    return t, d
