"""Check whether three rounded pairwise estimates can be one additive contrast."""
from fractions import Fraction as F


def residual(high_control, low_control, high_low, steps):
    """Exact signed interval, closed conservatively at rounding ties."""
    if len(steps) != 3 or any(F(s) <= 0 for s in steps):
        raise ValueError('Need three positive reporting increments')
    centre = F(high_control) - F(low_control) - F(high_low)
    radius = sum(map(F, steps))/2
    return centre-radius, centre+radius


if __name__ == '__main__':
    steps = ['.01']*3
    # PMID 34657638, Results, week 8 MADRS changes.
    observed = ('-4.32', '-3.11', '-1.03')
    bounds = residual(*observed, steps)
    assert bounds == (F('-0.195'), F('-0.165'))
    lo, hi = residual('-4.32', '-3.11', '-1.20', steps)
    assert lo <= 0 <= hi
    # Constructive illustration only. Study A has both doses, B only high.
    # Equal precision in the high-control analysis gives equal weights.
    low_a, high_a, high_b = map(F, ('-3.11', '-4.14', '-4.50'))
    assert ((high_a+high_b)/2, low_a, high_a-low_a) == tuple(map(F, observed))
    print('signed residual interval', *map(float, bounds))
