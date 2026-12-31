"""Reconstruct age margins, contrast estimands and check the cited source versions."""
from hashlib import sha256
from math import erfc, sqrt
from urllib.request import urlopen
from xml.etree import ElementTree
from selection import Arm, STAR, bounds


def matches(x,n,r):
    # r in tenths of a percent, conventional half-up
    return (2*r-1)*n <= 2000*x < (2*r+1)*n


def feasible(arm, itt, older, rate, young_rate):
    s,x = older
    return [(n,y) for n in range(s,arm.total-arm.selected+s+1)
            for y in range(x,itt-arm.events+x+1)
            if matches(y,n,rate) and matches(itt-y,arm.total-n,young_rate)]


def reconstruct():
    out = []
    for a,itt,old,r,q in zip(STAR,(138,144),((122,62),(145,54)),(411,357),(425,503)):
        [(n,y)] = feasible(a,itt,old,r,q)
        out.append(((Arm(n,*old),y),
                    (Arm(a.total-n,a.selected-old[0],a.events-old[1]),itt-y)))
    return tuple(zip(*out))


def contrast(group, itt):
    rates = [(y,a.total) if itt else (a.events,a.selected) for a,y in group]
    p,q = [y/n for y,n in rates]
    return p-q, sum(y*(n-y)/n**3 for y,n in rates)


def interaction(groups, itt):
    (a,v),(b,w) = [contrast(g,itt) for g in groups]
    return a-b, erfc(abs(a-b)/sqrt(2*(v+w)))


def verify():
    def fetch(url,expected):
        data = urlopen(url,timeout=60).read()
        if sha256(data).hexdigest()!=expected:
            raise ValueError('source changed: '+url)
        return data
    import pymupdf
    pdf = fetch('https://d4z821dl16yci.cloudfront.net/pdf/Munne-2019-FS-STAR-CRT.pdf',
                'b1c9dfdb5ddc2fd8b7d764912bdcd8388e02ada99bd75a25313fd771433c0a6e')
    with pymupdf.open(stream=pdf,filetype='pdf') as doc:
        for page,values in [(0,['137/274','143/313','138/330','144/331','62/122','54/145']),
                            (3,['26/151','16/179']),(4,['42.5% vs. 50.3%','41.1% vs. 35.7%'])]:
            text = ' '.join(doc[page].get_text().split())
            if any(v not in text for v in values):
                raise ValueError(page)
    xml = fetch('https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8656313/fullTextXML',
                '3af669dcd1a1ac2844cc8497ceffe48164f9bb68d5e9c45bed05764ee5db339b')
    root = ElementTree.fromstring(xml)
    [p] = [e for e in root.iter('p') if 'STAR trial' in ''.join(e.itertext())]
    [link] = [e for e in p.iter('xref') if e.get('ref-type')=='bibr']
    [ref] = [e for e in root.iter('ref') if e.get('id')==link.attrib['rid']]
    if '14%' not in ''.join(p.itertext()) or '2017' not in ''.join(ref.itertext()):
        raise ValueError('citation changed')
    print('source snapshots checked')


if __name__=='__main__':
    groups = reconstruct()
    for g in groups:
        print(g, [contrast(g,i)[0] for i in (False,True)])
        print([float(z) for _,z,_ in bounds(*(a for a,y in g))])
    print([interaction(groups,i) for i in (False,True)])
    verify()
