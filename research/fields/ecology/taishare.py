"""Possible pooled begging tables from Samuni et al. (2018), doi:10.1038/s42003-018-0142-3."""
from fractions import Fraction as F


def compatible(k, n, pct, tolerance):
    # Half-open band in half percentage points. Default nearest whole percent.
    return (2*pct-tolerance)*n <= 200*k < (2*pct+tolerance)*n


def tables(n, tolerance=1):
    for h in range(1, n):
        b = n-h
        for x in range(h+1):
            if not compatible(x, h, 97, tolerance):
                continue
            for y in range(b+1):
                if compatible(y, b, 70, tolerance) and compatible(x+y, n, 80, tolerance):
                    yield x, h-x, y, b-y  # hunter share/miss, bystander share/miss


def metrics(row):
    x, u, y, v = row
    h, b = x+u, y+v
    return {
        'shares': x+y,
        'hunter fraction before': F(h, h+b),
        'hunter fraction given share': F(x, x+y),
        'hunter fraction given miss': F(u, u+v),
        'share likelihood ratio H/B': F(x*b, y*h),
        'miss likelihood ratio B/H': F(v*h, u*b),
        'cost ratio lower': F(y, x),
        'cost ratio upper': F(v, u),
        'weighted loss saved at 2:1 per observation': F(min(2*h, b)-min(2*x, y)-min(2*u, v), h+b)
    }


if __name__ == '__main__':
    for tol in (1, 2):
        for size in (303, 331):
            rows = list(tables(size, tol))
            print(f'n={size} band=±{tol/2} pp tables={len(rows)}')
            values = list(map(metrics, rows))
            for key in values[0]:
                a = [r[key] for r in values]
                print(f'  {key}: {float(min(a)):.5f} to {float(max(a)):.5f}')
    print('Illustrative alignment of separate descriptive counts')
    print('246/(246+3+54) =', format(246/303, '.5f'))
