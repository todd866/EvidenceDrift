"""Replay Supplementary Figure S2 from transcribed log odds and standard errors."""
from hashlib import sha256
from math import erfc, exp, sqrt
from urllib.request import urlopen
import sys

if '--source' in sys.argv:
    url = 'https://pmc-oa-opendata.s3.amazonaws.com/PMC13603272.1/behavsci-16-01498-s001.zip'
    assert sha256(urlopen(url, timeout=45).read()).hexdigest() == (
        '4a0d48572c1a9c1e3432b8fd675f514eedb575c75f9691f29907d29371d48d5f')

# Debenham 2021, use then intentions. Two-row DerSimonian-Laird calculation.
a, b = -.478, -.275
s, t = .162, .120
q = (a-b)**2 / (s*s + t*t)
tau2 = max(0., ((a-b)**2 - s*s - t*t)/2)
w = (t*t + tau2) / (s*s + t*t + 2*tau2)
mean = w*a + (1-w)*b
print('Q, tau squared, use weight', q, tau2, w)
assert round(q, 2) == 1.01 and round(w*100, 1) == 35.6


def result(m, se):
    return [round(exp(m+k*se), 2) for k in (0, -1.96, 1.96)] + [
        round(abs(m)/se, 2), round(erfc(abs(m)/se/sqrt(2)), 6)]


print('OR, lower, upper, absolute Z, two-sided p')
print('use', result(a, s))
print('intentions', result(b, t))
# Keep published weights and heterogeneity fixed, vary sampling covariance only.
for rho in (0, .25, .5, .75, 1):
    var = w*w*(s*s+tau2) + (1-w)**2*(t*t+tau2) + 2*rho*w*(1-w)*s*t
    out = result(mean, sqrt(var))
    print(rho, out)
    if rho == 0:
        assert out[:4] == [.71, .58, .85, 3.57]
    assert out[2] < 1
