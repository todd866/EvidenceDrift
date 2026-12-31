"""Which claims survive the reduction of a clinical decision to one bit?

PMC10074221 Tables 2 and 3 and Supplement 1 eTables 2 and 3.
Quantities from a single selected cohort are descriptive. See discretion.md.
"""
from fractions import Fraction as F
from math import erfc, exp, log, sqrt
from statistics import NormalDist

from routing import Split, best_expected

# Rows are severe and other routed high, then severe and other routed low.
HIGH = Split(51, 219-51, 9, 217-9)
LOW = Split(0, 34, 0, 127)
MODEL, CLINICIAN, RECODED = 415, 191, 348
EXTRA = HIGH.size - MODEL
BOTH = CLINICIAN - EXTRA


def extra_tables():
    """Enumerate all splits of the higher recommendations by additional judgement.

    Clinician positives in the model group can be any BOTH of the MODEL cases.
    No individual scores or destinations are generated.
    """
    for yes in range(min(EXTRA, HIGH.yes)+1):
        for miss in range(min(EXTRA-yes, HIGH.missed)+1):
            for other in range(min(EXTRA-yes-miss, HIGH.other)+1):
                rest = EXTRA-yes-miss-other
                if rest <= HIGH.rest:
                    j = Split(yes, other, miss, rest)
                    yield j, HIGH.minus(j)


def flips(n, first, second):
    """Min/max discordances between two binary recordings with known totals."""
    if not 0 <= min(first, second) <= max(first, second) <= n:
        raise ValueError("impossible margins")
    return abs(first-second), min(first+second, 2*n-first-second)


def app():
    slots = HIGH.volume + LOW.volume
    k = sorted({j.severe for j, _ in extra_tables()})
    return {
        "clinician_only": EXTRA, "overlap": BOTH, "k": (min(k), max(k)),
        "observed": (HIGH.yes+LOW.yes, slots),
        "all_advice": (HIGH.severe, HIGH.size),
        "higher_added_removed": (HIGH.size-HIGH.volume, LOW.volume),
        "best_binary_at_actual_volume": float(best_expected([HIGH.cell(), LOW.cell()], slots)),
        "thinned_at_model_volume": float(F(MODEL*HIGH.severe, HIGH.size)),
        "binary_switch_at_k": min(x for x in k if MODEL*HIGH.severe > HIGH.size*(HIGH.severe-x)),
        "recoding_count_envelope": flips(HIGH.size+LOW.size, MODEL, RECODED),
    }


# After follows before. Last row uses the national total less Utrecht.
PRINTED_BRABANT = (6204, 25325, 6175, 25311)
RATES = {
    "pooled under": (370, 1163, 267, 995),
    "pooled over": (8202, 39264, 8039, 39316),
    "Utrecht under": (163, 488, 109, 432),
    "Utrecht over": (1998, 14407, 1864, 14410),
    "Brabant under": (207, 675, 158, 563),
    "Brabant over derived": (6204, 39264-14407, 6175, 39316-14410),
}


def scales(a, n, b, m):
    """Unadjusted independent-binomial checks, not a reconstruction of model code."""
    p, q = a/n, b/m
    delta = q-p
    sd = sqrt(p*(1-p)/n + q*(1-q)/m)
    z = NormalDist().inv_cdf(.975)

    def report(x, se):
        return (exp(x), exp(x-z*se), exp(x+z*se), erfc(abs(x/se)/sqrt(2)))

    return {
        "risk_difference": delta,
        "rr": report(log(q/p), sqrt(1/a-1/n+1/b-1/m)),
        "exp_difference": report(delta, sd),
    }


def precision(n, dimensions, half=.05, simultaneous=False):
    """Local normal approximation at p=.5 in both arms, even allocations.

    Equal-sized cells provide the largest possible minimum cell size.
    Allow fractional sizes for the illustrative width, round required cell
    size upward to an even integer. Large widths flag failure of this approximation.
    """
    from math import ceil
    if n <= 0 or dimensions < 0 or not 0 < half < 1:
        raise ValueError("invalid design")
    cells = 2**dimensions
    z = NormalDist().inv_cdf(1-.025/(cells if simultaneous else 1))
    return n/cells, z*sqrt(cells/n), cells*2*ceil((z/half)**2/2)


if __name__ == "__main__":
    print(app())
    for label, row in [*RATES.items(), ("Brabant as printed", PRINTED_BRABANT)]:
        r = scales(*row)
        print(label, *[tuple(round(x,5) for x in r[k]) for k in ("rr","exp_difference")])
    for d in (0,1,2,3,4,6,8):
        print(d, *[precision(1131,d,simultaneous=b) for b in (False,True)])
