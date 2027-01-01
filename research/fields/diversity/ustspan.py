"""Fit bounded histories on a generation grid to Ust'-Ishim Figure S2."""

import sys
import numpy as np
from ustplot import panels


def boxes(r, width):
    starts = np.arange(len(r) - width + 1)
    j = np.arange(len(r))
    return ((j >= starts[:, None]) & (j < starts[:, None] + width)) / width


def segment(r, w):
    a = w * np.exp(-0.002 * r)
    return (a @ r) / a.sum(axis=-1)


def candidates(r, width, target):
    # width 0 searches all single uniform intervals
    if width == 0:
        b = np.concatenate([boxes(r, k) for k in range(1, len(r) + 1)])
        if target:
            # use the entire observed range here, giving one interval more latitude
            v = segment(r, b)
            b = b[(v >= 103.69) & (v <= 118.34)]
        return b
    b = boxes(r, width)
    a = b @ ((r - target) * np.exp(-0.002 * r))
    low, high = np.where((a[:, None] < 0) & (a[None, :] > 0))
    f = a[high] / (a[high] - a[low])
    return np.vstack([b[a == 0], f[:, None] * b[low] + (1 - f[:, None]) * b[high]])


def best(X, y, b):
    # X and y are centred on the training set
    xy = X.T @ y
    xx = X.T @ X
    gain = np.maximum(0, b @ xy) ** 2 / np.sum((b @ xx) * b, axis=1)
    w = b[gain.argmax()]
    scale = (w @ xy) / (w @ xx @ w)
    assert scale > 0
    return scale * w


def evaluate(x, y, r, b):
    design = np.exp(-x[:, None] * r)
    block = np.minimum(np.floor(x * 100 + 1e-8), 9)
    errors = []
    for i in range(-1, 10):
        train = block != i
        X = design - design[train].mean(axis=0)
        z = y - y[train].mean()
        w = best(X[train], z[train], b)
        err = (z - X @ w)[~train if i >= 0 else train]
        errors.append(err @ err)
        if i == -1:
            weights = w / w.sum()
    return weights, [errors[0], sum(errors[2:-1]), errors[1], errors[-1]]


def describe(r, w):
    runs = []
    for v in np.unique(w[w > 0]):
        ids = np.where(w == v)[0]
        for j in np.split(ids, np.where(np.diff(ids) > 1)[0] + 1):
            runs.append((r[j[0]], r[j[-1]], len(j) * v))
    return " ".join(f"{a}-{b}@{f:.3f}" for a, b, f in sorted(runs))


def main(path):

    for name, (x, raw, _, _) in zip(
        ("majority", "random", "diploid"), panels(path), strict=True
    ):
        y = (raw - raw.mean()) / raw.std()
        print(name, "floor width target segment full interior first last rates@weight")
        if name == "diploid":
            d = x[180:-1].reshape(-1, 10).mean(axis=1)
            threshold = curvature(d, raw[180:-1].reshape(-1, 10).mean(axis=1)[None, :])[
                0
            ]
            obs = raw[180:-1].reshape(-1, 10).mean(axis=1)
            X = np.column_stack([np.ones(len(d)), np.exp(-d * 21.8), np.exp(-d * 206)])
            pred = X @ np.linalg.lstsq(X, obs, rcond=None)[0]
            residual = (obs - pred) / pred.std()
            print("curvature %.6f residual SD %.4f" % (threshold, residual.std()))
            print(
                "median gain, weak, curved, both, both+rate, shifted both, shifted both+rate, shuffled both+rate of 2000, max curvature among weak"
            )
            print(
                "single 111 control: %.2f %d %d %d %d %d %d %d %.5f"
                % simulate(np.array([111]), np.ones(1), d, threshold, residual)
            )
        for floor in [10, 30, 50]:
            if floor > 10 and name != "diploid":
                continue
            r = np.arange(floor, 251, 5)
            for width, target in [
                (0, 0),
                (0, 111),
                (1, 104),
                (1, 111),
                (1, 118),
                (5, 111),
                (9, 111),
                (17, 111),
                (25, 111),
            ]:
                b = candidates(r, width, target)
                if not len(b):
                    continue
                w, errors = evaluate(x, y, r, b)
                print(
                    floor,
                    width,
                    target,
                    "%.2f" % segment(r, w),
                    *(f"{e:.2f}" for e in errors),
                    describe(r, w),
                )
                if name == "diploid" and (width, target) in [
                    (0, 111),
                    (1, 111),
                    (5, 111),
                    (17, 111),
                ]:
                    print(
                        "simulation %.2f %d %d %d %d %d %d %d %.5f"
                        % simulate(r, w, d, threshold, residual)
                    )


