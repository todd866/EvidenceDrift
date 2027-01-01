"""Observer saw a begging attempt. Successful transfers detected with probability q."""
from fractions import Fraction as F
from taishare import tables


def rates(row):
    x, u, y, v = row
    return F(x, x+u), F(y, y+v)


def evidence(row, qh, qb):
    h, b = rates(row)
    return (1-b*qb)/(1-h*qh)


def threshold(row, multiplier):
    h, b = rates(row)
    return (multiplier-1)/(multiplier*h-b)


def gain(row, q):
    x, u, y, v = row
    h, b = x+u, y+v
    blind = min(2*h, b)
    informed = min(2*q*x, q*y) + min(2*(h-q*x), b-q*y)
    return (blind-informed)/(h+b)


if __name__ == '__main__':
    for tol in (1, 2):
        rows = [r for n in (303, 331) for r in tables(n, tol)]
        print('band', tol/2, 'pp, pooled possibilities', len(rows))
        for label, fn in [
            ('loss saved at 50%', lambda r: gain(r, F(1,2))),
            ('loss saved at 90%', lambda r: gain(r, F(9,10))),
            ('equal detection for 2x', lambda r: threshold(r, 2)),
            ('equal detection for 5x', lambda r: threshold(r, 5)),
            ('hunter/bystander detection for neutrality', lambda r: rates(r)[1]/rates(r)[0]),
            ('no visible share B/H at 50%', lambda r: evidence(r, F(1,2), F(1,2))),
            ('no visible share B/H at 90%', lambda r: evidence(r, F(9,10), F(9,10))),
            ('no visible share B/H at 60% H, 90% B', lambda r: evidence(r, F(3,5), F(9,10))),
        ]:
            values = list(map(fn, rows))
            print(label, f'{float(min(values)):.5f} to {float(max(values)):.5f}')
