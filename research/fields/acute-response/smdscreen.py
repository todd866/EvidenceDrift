"""Metadata-only output. Live Europe PMC records can change after the audit."""
from hashlib import sha256
from urllib.request import urlopen
from urllib.parse import urlencode
import json
query='SRC:MED AND JOURNAL:"Cochrane Database Syst Rev" AND TITLE_ABS:depress* AND ABSTRACT:SMD AND FIRST_PDATE:[2000-01-01 TO 2025-12-31]'
def fetch(query):
    url="https://www.ebi.ac.uk/europepmc/webservices/rest/search?"+urlencode(dict(query=query,format='json',pageSize=1000,resultType='core'))
    result=json.load(urlopen(url,timeout=65))
    assert result['hitCount']<=1000
    return [(r['id'],r.get('doi',''),r['title'],r.get('abstractText','')) for r in result['resultList']['result']]

import re, html
def norm(s):
    return ' '.join(re.sub('<[^>]+>',' ',html.unescape(s)).replace('−','-').replace('–','-').split())
num=r'(-?\d+\.\d\d)\b'
effect=re.compile(r'\bSMD\)?\s*[:=]?\s*'+num+r'(?: units)?[,; (]+95% (?:CI|confidence interval(?: \(CI\))?)\s*[:,=]?\s*'+num+r' to '+num,re.I)
count=re.compile(r'\b(\d[\d,]*) (?:participants|patients|people|women|adults|children|individuals)\b|\b(?:participants|n)\s*=\s*(\d[\d,]*)\b',re.I)
def scan(data):
    for pmid,doi,title,abstract in data:
        t=norm(abstract)
        for m in effect.finditer(t):
            tail=re.split(r'\)|\. |:|\b(?:SMD|MD|RR|OR|CI)\b',t[m.end():m.end()+92],1)[0]
            tail=re.sub(r'\b(?:studies|trials)\s*=\s*\d+,','',tail,flags=re.I)
            matches=list(count.finditer(tail))
            if len(matches)!=1:continue
            n=int(next(x for x in matches[0].groups() if x).replace(',',''))
            est,lo,hi=[round(float(x)*100) for x in m.groups()]
            if not lo<est<hi or n<4:continue
            yield pmid,n,est,lo,hi,t[m.start():m.end()]+tail

# Values in hundredths checked by hand against the linked analysis tables.
# Table comparisons are transcriptions, not fetched or independently adjudicated here.
tables={
    '38358047':[(533,-78,-109,-47)],
    '36375174':[(87,27,-65,118),(265,7,-43,57)],
    '37160297':[(1866,-22,-39,-6)],
    '35377466':[(1656,-47,-64,-30)],
    '32897548':[(746,1,-29,31)],
    '29144545':[(131,-128,-357,102)],
}

def flags(n,e,l,h):
    # Separate rounding to hundredths permits up to 2 hundredths of
    # residual in 2*estimate-lo-hi, and 1 hundredth of extra width.
    return abs(2*e-l-h)>2, n*(h-l+1)**2 < 783.984**2

def main(data):
    rows=sorted(r[:5] for r in scan(data))
    digest=sha256(json.dumps(rows).encode()).hexdigest()
    print('abstracts, matched abstracts, rows, distinct tuples',len(data),
          len({r[0] for r in rows}),len(rows),len(set(rows)))
    print(digest)
    counts=[0,0]
    for p,n,e,l,h in rows:
        mid,narrow=flags(n,e,l,h)
        if mid or narrow:
            print(p,n,e,l,h,'midpoint' if mid else '', 'width' if narrow else '')
            counts[0]+=mid
            counts[1]+=narrow
        if mid and p in tables:
            target=[r for r in tables[p] if r[0]==n]
            if target:print('  table',target)
    if digest=='1e4ec21b18df217fa97f88b4a7422ff5833689fd60a92dabe312a36ec9bd6b90':
        assert counts==[7,3]
        for p,values in tables.items():
            for n,e,l,h in values:
                assert not flags(n,e,l,h)[0]
                assert sum(r[0]==p and r[1]==n and flags(*r[1:])[0] for r in rows)==1
    else:
        print('Extraction differs from published snapshot. Recheck before comparing.')

if __name__=='__main__':
    assert flags(62,-16,-47,15)==(False,True)
    assert flags(162,-16,-47,15)==(False,False)
    assert flags(87,-27,-65,118)==(True,False)
    main(fetch(query))