def gain(x, iterations=40):
    """Achievable two-component improvement. Fit each simulated sample by EM."""
    n = x.shape[1]
    single = 1 / x.mean(axis=1)
    null = n * (np.log(single) - 1)
    best = null.copy()
    for initial, share in [(15.0, 0.03), (55.0, 0.35)]:
        a = np.full(len(x), initial)
        b = np.full(len(x), 180.0)
        p = np.full(len(x), share)
        for _ in range(iterations):
            odds = np.log((1 - p) * b / (p * a))[:, None] + (a - b)[:, None] * x
            z = 1 / (1 + np.exp(np.clip(odds, -500, 500)))
            p = np.clip(z.mean(axis=1), 1e-10, 1 - 1e-10)
            a = np.clip(z.sum(axis=1) / np.maximum((z * x).sum(axis=1), 1e-20), 1, 900)
            b = np.clip(
                (1 - z).sum(axis=1) / np.maximum(((1 - z) * x).sum(axis=1), 1e-20),
                1,
                900,
            )
        ll = np.logaddexp(
            np.log(p * a)[:, None] - a[:, None] * x,
            np.log((1 - p) * b)[:, None] - b[:, None] * x,
        ).sum(axis=1)
        best = np.maximum(best, ll)
    return 2 * (best - null)


def curvature(x, ys):
    # Fixed rates, refitted coefficients, including the intercept.
    Y = ys - ys.mean(axis=1, keepdims=True)

    def explained(r):
        X = np.exp(-x[:, None] * np.array(r))
        X -= X.mean(axis=0)
        return np.sum((Y @ np.linalg.qr(X)[0]) ** 2, axis=1)

    X = np.exp(-x[:, None] * np.arange(1, 401))
    X -= X.mean(axis=0)
    proj = Y @ (X / np.linalg.norm(X, axis=0))
    single = np.maximum(0, proj.max(axis=1)) ** 2
    pair = np.exp(-x[:, None] * np.array([21.8, 206]))
    pair -= pair.mean(axis=0)
    pos = (Y @ np.linalg.pinv(pair).T > 0).all(axis=1)
    return np.where(pos, (explained([21.8, 206]) - single) / np.sum(Y**2, axis=1), 0)


def spans(lengths, d):
    # Only excesses above the cutoff contribute at distances >= cutoff.
    a = np.sort(lengths)
    tail = np.r_[np.cumsum(a[::-1])[::-1], 0]
    idx = np.searchsorted(a, d)
    return tail[idx] - (len(a) - idx) * d


def simulate(r, w, d, threshold, residual, n=125, reps=2000):
    rng = np.random.default_rng(20270101)
    p = w * r * np.exp(-0.002 * r)
    rates = rng.choice(r, size=(reps, n), p=p / p.sum())
    lengths = rng.exponential(size=(reps, n)) / rates
    g = np.concatenate([gain(v) for v in np.array_split(lengths, 10)])
    curves = np.array([spans(row, d - 0.002) for row in lengths])
    c = curvature(d, curves)
    weak = g <= 1.63
    strong = c >= threshold
    match = (1 / lengths.mean(axis=1) >= 103.69) & (1 / lengths.mean(axis=1) <= 118.34)
    curves /= curves.std(axis=1, keepdims=True)
    shift = rng.integers(len(d), size=(reps, 1))
    shifted = residual[(shift + np.arange(len(d))) % len(d)]
    shuffled = rng.permuted(shifted, axis=1)
    moved = curvature(d, curves + shifted) >= threshold
    iid = curvature(d, curves + shuffled) >= threshold
    return (
        np.median(g),
        weak.sum(),
        strong.sum(),
        (strong & weak).sum(),
        (strong & weak & match).sum(),
        (moved & weak).sum(),
        (moved & weak & match).sum(),
        (iid & weak & match).sum(),
        np.max(c[weak]),
    )


if __name__ == "__main__":
    main(sys.argv[1])
