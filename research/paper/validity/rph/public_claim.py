"""Fail closed if either public source changes. No participant data."""
import json
import re
from html import unescape
from math import sqrt
from urllib.request import urlopen

HRA='https://www.hra.nhs.uk/planning-and-improving-research/application-summaries/research-summaries/evaluating-ida-on-day-5/'
MED='https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:39122964%20AND%20SRC:MED&format=json&resultType=core'


def classify(lo,hi,margin):
    # Integers in tenths of a percentage point, higher is better.
    if not (-1000<=lo<=hi<=1000 and 0<margin<=1000):
        raise ValueError('invalid limits')
    return dict(clear_margin=lo > -margin,includes_zero=lo<=0<=hi,
                entirely_below_margin=hi < -margin)


PMC='https://pmc-oa-opendata.s3.amazonaws.com/PMC11564097.1/PMC11564097.1.xml'


def check(abstract,page,article):
    def plain(s):
        return ' '.join(unescape(re.sub('<[^>]+>',' ',s)).split())
    a,h=map(plain,(abstract,page))
    full=plain(article)
    conditions=[
        '10.1038/s41591-024-03166-5' in full,
        '39.8% (212 of 533 patients) and 43.5% (232 of 533 patients)' in full,
        '21.3 ± 18.1 seconds' in full and '208.3 ± 144.7 seconds' in full,
        'same embryos across three laboratories' in full,
        'noninferiority margin of 5%' in a,
        'not able to demonstrate noninferiority' in a,
        'risk difference -1.7%; 95% confidence interval -7.7, 4.3' in a,
        'ACTRN12620000197932' in h,
        'Vitrolife A/S' in h,
        'comparable to standard assessment' in h,
        'without compromising clinical outcomes' in h,
        '21.3 seconds versus 208.3 seconds' in h,
        not re.search(r'non[- ]?inferior|confidence interval|7[.]7|5% margin',h,re.I),
        re.findall(r'(\d+) of (\d+) patients',a)==[('248','533'),('257','533')],
        re.findall(r'(\d+) of (\d+) patients',h)==[('257','533'),('248','533'),('232','533'),('212','533')],
        'iDAScore group exhibited a clinical pregnancy rate of 46.5%' in a,
        '48.2% (257 of 533 patients) in the control group' in h,
        '46.5% (248 of 533 patients) in the iDAScore group' in h]
    if not all(conditions):
        raise ValueError('re-adjudicate source checks '+str([i for i,c in enumerate(conditions) if not c]))
    return classify(-77,43,50)


def wald(e,c,n):
    p,q=e/n,c/n
    d=100*(p-q)
    w=196*sqrt((p*(1-p)+q*(1-q))/n)
    return [round(k,3) for k in (d,d-w,d+w)]


def read(url):
    with urlopen(url,timeout=35) as r:
        return r.read().decode()


if __name__=='__main__':
    r=json.loads(read(MED))['resultList']['result'][0]
    if r['doi']!='10.1038/s41591-024-03166-5':
        raise ValueError('wrong article')
    print(check(r['abstractText'],read(HRA),read(PMC)))
    print('unadjusted pregnancy',wald(248,257,533),'birth',wald(212,232,533))
