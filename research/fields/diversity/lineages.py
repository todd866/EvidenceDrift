"""Finite two-region pair genealogies in continuous time. Synthetic inputs only."""

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq

T = 400
BASE = 20000
P, Q = 0.004, 0.001


def generator(p, q, nc, ni):
    # Backward rates. States CC, CI, II. Deficit = coalescence rate.
    return np.array(
        [[-2 * q - 0.5 / nc, 2 * q, 0], [p, -p - q, q], [0, 2 * p, -2 * p - 0.5 / ni]]
    )


def ancestry(p, q, lag):
    return expm(np.array([[-q, q], [p, -p]]) * lag)


def means(g, t=T, base=BASE):
    # Integral of pair survival, then remaining ancestral waiting time.
    aug = np.zeros((4, 4))
    aug[:3, :3] = g
    aug[:3, 3] = 1
    a, b, c, _ = expm(aug * t) @ np.array([base, base, base, 1])
    return np.array([[a, b], [b, c]])


def tune(p, q, ni=2000, t=T, base=BASE):
    def score(n):
        end = means(generator(p, q, n, ni), t, base)
        return end[0, 0] - end[1, 1]

    return brentq(score, 100, 1e7)


def serial(p, q, g, lag, t=T, base=BASE):
    # Total expected branch length. Younger rows, older columns.
    return lag + 2 * ancestry(p, q, lag) @ means(g, t - lag, base)


def show(*numbers):
    return " ".join(f"{n:.6f}" for n in numbers)


def simulate(p, q, nc, ni, start, n=500000):
    # Independent exponential clocks for each lineage and a possible merger.
    rng = np.random.default_rng(3740 + start)
    x = np.full(n, start)
    y = x.copy()
    age = np.zeros(n)
    hits = 0
    while len(x):
        a = rng.exponential(1 / np.where(x == 0, q, p))
        b = rng.exponential(1 / np.where(y == 0, q, p))
        c = np.where(x == y, rng.exponential(2 * np.where(x == 0, nc, ni)), np.inf)
        age += np.minimum(np.minimum(a, b), c)
        hits += int(((age <= 100) & (c < a) & (c < b)).sum())
        live = (age <= 100) & (np.minimum(a, b) < c)
        x = np.where(a < b, 1 - x, x)[live]
        y = np.where(b < a, 1 - y, y)[live]
        age = age[live]
    return hits


def recover(old, dist, lag):
    # Use an older inland reference. Row order is younger C, I.
    same, apart = old[1, 1], old[0, 1]
    if abs(apart - same) < 1e-8:
        raise ValueError("older inland reference uninformative")
    return ((dist[:, 1] - lag) / 2 - same) / (apart - same)


def controls(p, q, nc, g):
    print("first 100 generations, simulated meetings out of 500000 per within pair")
    print(*(simulate(p, q, nc, 2000, i) for i in [0, 1]))
    print(
        "backward rates, Nc, Ni, reciprocal gap, older inland reference denominator, inferred older coast probability given younger C / younger I"
    )
    for a, b, nc1, ni in [
        (p, q, nc, 2000),
        (q, p, 2000, nc),
        (0.002, 0.002, 2000, 4000),
        (0.002, 0.002, 4000, 2000),
        (0.002, 0.002, 2000, 2000),
    ]:
        k = generator(a, b, nc1, ni)
        old = means(k, 200)
        d = serial(a, b, k, 200)
        print(
            show(
                a,
                b,
                nc1,
                ni,
                d[0, 1] - d[1, 0],
                old[0, 1] - old[1, 1],
                *recover(old, d, 200),
            )
        )
    print(
        "older inland reference, lag and amplified probability error for +10 generations in one total path length"
    )
    for lag in (40, 200, 300, 390, 399):
        old = means(g, T - lag)
        print(lag, show(5 / (old[0, 1] - old[1, 1])))


def ratio(paths, lag, within):
    # Only an older inland reference. No older coastal data enter this ratio.
    return (paths[1, 1] - lag - 2 * within) / (paths[0, 1] - paths[1, 1])


def share(a, b):
    if b <= 2 * a:
        raise ValueError("no positive rate fit")
    return a * a / (b - 2 * a)


def bridge(mid, young, elapsed):
    # Both vectors are paths to the very same old inland reference.
    gap = mid[0] - mid[1]
    if abs(gap) < 1e-8:
        raise ValueError("no distinction at intermediate date")
    p = (young[1] - elapsed - mid[1]) / gap
    q = (mid[0] + elapsed - young[0]) / gap
    return p, q, p / (p + q)


