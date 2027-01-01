import hashlib
import sys
import pymupdf
import numpy as np
from scipy.optimize import least_squares


def panels(path):
    with open(path, "rb") as f:
        assert (
            hashlib.file_digest(f, "sha256").hexdigest()
            == "72e5f820958906b1d84dc1ba30f53cb39da64b85eb6b2441988f61b43bcf549c"
        )
    with pymupdf.open(path) as doc:
        p = doc[29]
        a = np.array(
            [c[2] for s in p.get_texttrace() if "Zapf" in s["font"] for c in s["chars"]]
        )
        assert len(a) == 29944
        lines = [g["items"] for g in p.get_drawings() if len(g["items"]) == 9980]
        for b, line in zip(
            (a[:9980], a[9981:19961], a[19962:29943]), lines, strict=True
        ):
            curve = np.array([tuple(line[0][1])] + [tuple(i[2]) for i in line])
            j = np.rint(
                (b[:, 0] - b[0, 0]) * 9980 / (curve[-1, 0] - curve[0, 0])
            ).astype(int)
            assert np.all(np.diff(j) > 0) and j[0] == 0 and j[-1] == 9980
            assert np.ptp(b[:, 0] - curve[j, 0]) < 0.006
            x = (20 + np.arange(9981)) * 1e-5
            yield x[j], -b[:, 1], x, -curve[:, 1]


def fit(x, y, k=1):
    def solve(rate):
        e = np.exp(-x[:, None] * rate)
        a = np.column_stack((e, np.ones(len(x))))
        w = np.linalg.lstsq(a, y, rcond=None)[0]
        return a @ w - y, w

    starts = [[100]] if k == 1 else [[20, 200], [60, 400], [5, 100]]
    candidates = []
    for start in starts:
        r = least_squares(lambda r: solve(r)[0], start, bounds=(1, 900), ftol=1e-11)
        assert r.success
        rate = np.sort(r.x)
        res, w = solve(rate)
        if min(w[:-1]) > 0:
            candidates.append((res @ res, rate, w))
    _, rate, w = min(candidates, key=lambda c: c[0])
    return rate, lambda t: np.exp(-t[:, None] * rate) @ w[:-1] + w[-1]


def spread(x, y):
    # Laplace transform of gamma-distributed rates, mean m and shape h.
    def basis(t, m, h):
        return np.exp(-h * np.log1p(t * m / h))

    def solve(params):
        a = np.column_stack((basis(x, *params), np.ones(len(x))))
        w = np.linalg.lstsq(a, y, rcond=None)[0]
        return a @ w - y, w

    r = least_squares(
        lambda p: solve(p)[0], [150, 1], bounds=([1, 0.01], [900, 100]), ftol=1e-11
    )
    assert r.success
    _, w = solve(r.x)
    assert w[0] > 0
    return r.x, lambda t: w[0] * basis(t, *r.x) + w[1]


def main(path):
    for name, (x, raw, t, line) in zip(
        ["majority", "random", "diploid"], panels(path), strict=True
    ):
        y = (raw - raw.mean()) / raw.std()
        print(name, len(x), "printed rate %.2f" % fit(t, line)[0][0])
        print("max_cM single slow fast")
        for cm in [1, 2, 4, 6, 8, 10]:
            m = x <= cm * 0.01 + 1e-10
            print(
                cm,
                "%.2f" % fit(x[m], y[m])[0][0],
                "%.2f %.2f" % tuple(fit(x[m], y[m], 2)[0]) if cm >= 6 else "- -",
            )
        print("omit_cM single_SSE double_SSE gamma_SSE slow fast mean shape")
        block = np.minimum(np.floor(100 * x + 1e-8), 9)
        scores = []
        for i in range(-1, 10):
            m = block != i
            test = ~m if i >= 0 else m
            fits = [fit(x[m], y[m]), fit(x[m], y[m], 2), spread(x[m], y[m])]
            s = [np.sum((y[test] - f(x[test])) ** 2) for _, f in fits]
            print(
                "full" if i < 0 else i,
                *(f"{v:.2f}" for v in [*s, *fits[1][0], *fits[2][0]]),
            )
            scores.append(s)
        print("interior 1-9 cM", *(f"{v:.2f}" for v in np.sum(scores[2:-1], axis=0)))


if __name__ == "__main__":
    main(sys.argv[1])
