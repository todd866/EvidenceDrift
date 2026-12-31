"""Aggregate sums from Appendix 2 (2009) joined to Table 1 (2015).
Units are tenths of a per mil. No identifying rows.
"""

from math import sqrt

# N, E, EE for all. Then n, E, C, N15, EE, CC, NN, EC, EN for complete pairs.
TOTAL = (
    38,
    -4192,
    467350,
    25,
    -2809,
    -4088,
    2703,
    319123,
    676312,
    303157,
    462597,
    -299767,
)
HIGH = (
    14,
    -1588,
    182562,
    11,
    -1282,
    -1851,
    1131,
    151228,
    315817,
    122501,
    217813,
    -129230,
)
LOW = tuple(x - y for x, y in zip(TOTAL, HIGH))


def summary(s):
    n, e, ee, k, x, y, z, xx, yy, zz, xy, xz = s
    return [(n, e, ee), (k, x, xx), (k, y, yy), (k, z, zz)]


def contrast(a, b):
    def parts(v):
        n, x, xx = v
        return x / n / 10, (xx - x * x / n) / (100 * n * (n - 1))

    u, v = parts(a)
    w, z = parts(b)
    return u, w, u - w, sqrt(v + z)


def centered(s):
    n, x, y, z, xx, yy, zz, xy, xz = s[3:]
    return (
        xx - x * x / n,
        yy - y * y / n,
        zz - z * z / n,
        xy - x * y / n,
        xz - x * z / n,
    )


def associations(m):
    a, b, c, d, e = m
    return d / sqrt(a * b), e / sqrt(a * c)


def report():
    print("above, within, difference, descriptive standard error (per mil)")
    for label, a, b in zip(
        ["enamel", "enamel paired", "bone carbon", "bone nitrogen"],
        summary(HIGH),
        summary(LOW),
    ):
        print(label, a[0], b[0], *(f"{v:.3f}" for v in contrast(a, b)))
    print("enamel correlation with collagen carbon, nitrogen")
    for label, m in [
        ("pooled", centered(TOTAL)),
        ("above", centered(HIGH)),
        ("within", centered(LOW)),
        (
            "group means removed",
            tuple(x + y for x, y in zip(centered(HIGH), centered(LOW))),
        ),
    ]:
        print(label, *(f"{v:.3f}" for v in associations(m)))
    for i in [3, 4]:
        print(
            "cross product retained after centering (%)",
            round(100 * (centered(HIGH)[i] + centered(LOW)[i]) / centered(TOTAL)[i], 1),
        )


if __name__ == "__main__":
    report()
