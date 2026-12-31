"""Small, reproducible checks for three trauma-activation reports.

These are checks on published aggregates.  They do not identify patients,
reconstruct missing records, or establish that an activation caused an outcome.
"""

from fractions import Fraction


def rounds_count(count, denominator, tenths, scale=1000):
    """Whether count/denominator rounds to tenths of a percent."""
    if denominator <= 0 or count < 0 or count > denominator:
        return False
    return (2 * tenths - 1) * denominator <= 2 * scale * count < (2 * tenths + 1) * denominator


def denominator_candidates(count, tenths, maximum=1000):
    """Integer denominators compatible with a printed percentage."""
    return [n for n in range(max(1, count), maximum + 1) if rounds_count(count, n, tenths)]


def christchurch_surgery_check():
    """Return denominators forced by the Christchurch printed surgery rates."""
    first = denominator_candidates(163, 610, 378)
    second = denominator_candidates(57, 356, 378)
    return {
        "activation_denominators": tuple(first),
        "no_activation_denominators": tuple(second),
        "reported_total": 378,
        "forced_total": first[0] + second[0] if len(first) == 1 and len(second) == 1 else None,
        "recombined_total": 136 + 57,
    }


def madigan_old_npv_possible():
    """Check the old 99.6 percent NPV claim against its 244-person table."""
    urgent = 52
    nonurgent = 244 - urgent
    # The largest possible true-negative count is the whole nonurgent group.
    # Even with no false negatives, 100% is the only compatible rounded NPV.
    return {
        "true_negative_max": nonurgent,
        "printed_npv_tenths": 996,
        "compatible_with_zero_false_negatives": rounds_count(nonurgent, nonurgent, 996),
        "compatible_with_one_false_negative": rounds_count(nonurgent, nonurgent + 1, 996),
    }


def madigan_simplified_candidates():
    """All 2x2 tables matching the simplified 58% PPV and 96% NPV claims."""
    result = []
    for tp in range(53):
        fn = 52 - tp
        for fp in range(193):
            tn = 192 - fp
            if rounds_count(tp, tp + fp, 58, 100) and rounds_count(tn, tn + fn, 96, 100):
                result.append((tp, fp, fn, tn))
    return tuple(result)


def norway_ordering_reversal():
    """Compare two activation criteria whose endpoint rankings reverse."""
    paralysis = (Fraction(8, 10), Fraction(1, 10))
    penetrating = (Fraction(0, 5), Fraction(3, 5))
    # A monotone severity-to-procedure map cannot send the first ordering to
    # the second ordering.  This is an endpoint incompatibility, not a patient
    # outcome comparison.
    return {
        "paralysis_severe": paralysis[0],
        "paralysis_procedure": paralysis[1],
        "penetrating_severe": penetrating[0],
        "penetrating_procedure": penetrating[1],
        "severe_order": paralysis[0] > penetrating[0],
        "procedure_order": paralysis[1] < penetrating[1],
        "reversal": paralysis[0] > penetrating[0] and paralysis[1] < penetrating[1],
    }


if __name__ == "__main__":
    print("Christchurch", christchurch_surgery_check())
    print("Madigan NPV", madigan_old_npv_possible())
    print("Madigan simplified", madigan_simplified_candidates())
    print("Norway", norway_ordering_reversal())


def timing(row, ref=(17, 14, 9, 17)):
    """Two by four Pearson test. Closed form tail for chi-square with three df."""
    from math import erfc, exp, pi, sqrt
    x, y = sum(row), sum(ref)
    stat = sum((a*y-b*x)**2/(x*y*(a+b)) for a,b in zip(row, ref, strict=True))
    return stat, erfc(sqrt(stat/2)) + sqrt(2*stat/pi)*exp(-stat/2)


def surgery():
    return [(a, n, b, m, a*(m-b)/(b*(n-a))) for a,n,b,m in (
        (163,267,57,160), (163,232,57,146), (114+22,232,57,146))]


def opticc():
    """Complete 6 and 3 unexplained assignment-to-table gaps hypothetically."""
    from math import comb
    from cohorts import difference

    def fisher(a, b):
        den = comb(142, a+b)
        weights = [comb(75,k)*comb(67,a+b-k) for k in range(a+b+1)]
        return sum(w for w in weights if w <= weights[a])/den

    return [(i,j,difference(26+i,75,16+j,67)[0],fisher(26+i,16+j))
            for i in range(7) for j in range(4)]
