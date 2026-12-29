"""PMC6946283 Table 2. CC versus TT for rs895819, stratified as in Figure 3."""

from math import erfc, exp, log, sqrt

from .inverse_variance import pool

# (TT, CT, CC) in cases then controls. Table 2 order.
GENOTYPES = (
    ((108, 85, 11), (97, 86, 26)),
    ((371, 322, 45), (330, 240, 40)),
    ((554, 361, 80), (526, 363, 78)),
    ((101, 45, 2), (83, 53, 11)),
)


def effects():
    for (b, _, a), (d, _, c) in GENOTYPES:
        yield log(a * d / (b * c)), 1 / a + 1 / b + 1 / c + 1 / d


def summary(rows):
    from scipy.stats import chi2

    fit = pool(rows)
    return {
        "odds": exp(fit["estimate"]),
        "lo": exp(fit["lo"]),
        "hi": exp(fit["hi"]),
        "p": fit["p"],
        "Q": fit["Q"],
        "I2": fit["I2"],
        "heterogeneity_p": chi2.sf(fit["Q"], len(rows) - 1),
    }


def single(row):
    x, v = row
    return {
        "odds": exp(x),
        "lo": exp(x - 1.96 * sqrt(v)),
        "hi": exp(x + 1.96 * sqrt(v)),
        "p": erfc(abs(x) / sqrt(2 * v)),
    }


def report():
    rows = list(effects())
    return {"italy": single(rows[3])} | {
        name: summary([rows[i] for i in indexes])
        for name, indexes in {
            "asian": [0, 1, 2],
            "all": [0, 1, 2, 3],
            "china": [1, 2],
            "population_controls": [0, 3],
        }.items()
    }


if __name__ == "__main__":
    print(report())
