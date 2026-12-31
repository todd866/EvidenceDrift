"""Sensitivity calculations on published aggregates. See MILLING.md for sources."""

from math import sqrt

from scipy.stats import t

# Zink & Lieberman Table 1, per kcal. Plant and meat chews and N s.
FOOD = {
    "raw": (20.1, 12.3, 881.3, 473.0),
    "sliced": (20.9, 9.6, 916.5, 336.1),
    "pounded": (20.2, 12.9, 813.0, 622.0),
    "roasted": (15.4, 10.6, 597.9, 448.5),
}

# Chewing trial Table 4. Mean change and SD for training then control.
SHAPE = {
    "width": (0.12, 0.49, 0.07, 0.49),
    "body L": (-0.04, 1.06, -0.02, 1.05),
    "body R": (0.07, 0.78, 0.06, 0.71),
    "ramus L": (-0.18, 1.20, 0.20, 1.62),
    "ramus R": (-0.25, 0.74, -0.09, 0.72),
    "angle L": (0.16, 0.65, 0.21, 1.13),
    "angle R": (0.14, 0.64, 0.04, 0.73),
}
# Tables 2 and 3. Baseline then six months, training then control.
FORCE = ((931.7, 406.2, 1151.3, 318.9), (877.1, 406.6, 904.5, 339.3))
REST = ((11.87, 2.28, 11.99, 2.26), (11.79, 2.48, 11.84, 2.32))
BITE = ((13.65, 2.32, 13.78, 2.28), (13.43, 2.81, 13.60, 2.49))
N = 29


def meal(plant, meat, p):
    return tuple((1 - p) * FOOD[plant][i] + p * FOOD[meat][i + 1] for i in (0, 2))


def limits(row, tests=1):
    a, s, b, r = row
    v = s**2 / N
    w = r**2 / N
    df = (N - 1) * (v + w) ** 2 / (v**2 + w**2)
    d = a - b
    half = t.ppf(1 - 0.025 / tests, df) * sqrt(v + w)
    return d, d - half, d + half


def change(rows, rho):
    values = []
    for a, s, b, r in rows:
        values.extend([b - a, sqrt(s * s + r * r - 2 * rho * s * r)])
    return limits(values)


def show(*nums):
    return " ".join(f"{n:.3f}" for n in nums)


def main():
    print(
        "plant / meat treatments | meat fraction 1/4, 1/3, 1/2: chews and N s per kcal"
    )
    for a, b in [(k, k) for k in FOOD] + [("pounded", "sliced"), ("sliced", "pounded")]:
        print(a, b, *(show(*meal(a, b, p)) for p in [0.25, 1 / 3, 0.5]))
    low = meal("pounded", "sliced", 0.25)
    high = meal("sliced", "pounded", 0.5)
    print(
        "percent difference half meat vs quarter, crossed",
        show(*(100 * (y / x - 1) for x, y in zip(low, high))),
    )
    print(
        "fraction meat in second meal for equality",
        show(
            *(
                (FOOD["sliced"][i] - v) / (FOOD["sliced"][i] - FOOD["pounded"][i + 1])
                for i, v in zip([0, 2], low)
            )
        ),
    )
    print("CT training minus control, point and 95% limits, then Bonferroni limits")
    for key, row in SHAPE.items():
        print(key, show(*limits(row), *limits(row, 7)[1:]))
    print("force at six months only", show(*limits(FORCE[0][2:] + FORCE[1][2:])))
    print("rho and differences in changes with 95% limits")
    for key, rows in [("force", FORCE), ("rest", REST), ("bite", BITE)]:
        for rho in [0, 0.5, 0.8, 0.95]:
            print(key, rho, show(*change(rows, rho)))
    print(
        "film training, control: change in force, area term, pressure term, remainder"
    )
    for (a, b, u, v), row in zip(
        [(31.9, 38, 29.2, 30.5), (29.5, 29.8, 29.4, 30.3)], FORCE
    ):
        delta = row[2] - row[0]
        area = (b - a) * (u + v) / 2
        pressure = (v - u) * (a + b) / 2
        print(show(delta, area, pressure, delta - area - pressure))


if __name__ == "__main__":
    main()
