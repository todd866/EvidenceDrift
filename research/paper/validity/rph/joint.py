"""Conditional count bounds for PMC10971025. Margins only, no patient reconstruction.

Rows are (ISS >=16 and composite, ISS only, composite only, neither).
Columns are (both call, observed only, replay only, neither call).
Each feature has a subtable bounded cell by cell by the cohort table.
Unreported relationships between features remain free.
"""

# (ISS numerator in observed yes/no, composite in observed yes/no,
#  ISS in replay yes/no, composite in replay yes/no), Tables 4, 5, 6, 7.
MARGINS = {
    "all": (221, 40, 490, 274, 201, 60, 437, 327),
    "male": (163, 24, 343, 133, 143, 44, 299, 177),
    "gcs": (62, 1, 101, 9, 58, 5, 102, 8),
    "bp": (34, 0, 51, 23, 34, 0, 70, 4),
    "abdomen": (45, 2, 65, 4, 41, 6, 58, 11),
    "spine": (89, 4, 160, 26, 84, 9, 138, 48),
    "limb": (116, 17, 224, 142, 105, 28, 210, 156),
    "head": (35, 17, 76, 30, 31, 21, 61, 45),
    "surgery": (73, 3, 122, 18, 68, 8, 110, 30),
    "icu": (184, 17, 384, 76, 159, 42, 316, 144),
    "death": (24, 2, 29, 9, 23, 3, 29, 9),
}


def restrictions(tables):
    """Yield (left side, lower, upper) for symbolic arrays or integer witnesses."""
    all_cases = tables["all"]
    for name, cells in tables.items():
        severe, composite = cells[0] + cells[1], cells[0] + cells[2]
        observed = [v for r in (severe, composite) for v in (r[0]+r[1], r[2]+r[3])]
        replay = [v for r in (severe, composite) for v in (r[0]+r[2], r[1]+r[3])]
        if name == "high_risk":
            # All high-risk cases are replay positives in this sensitivity analysis.
            yield cells.sum(axis=(0, 1)), 525, 525
            yield cells[:, [1, 3]].sum(axis=(0, 1)), 0, 0
            values, target = observed, (164, 8, 309, 48)
        else:
            values, target = observed + replay, MARGINS[name]
        for v, count in zip(values, target, strict=True):
            yield v, count, count
        if name != "all":
            for row in all_cases - cells:
                for v in row:
                    yield v, 0, 3754
    # Population, observed/replay calls, then the overlap of both reference sets.
    for cols, n in [([0, 1, 2, 3], 3754), ([0, 1], 974), ([0, 2], 983)]:
        yield all_cases[:, cols].sum(axis=(0, 1)), n, n
    shared = all_cases[0]
    for v, n in [(shared[0]+shared[1], 212), (shared[2]+shared[3], 32),
                 (shared[0]+shared[2], 191), (shared[1]+shared[3], 53)]:
        yield v, n, n


def bounds(high_risk):
    """SciPy MILP extrema. Recheck feasible endpoints in integer arithmetic."""
    import numpy as np
    from scipy.optimize import LinearConstraint, milp

    names = list(MARGINS) + (["high_risk"] if high_risk else [])
    size = 16 * len(names)

    def unpack(array):
        return dict(zip(names, array.reshape(len(names), 4, 4, -1), strict=True))

    variables = unpack(np.eye(size, dtype=int))
    matrix, lower, upper = zip(*restrictions(variables))
    objective = variables["all"][:, [1, 2]].sum(axis=(0, 1))
    extrema = []
    for sign in (1, -1):
        fit = milp(sign * objective, integrality=1,
                   constraints=LinearConstraint(matrix, lower, upper),
                   options={"mip_rel_gap": 0.0})
        if not fit.success:
            raise RuntimeError(fit.message)
        counts = np.rint(fit.x).astype(int)
        if (counts < 0).any() or not all(
            a <= int(v.item()) <= b for v, a, b in restrictions(unpack(counts))
        ):
            raise ValueError("integer witness failed")
        extrema.append(int(objective @ counts))
    return tuple(extrema)


if __name__ == "__main__":
    for flag in (False, True):
        print("include high-risk premise", flag, bounds(flag))
