"""Quantify changes of reference and denominator using aggregate tables."""

from fractions import Fraction as F

from cohorts import counts, fisher


def matched_pairs():
    for extra in ("", "E", "EC"):
        old = counts(lambda cell, k=set("I" + extra): bool(k.intersection(cell)))
        added = counts(
            lambda cell, k=set(extra): "N" in cell and not k.intersection(cell)
        )
        yes, no = old
        a, b = added
        yield (
            extra,
            old,
            added,
            F(no + b, sum(old + added)) - F(no, sum(old)),
            fisher(b, a, no, yes),
        )


def reference(definition):
    # True and false positives against an alternative marker, not clinical truth.
    def cells(score, hit):
        return sum(
            counts(
                lambda cell: (
                    bool(set(cell) & set(score))
                    and bool(set(cell) & set(definition)) == hit
                )
            )
        )

    n = sum(counts(lambda s: bool(set(s) & set(definition))))
    neg = sum(counts(lambda s: True)) - n
    return [
        (cells(score, True), n, neg - cells(score, False), neg) for score in ("I", "IN")
    ]


def sweden():
    # Recorded misses as share of non-alerts, and of severe patients.
    return [
        (F(m, negative), F(m, severe))
        for m, negative, severe in ((39, 551, 79), (47, 421, 163))
    ]


def us_rates():
    # Counts weighted to national totals, conditional on full-group prevalence
    # and the Table 3 operating point. Bounds reflect rounding of FPR only.
    for n, severe, fpr in ((4104875, 51075, 50), (430248, 21388, 71)):
        true = 95 * severe
        false = (n - severe) * fpr
        fractions = []
        for step in (-1, 0, 1):
            fp = (2 * fpr + step) * (n - severe)
            fractions.append(F(fp, 2 * true + fp))
        yield F(fpr, 100), F(false, true), fractions


if __name__ == "__main__":
    for name, old, added, rate, p in matched_pairs():
        print("Stavanger", name, old, added, 100 * float(rate), p)
    print("Marker agreement", reference("E"), reference("EC"))
    print("Sweden", sweden())
    for fpr, ratio, fracs in us_rates():
        print("US", fpr, float(ratio), [100 * float(v) for v in fracs])
