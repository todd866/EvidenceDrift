"""CFAS Fig 4 and supplement. Manual forest transcriptions, see horizon.md."""
from math import exp, log, sqrt
import json
from urllib.request import urlopen
from xml.etree import ElementTree as ET
from scipy.stats import t
from fertility import fetch
from cfas import effect
from cfas import pool
LIVE = ((121,306,92,285),(50,118,47,118),(57,495,41,464),(244,952,162,476),
        (67,186,62,219),(242,448,195,454),(72,237,69,234),(83,285,82,291))
def replace_ho(events):
    return LIVE[:3]+((events,952,162,476),)+LIVE[4:]

LOSS = ((21,306,26,285),(25,165,28,165),(10,102,14,103),(18,118,23,118),
        (37,495,34,464),(51,952,36,476),(8,60,6,60),(12,186,17,219),
        (37,448,55,454),(28,237,26,234),(65,285,59,291))
PE = ((7,306,4,285),(8,448,4,454))
NEW_LIVE = (1117,2185,1097,2191)
NEW_PE = (38,2185,61,2191)


def mkh(rows):
    # Same tau squared, modified Knapp-Hartung floor at one.
    b,_,_,_,tau,_,*weights = pool(rows)
    v = [effect(r) for r in rows]
    df = len(rows)-1
    scale = sum((y-log(b))**2/(s+tau) for y,s in v)/df
    h = t.ppf(.975,df)*sqrt(max(1,scale)/sum(1/(s+tau) for _,s in v))
    return b*exp(-h),b*exp(h)


def verify():
    url = ("https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
           "query=EXT_ID:38944045%20AND%20SRC:MED&resultType=core&format=json")
    with urlopen(url,timeout=25) as f:
        a, = json.load(f)["resultList"]["result"]
    if a["id"]!="38944045" or not all(x in a["abstractText"] for x in (
            "99 first FET cycles","subsequent cycles were performed with artificial",
            "174 (37%) of 476","159 (33%) of 476","162 (34%) of 476")):
        raise ValueError("recheck Ho abstract")
    table = ET.fromstring(fetch("PMC12821156","xml")).findall(".//table-wrap")[2]
    rows = [[" ".join("".join(c.itertext()).split()) for c in r] for r in table.findall(".//tr")]
    for label,counts in [("Total live birth among all patients",NEW_LIVE),
                         ("Pre-eclampsia among all patients",NEW_PE)]:
        row, = [r for r in rows if r[0]==label]
        if tuple(int(c.split()[0]) for c in row[1:3])!=counts[::2]:
            raise ValueError(label)
    if rows[1]!=["Natural ovulation (n=2185)","Programmed (n=2191)"]:
        raise ValueError("recheck Table 3 denominators")


def report():
    for name,rows in [("printed",LIVE),("strategy",replace_ho(333)),("loss",LOSS),
                      ("PE",PE),("updated PE",PE+(NEW_PE,)),
                      ("updated strategy",replace_ho(333)+(NEW_LIVE,))]:
        print(name,[round(x,5) for x in pool(rows)[:6]],"mKH",mkh(rows),
              "LOO above",sum(pool(rows[:i]+rows[i+1:])[1]>1 for i in range(len(rows)))
              if len(rows)>2 else None)
    print("counts above", [k for k in range(244,334) if pool(replace_ho(k))[1]>1])


if __name__=="__main__":
    verify()
    report()
