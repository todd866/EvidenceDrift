"""Two explicit distributions on the same conditional set, for sensitivity only."""

from collections import Counter
from itertools import product
from math import comb, fsum, log2, prod

from .profile_code import shifts, signature
from .profile_data import stroke


def mass(arm):
    # Exact integer counts of assignments with these cell totals.
    return {
        s: prod(comb(n, y + (-1) ** i.bit_count() * s) for i, (n, y) in enumerate(arm))
        for s in shifts(arm)
    }


def weigh(table, assignments):
    a, b = map(mass, table)
    total = sum(a.values()) * sum(b.values()) if assignments else len(a) * len(b)
    # Strings of signs grouped before conversion to float. The weights
    # normalise separately by arm, so only count-vector products matter.
    weights = Counter()
    for u, v in product(a, b):
        vec = signature(table, u, v)
        weights[vec] += a[u] * b[v] / total if assignments else 1 / total
    if abs(fsum(weights.values()) - 1) > 1e-10:
        raise ArithmeticError("normalisation")
    truth = signature(table, 0, 0)
    entropy = -fsum(p * log2(p) for p in weights.values() if p)
    errors = uncertain = 0
    expected = []
    for j, d in enumerate(truth):
        probs = {
            s: fsum(p for v, p in weights.items() if v[j] == s) for s in (-1, 0, 1)
        }
        best = max(probs.values())
        preferred = [s for s, v in probs.items() if best - v < 1e-12]
        if len(preferred) > 1:
            uncertain += 1
        elif d not in preferred:
            errors += 1
        expected.append(1 - best)
    return {
        "entropy": round(entropy, 4),
        "truth_weight": round(weights[truth], 6),
        "model_expected_errors": round(fsum(expected), 3),
        "wrong": errors,
        "tied_modes": uncertain,
    }


if __name__ == "__main__":
    for d in (3, 5):
        for j, tab in enumerate(stroke(d)):
            for a in (False, True):
                print(d, j, a, weigh(tab, a))
