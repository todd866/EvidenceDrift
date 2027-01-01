from pathlib import Path
from hashlib import sha256
from urllib.request import urlopen
import numpy as np
import pymupdf
from scipy.ndimage import map_coordinates, gaussian_filter
from scipy.optimize import minimize
from scipy.stats import chi2_contingency, fisher_exact

files = [
    (
        5386762,
        "oncotarget-08-20288-g001.jpg",
        "2963fec2bc13d2478b294efb631b5dc41697c5f1d7995808600aa2d45b0d8709",
    ),
    (
        5386762,
        "oncotarget-08-20288-g002.jpg",
        "f894a3dbb20bd6bb19ea351ce92def9bdc0cdc82febab82b2853e53a8675a272",
    ),
    (
        5588169,
        "ol-14-03-2649-g01.jpg",
        "80126e4a9cb111c8167fafcbff1c9c83b2db60de9c64945f9eb8f82a79c62ca5",
    ),
    (
        5588169,
        "ol-14-03-2649-g02.jpg",
        "f1b9859a2bb18082527557f1616817d56f2966b3603210637ca55916387c73a1",
    ),
]


def read(i, n, h):
    b = (
        Path(n).read_bytes()
        if Path(n).exists()
        else urlopen(
            f"https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/{n}", timeout=45
        ).read()
    )
    if sha256(b).hexdigest() != h:
        raise ValueError(n)
    p = pymupdf.Pixmap(b)
    return (
        np.frombuffer(p.samples, np.uint8).reshape(p.height, p.width, 3).astype(float)
    )


def norm(a):
    a = a - a.mean(axis=(-2, -1), keepdims=True)
    return a / (a.std(axis=(-2, -1), keepdims=True) + 1e-12)


def matrix(a, b):
    return (norm(a).reshape(len(a), -1) @ norm(b).reshape(len(b), -1).T) / a[0].size


def summary(m):
    print("min and median diagonal, max off-diagonal, row/column mutual best")
    print(
        np.diag(m).min(),
        np.median(np.diag(m)),
        m[~np.eye(len(m), dtype=bool)].max(),
        sum((m.argmax(1) == np.arange(len(m))) & (m.argmax(0) == np.arange(len(m)))),
    )


def fields(a, b):
    # Top left of each triptych. Omit edges, labels and scale bars.
    for k, ch in enumerate([2, 0, None]):
        sets = []
        for img, blocks, dx, dy in [
            (a, [(84, 17), (368, 17), (84, 357), (368, 357), (86, 698)], 93.7, 106.5),
            (b, [(98, 21), (386, 21), (98, 367), (386, 367), (238, 713)], 95.4, 108.5),
        ]:
            channel = img.mean(2) if ch is None else img[:, :, ch]
            y, x = np.mgrid[6:88, 6:85]
            sets.append(
                np.stack(
                    [
                        map_coordinates(
                            channel,
                            [v + (r + y / 106.5) * dy, u + (k + x / 93.7) * dx],
                            order=1,
                        )
                        for u, v in blocks
                        for r in range(3)
                    ]
                )
            )
        print("channel", k)
        summary(matrix(*sets))


def blots(a, b):
    a, b = a.mean(2), b.mean(2)
    y, x = np.mgrid[-6:7, -69:70]
    target = np.stack([b[cy + y, 138 + x] for cy in [51, 78, 105, 132, 160, 187, 215]])

    def source(p):
        cy, cx, sy, sx, pitch = p
        return map_coordinates(
            a,
            [
                cy + pitch * np.arange(7)[:, None, None] + sy * y[None, :, :],
                np.broadcast_to(cx + sx * x, target.shape),
            ],
            order=1,
        )

    scores = []
    detail = []
    for hold in range(7):

        def loss(p):
            return -np.delete(np.diag(matrix(source(p), target)), hold).mean()

        fit = minimize(
            loss,
            [531, 274, 1.85, 1.85, 50.5],
            bounds=[(526, 536), (268, 280), (1.65, 2.05), (1.75, 1.95), (49, 52)],
            method="L-BFGS-B",
        )
        if not fit.success:
            raise ValueError(fit.message)
        row = source(fit.x)[hold : hold + 1]
        scores.append(matrix(row, target)[0])

        # Remove each lane's broad band profile by high-pass filtering horizontally.
        def hp(v):
            return v - gaussian_filter(v, (0, 0, 4))

        detail.append(matrix(hp(row), hp(target))[0])
    for s in [scores, detail]:
        m = np.array(s)
        print(m.round(3))
        summary(m)


if __name__ == "__main__":
    a, c, b, d = map(lambda z: read(*z), files)
    fields(c, d)
    blots(a, b)
    # Huang Table I. Rows follow category order, columns are NEDD4+ and NEDD4-.
    tables = {
        "age": [[32, 14], [23, 9]],
        "sex": [[38, 17], [17, 6]],
        "hepatitis": [[36, 16], [10, 4], [9, 3]],
        "AFP": [[36, 18], [19, 5]],
        "size": [[35, 9], [20, 14]],
        "cirrhosis": [[31, 12], [24, 11]],
        "number": [[18, 10], [37, 13]],
        "grade": [[11, 11], [19, 7], [25, 5]],
        "stage": [[30, 14], [25, 9]],
        "vascular": [[49, 11], [6, 12]],
        "node": [[42, 10], [13, 13]],
    }
    ps = []
    for name, table in tables.items():
        assert list(np.sum(table, axis=0)) == [55, 23]
        result = chi2_contingency(table, correction=False)
        ps.append((result.pvalue, name, result.expected_freq.min()))
    adjusted = 0
    for j, (p, name, minimum) in enumerate(sorted(ps)):
        adjusted = max(adjusted, min(1, p * (len(ps) - j)))
        print(name, p, adjusted, minimum)
    print("size Fisher", fisher_exact(tables["size"]).pvalue)
