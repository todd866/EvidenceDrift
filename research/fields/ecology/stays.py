"""Blombos M3. Douze et al. 2015, Table 1 and S1, CC BY 4.0."""

from fractions import Fraction as F

# large, small, cores among large, retouched blanks among large
DATA = {
    "CH": (55, 162, 0, 3),
    "CH/CI": (88, 408, 0, 1),
    "CIA": (312, 485, 8, 5),
    "CIB": (1584, 8445, 12, 34),
    "CIBh2": (1154, 4481, 12, 30),
    "CJ": (63, 171, 7, 3),
    "CK/CL": (25, 37, 1, 0),
    "CM": (12, 20, 1, 2),
    "CN/CO": (62, 138, 7, 0),
    "CP": (26, 88, 0, 0),
    "CPA": (23, 49, 2, 1),
}
CI = ("CIA", "CIB", "CIBh2")


def pool(keys):
    return tuple(map(sum, zip(*(DATA[k] for k in keys))))


def rates(row):
    l, s, c, r = row
    return F(s, l), F(c, l), F(r, l)


def fit(x, y, z):
    # Fit the small/large ratio at z by interpolating between x and y.
    a, b, c = map(lambda k: rates(DATA[k]), (x, y, z))
    w = (c[0] - a[0]) / (b[0] - a[0])
    return w, tuple(DATA[z][0] * ((1 - w) * p + w * q) for p, q in zip(a, b))


def report():
    print("layer large small cores retouched | small/large cores/100 retouched/100")
    for name, row in list(DATA.items()) + [
        ("three", pool(CI)),
        ("rest", pool(set(DATA) - set(CI))),
    ]:
        s, c, r = rates(row)
        print(name, *row, "|", *(f"{float(i):.3f}" for i in [s, 100 * c, 100 * r]))
    print("boundary, omitted, focal/rest rate ratios in same order")
    for boundary in ["rest", "drop", "include"]:
        others = set(DATA) - set(CI)
        focal = set(CI)
        if boundary != "rest":
            others.remove("CH/CI")
        if boundary == "include":
            focal.add("CH/CI")
        for omit in ["none", *DATA]:
            print(
                boundary,
                omit,
                *(
                    f"{float(x / y):.3f}"
                    for x, y in zip(
                        rates(pool(focal - {omit})), rates(pool(others - {omit}))
                    )
                ),
            )
    w, pred = fit(*CI)
    print(
        "CIB weight, predicted CIBh2 small cores retouched",
        *(f"{float(i):.3f}" for i in [w, *pred]),
    )
    for j in [1, 2]:
        low, high = sorted((rates(DATA[k])[j] for k in CI[:2]))
        print(
            "CIBh2 range from any endpoint mixture",
            j,
            *(f"{float(i * 1154):.3f}" for i in (low, high)),
        )


if __name__ == "__main__":
    report()