def missing(p, q, nc):
    print(
        "old inland only at generation 200. rates, ratio 100, ratio 200, share, 4 transition probabilities [younger I to older C and converse, 100 then 200]"
    )
    for a, b, nc1, ni in [
        (p, q, nc, 2000),
        (q, p, 2000, nc),
        (0.002, 0.002, 2000, 4000),
        (0.002, 0.002, 4000, 2000),
    ]:
        k = generator(a, b, nc1, ni)
        within = means(k, 200)[1, 1]
        z = [ratio(serial(a, b, k, j, t=200 + j), j, within) for j in (100, 200)]
        print(
            show(
                a,
                b,
                *z,
                share(*z),
                *(ancestry(a, b, j)[i, 1 - i] for j in [100, 200] for i in [1, 0]),
            )
        )
    k = generator(p, q, nc, 2000)
    within = means(k, 200)[1, 1]
    paths = [serial(p, q, k, j, t=200 + j) for j in (100, 200)]
    print("sensitivity to error in old inland mean (generations), inferred share")
    for err in [-20, -10, 0, 10, 20]:
        z = [ratio(v, j, within + err) for v, j in zip(paths, (100, 200))]
        print(err, show(share(*z)))
    print(
        "two equal 100-generation intervals, younger rates, ratios, constant estimate, bridge I to C and C to I backward and share"
    )
    for a, b in [(p, q), (q, p), (0.0025, 0.0025), (0.002, 0.0005), (0.008, 0.002)]:
        old = means(k, 200)
        d = 200 + 2 * ancestry(a, b, 100) @ ancestry(p, q, 100) @ old
        x = ratio(paths[0], 100, within)
        y = ratio(d, 200, within)
        print(
            show(a, b, x, y),
            show(share(x, y)) if y > 2 * x else "incompatible",
            show(*bridge(paths[0][:, 1], d[:, 1], 100)),
        )

    mid, young = [d[:, 1] for d in paths]
    print("path lengths to the old inland reference from middle C I then young C I")
    print(show(*mid, *young))
    x, y, _ = bridge(mid, young, 100)
    third = (mid[0] + mid[1]) / 2
    alt = 100 + (1 - 2 * x) * mid[1] + 2 * x * third
    assert 0 < 2 * x < 1 and abs(alt - young[1]) < 1e-8
    print(
        "third group halfway, inland third share and implied inland path",
        show(2 * x, alt),
    )
    print("elapsed generations used, inferred share")
    for lag in (75, 90, 100, 110, 125):
        print(lag, show(*bridge(mid, young, lag)))
    print("fraction swapped in both younger sets, inferred share")
    for f in (0, 0.1, 0.25, 0.4):
        h = np.array([[1 - f, f], [f, 1 - f]])
        print(f, show(*bridge(h @ mid, h @ young, 100)))


def main():
    p, q = P, Q
    nc = tune(p, q)
    g = generator(p, q, nc, 2000)
    missing(p, q, nc)
    controls(p, q, nc, g)
    print("Ne coastal inland", show(nc, 2000))
    print("younger pair means CC CI II")
    for n in (2000, nc, 3414, 4000):
        v = means(generator(p, q, n, 2000))
        print(show(n, v[0, 0], v[0, 1], v[1, 1]))
    print("meeting probability by generations back CC CI II")
    for t in (10, 40, 100, 200, 300, 400):
        print(t, show(*(1 - expm(t * g).sum(1))))
    print(
        "lag, I to C and C to I backward probabilities, younger C older I and younger I older C lengths, difference, old CC minus II means"
    )
    for lag in (1, 10, 40, 100, 200, 300, 399, 400):
        a = means(g, T - lag)
        b = serial(p, q, g, lag)
        u = ancestry(p, q, lag)
        print(
            lag,
            show(
                u[1, 0], u[0, 1], b[0, 1], b[1, 0], b[0, 1] - b[1, 0], a[0, 0] - a[1, 1]
            ),
        )
    print("age lag with largest absolute reciprocal gap")
    print(
        max(
            (round(float(abs(b[0, 1] - b[1, 0])), 6), i)
            for i in range(T + 1)
            for b in [serial(p, q, g, i)]
        )
    )
    b = serial(p, q, g, 200)
    print("symmetric habitat assignment error, reciprocal gap")
    for f in (0, 0.1, 0.25, 0.4, 0.5):
        h = np.array([[1 - f, f], [f, 1 - f]])
        v = h @ b @ h.T
        print(f, show(v[0, 1] - v[1, 0]))
    print(
        "independent local trees required for nominal signal/noise 2 at 100 generations, perfect bins"
    )
    a, b = (1 - expm(100 * g).sum(1))[[0, 2]]
    print(int(np.ceil(4 * (a * (1 - a) + b * (1 - b)) / (a - b) ** 2)))
    print(
        "p q duration ancestral wait tuned Nc, youngest within minus other, reciprocal gap at half lag"
    )
    for p, q in [(0.002, 0.001), (0.004, 0.001), (0.008, 0.002), (0.001, 0.00025)]:
        for t in [200, 400, 800]:
            for base in [10000, 20000, 40000]:
                nc = tune(p, q, t=t, base=base)
                g = generator(p, q, nc, 2000)
                v = means(g, t, base)
                b = serial(p, q, g, t // 2, t, base)
                print(
                    p, q, t, base, show(nc, abs(v[0, 0] - v[1, 1]), b[0, 1] - b[1, 0])
                )


if __name__ == "__main__":
    main()
