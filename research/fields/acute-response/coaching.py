"""PMC10964774 Figure 3. Study order within each positive time panel.
Each arm gives N, mean, SD. Estimates favour coaching when positive.
"""
from math import sqrt, log, lgamma, exp

rows = {
 3: [(39,-.54,3.29,39,-.76,4.3),(40,43.15,2.59,40,.30,3.40),
     (48,2.60,12.5,55,.30,12.5),(37,1.13,3.03,17,1.50,6.20),
     (65,.50,8.23,68,-.74,8.34),(158,.81,4.76,161,-.08,5.96),
     (193,.68,5.3241,187,1.06,5.2841),(187,1.63,4.4987,188,.32,5.2426)],
 6: [(289,.20,2.8,288,.40,2.90),(38,.11,.41,40,.00,.59),
     (183,.80,4.84,164,.60,5.9),(40,50.45,2.82,40,.12,3.34),
     (31,1.58,6.30,31,-.42,7.10),(65,2.46,8.49,68,-1.61,8.93),
     (38,1.,7.8088,43,-2.,7.2874),(190,1.51,5.3176,186,.67,5.2589)],
 12: [(35,1.,7.749,36,-4.,7.0113),(38,1.,7.8088,43,-2.,7.2874),
      (35,1.,7.749,36,-4.,7.0113),(158,.19,5.13,161,-.33,5.85)]
}

def effect(n, x, s, m, y, t):
    df = n + m - 2
    d = (x-y) / sqrt(((n-1)*s*s + (m-1)*t*t)/df)
    j = exp(lgamma(df/2) - log(df/2)/2 - lgamma((df-1)/2))
    return d, 1/n + 1/m + d*d*(j*j - (df-2)/df)


def pool(block):
    pairs = [effect(*row) for row in block]
    w = [1/v for d,v in pairs]
    fixed = sum(d/v for d,v in pairs)/sum(w)
    q = sum((d-fixed)**2/v for d,v in pairs)
    tau2 = max(0, (q-len(block)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    total = sum(1/(v+tau2) for d,v in pairs)
    mean = sum(d/(v+tau2) for d,v in pairs)/total
    half = 1.95996398454/sqrt(total)
    return mean, mean-half, mean+half, tau2

if __name__ == "__main__":
    targets = {3:(.67,.13,1.20,.5144), 6:(.72,.20,1.25,.4858),
               12:(.41,.09,.74,.0679)}
    assert rows[12][0] == rows[12][2]
    assert rows[12][1] == rows[6][6]
    for month, block in rows.items():
        result = pool(block)
        assert tuple(round(x, 4 if i == 3 else 2)
                     for i,x in enumerate(result)) == targets[month]
        print(month, "months. Omitted rows (1-based), d, lower, upper, tau²")
        for omit in [(), *((i,) for i in range(1,len(block)+1)),
                     *([(1,2)] if month == 12 else [])]:
            subset = [r for i,r in enumerate(block,1) if i not in omit]
            print(omit, *(round(x,6) for x in pool(subset)))
