"""Cross Appleby scale with Yonkers denominator in Brown 2021, analyses 1.3 and 7.3."""
from math import erfc, sqrt

# active mean, SD, n, placebo mean, SD, n
A = {'HAM-D': (7.19, 6.67, 43, 7.96, 6.01, 44),
     'EPDS': (9.06, 6.83, 43, 14.27, 12.48, 44)}
B = (6.28, 4.52, 18, 8.65, 5.67, 17)
W = (12.1, 6.36, 30, 13.1, 8.41, 29)
Y = {'baseline': (8.6, 7.5, 35, 13.3, 7.7, 35),
     'final': (8.6, 7.5, 17, 13.3, 7.7, 14), 'omit': None}


def effect(row):
    a, s, n, b, t, m = row
    df = n + m - 2
    pooled = sqrt(((n-1)*s*s + (m-1)*t*t) / df)
    g = (a-b) / pooled * (1 - 3/(4*df-1))
    return g, 1/n + 1/m + g*g/(2*(n+m-3.94))


def pool(rows):
    studies = [effect(r) for r in rows if r is not None]
    w = [1/v for _, v in studies]
    fixed = sum(x/v for x, v in studies) / sum(w)
    q = sum((x-fixed)**2/v for x, v in studies)
    c = sum(w) - sum(x*x for x in w)/sum(w)
    tau2 = max(0, (q-len(w)+1)/c)
    precision = sum(1/(v+tau2) for _, v in studies)
    g = sum(x/(v+tau2) for x, v in studies)/precision
    se = 1/sqrt(precision)
    return g, g-1.96*se, g+1.96*se, erfc(abs(g)/se/sqrt(2)), q, tau2


if __name__ == '__main__':
    for scale, a in A.items():
        for status, y in Y.items():
            out = pool([a, B, W, y])
            print(scale, status, *(round(x, 5) for x in out))
    print('8.1', pool([B, W, Y['baseline']]))
    print('8.1 final', pool([B, W, Y['final']]))

    # Check all three published plots to their printed precision.
    runs = [
        (71, [A['HAM-D'], B, W, Y['baseline']], (-.30, -.55, -.05, 2.93)),
        (84, [A['EPDS'], B, W], (-.37, -.67, -.08, 1.31)),
        (85, [B, W, Y['baseline']], (-.40, -.71, -.09, 1.82)),
    ]
    import sys
    import re
    from pathlib import Path
    pages = Path(sys.argv[1]).read_text().split('\f') if len(sys.argv) > 1 else None
    for page, rows, expected in runs:
        g, lo, hi, _, q, _ = pool(rows)
        assert tuple(round(x, 2) for x in (g, lo, hi, q)) == expected
        if pages:
            block = pages[page-1].split('Study or Subgroup', 1)[1].split('Total (95%', 1)[0]
            extracted = []
            for line in block.splitlines():
                if re.match(r'\s*(Appleby|Bloch|Wisner|Yonkers) ', line):
                    data = re.sub(r'^\s*\w+ \d{4}\s*(?:\(\d\))?', '', line).split()
                    extracted.append(tuple(map(float, data[:6])))
            assert extracted == rows, (page, extracted)
    print('Verified 3 pooled estimates, intervals and Q values', 'plus PDF rows' if pages else '')
