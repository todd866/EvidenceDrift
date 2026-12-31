"""Reconstruct grouped first events from Figure 2. No individual data."""
from itertools import product

# Pre-visit risks and manual y readings from the full-resolution PMC image.
# Axis 1 at y=192, zero at y=992. Last point uses centre of censor cross.
series = [
    ([69,33,12,5,3], [598,849,932,957,980]),
    ([73,42,31,19,13], [521,622,765,837,944]),
    ([69,52,28,12,5], [354,637,840,929,961]),
    ([73,51,39,33,25], [422,534,604,699,777]),
]

def fit(risk, pixels, tol):
    paths = [(1., (), 0.)]
    for n, after, y, dt in zip(risk, risk[1:]+[0], pixels, [2,2,4,4,12]):
        paths = [(s2, ds+(d,), area+dt*s)
                 for s, ds, area in paths for d in range(n-after+1)
                 if abs(992-800*(s2:=s*(n-d)/n)-y)<=tol]
    return paths

def logrank(a,b,da,db):
    diff = var = 0.
    for x,y,i,j in zip(a,b,da,db):
        n,d = x+y,i+j
        diff += i-d*x/n
        var += x*y*d*(n-d)/(n*n*(n-1))
    return diff**2/var

if __name__ == "__main__":
    for tol in (3, 5, 8, 10, 12):
        fits = [fit(*row, tol) for row in series]
        print("pixel tolerance", tol, "path counts", list(map(len, fits)))
        for i, target in [(0, 10.21), (2, 11.08)]:
            a, b = series[i][0], series[i+1][0]
            matches = []
            for left, right in product(fits[i], fits[i+1]):
                chi = logrank(a, b, left[1], right[1])
                if round(chi, 2) == target:
                    matches.append((left, right, chi))
            print("logrank",target,"matching pairs",len(matches))
            if tol == 8:
                assert len(matches) == 1
                left, right, chi = matches[0]
                print("reconstructed",chi)
                for j, (s, events, area) in enumerate((left, right), start=i):
                    n = series[j][0][0]
                    pct = round(100*sum(events)/n, 1)
                    print(events, sum(events), n, pct, "KM %",100*(1-s),"RMST",area)
                    assert pct == [97.1,90.4,91.3,71.2][j]
                    current = [57,58,47,42][j]
                    observed = [64,67,64,67][j]
                    print("prior event but negative at final visit, lower bound",
                          max(0, sum(events)-current-(n-observed)))
