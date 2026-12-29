"""Diagnostic recombination of published log-Wald intervals, not a survival fit."""

from math import erfc, log, sqrt
from statistics import NormalDist


def diagnostic(centre, lo, hi):
    if not (centre > 0 and 0 < lo < hi):
        raise ValueError("expected positive ratio and ordered limits")
    se = log(hi / lo) / (2 * NormalDist().inv_cdf(0.975))
    return centre * sqrt(hi / lo), erfc(abs(log(centre) / se) / sqrt(2))


if __name__ == "__main__":
    for x in (0.728, 0.674):
        for limits in ((0.502, 1.056), (0.476, 0.955)):
            print(x, limits, *diagnostic(x, *limits))
