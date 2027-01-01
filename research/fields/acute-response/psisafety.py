"""Psychiatry International 7:137, Figs 6 and 7. Counts transcribed from plots."""
from math import erfc, sqrt

# Events and denominators in experimental and comparison arms, respectively.
severe = [(3, 79, 6, 75), (0, 24, 0, 24), (0, 24, 0, 24),
          (0, 30, 0, 29), (0, 26, 0, 26)]
low = [(24, 24, 24, 24), (8, 26, 3, 26)]
high = [(15, 30, 8, 29), (48, 79, 35, 75), (20, 24, 20, 24)]


def pool(label, rows):
    effects, variances, mh = [], [], []
    for a, n, b, m in rows:
        effects.append(a/n - b/m)
        mh.append(n*m/(n+m))
        if a in (0, n) or b in (0, m):
            a, n, b, m = a+.5, n+1, b+.5, m+1
        variances.append(a*(n-a)/n**3 + b*(m-b)/m**3)

    def mean(w):
        return sum(x*y for x, y in zip(effects, w))/sum(w)

    iv = [1/v for v in variances]
    q = sum(w*(x-mean(mh))**2 for x, w in zip(effects, iv))
    tau2 = max(0, (q-len(rows)+1)/(sum(iv)-sum(w*w for w in iv)/sum(iv)))
    weights = [1/(v+tau2) for v in variances]
    rd = mean(weights)
    se = sqrt(1/sum(weights))
    print(label, [round(100*w/sum(weights), 1) for w in weights],
          "Q %.3f RD %.5f [%.5f, %.5f] p %.5f" %
          (q, rd, rd-1.96*se, rd+1.96*se, erfc(abs(rd/se)/sqrt(2))))
    if len(rows) == 3:
        # Modified Hartung-Knapp with variance multiplier floored at one.
        mult = max(1, sum(w*(x-rd)**2 for w, x in zip(weights, effects))/2)
        margin = 4.3026527297*se*sqrt(mult)  # t(2), 97.5th percentile
        print("  modified HK [%.5f, %.5f]" % (rd-margin, rd+margin))
    return rd, weights


pool("6", severe)
pool("6 omit follow-up only", severe[:2]+severe[3:])
pool("6 omit both", severe[:1]+severe[3:])
pool("6 omit both, 1 mg", [(3, 79, 1, 79)]+severe[3:])
pool("7 low", low)
pool("7 high", high)
pool("7 high omit follow-up", high[:2])
pool("7", low+high)
pool("7 omit follow-up only", low+high[:2])
pool("7 omit both", low[1:]+high[:2])
pool("7 omit both, 1 mg", low[1:]+high[:1]+[(48, 79, 30, 79)])
