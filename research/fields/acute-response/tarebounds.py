"""Standard library. Pass a local copy of
https://pmc-oa-opendata.s3.amazonaws.com/PMC13044050.1/PMC13044050.1.xml
Figure inputs transcribed from publisher PDF, pp. 9–10, ordered C/B/A.
"""
from collections import Counter
from hashlib import sha256
from math import exp, sqrt
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

xml = Path(sys.argv[1]).read_bytes()
assert __debug__ and sha256(xml).hexdigest() == "e5351bba01b032632665d76819cc5538919952378ec703b57367316c5bc17d4c"
root = ET.fromstring(xml)
rows = [["".join(c.itertext()).strip() for c in r] for r in root.find(".//table").iter("tr")][1:]
rows.sort(key=lambda r: (-int(r[9]), int(r[1]), r[0]))
refs = list(root.iter("ref"))
keys = {(r.findtext(".//surname"), r.findtext(".//year")) for r in refs}
assert len(rows) == 40 and len(refs) == 20
assert not any((r[0].split()[0], r[1]) in keys for r in rows)
assert refs[12].findtext(".//pub-id") == refs[13].findtext(".//pub-id")
for j in (3, 10, 11):
    print(j, Counter(r[j] for r in rows))
print("post-2015", Counter(r[11] for r in rows if int(r[1]) > 2015))
print("arms", [sum(int(r[j]) for r in rows) for j in (4, 5)])
assert Counter((r[8], r[9]) for r in rows) == {("A","1"):11, ("B","2"):16, ("C","3"):13}
# OS (logHR, SE), then PFS SE in units of 0.0001
g=[
(.0953,.1148),(-.1278,.2585),(.2390,.1526),(.4637,.2728),(-.1625,.1768),(4.0611,.1876),(3.4831,.2159),(-.1278,.3103),(4.2449,.0940),(-.3285,.2270),(.0953,.1327),(-.0513,.1863),(0,.1389),
(-.1508,.1349),(3.1672,.4995),(-.3857,.2194),(.6098,.3010),(2.8593,.3880),(-.1863,.2696),(-.2231,.2307),(.4253,.1123),(1.2613,.8758),(.3716,.3932),(4.3748,.0674),(-.1863,.1399),(-.2614,.1509),(-.5108,.0930),(4.2870,.1547),(-.3285,.3234),
(.1484,.2372),(2.3823,.0548),(.7031,.2365),(.1906,.3737),(-.5108,.3727),(4.1348,.1369),(4.1576,.1782),(3.7182,.8442),(-.0834,.1533),(4.2881,.0644),(-.0408,.2680)]
pfs=[2126,1614,3150,3467,2528,2696,2328,4669,3664,2529,510,1658,2081,
3230,1458,5130,1025,7308,2113,2792,4865,1991,3485,2526,1812,3918,1699,5090,2008,
6558,792,841,1239,2846,2695,2271,528,2146,2680,3550]
assert len(g) == len(pfs) == len(rows)
for group, tau2 in [(g[:13],2.9970), (g[13:29],2.9478), (g[29:],3.8960), (g,3.1729)]:
    weights = [1/(se**2+tau2) for _,se in group]
    mu = sum(w*x for w,(x,_) in zip(weights,group))/sum(weights)
    print("HR, CI", [round(exp(mu+j/sqrt(sum(weights))), 3) for j in (0,-1.96,1.96)])

for endpoint, values in [("OS", [round(se*10000) for _,se in g]), ("PFS", pfs)]:
    hits = []
    for r, units in zip(rows, values):
        n = int(r[4])+int(r[5])
        u = 2*units+1  # upper edge for rounding to four decimals, denominator 20000
        required = (4*20000**2 + u*u-1)//(u*u)
        if required > n:
            hits.append((r[0].split()[0], r[1], n, units/10000, required))
    print(endpoint, hits)
    assert len(hits) == 5
