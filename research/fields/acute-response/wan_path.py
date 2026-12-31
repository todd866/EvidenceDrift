"""Rebuild Wan Figure 2B and check the frozen citation list against Crossref."""
from math import sqrt
from pathlib import Path
import json
import sys

# Displayed SMD, lower and upper CI.
rows = dict(Smolderen=(.25,.10,.41), Zuidersma=(.28,.05,.50),
            Vasiuk=(-3.74,-4.42,-3.05), vanMelle=(.12,-.10,.34),
            Strik06=(-2,-2.66,-1.34), Berkman=(-.35,-.43,-.27),
            Glassman=(-2.76,-3.05,-2.48), Strik00=(-.39,-.93,.15))


def pool(data):
    values = list(data.values())
    w = [(3.92/(hi-lo))**2 for x,lo,hi in values]

    def mean(weights):
        return sum(a*b[0] for a,b in zip(weights,values))/sum(weights)

    fixed = mean(w)
    q = sum(a*(b[0]-fixed)**2 for a,b in zip(w,values))
    tau2 = max(0,(q-len(w)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    v = [1/(1/a+tau2) for a in w]
    mu = mean(v)
    width = 1.96/sqrt(sum(v))
    return tuple(round(x,3) for x in (mu,mu-width,mu+width))


assert pool(rows) == (-1.023,-1.671,-.375)
for replace in (False,True):
    for omit in (False,True):
        data = rows.copy()
        if replace:
            data['Glassman'] = (-.14,-.35,.06)
        if omit:
            data.pop('Vasiuk')
        print('alternate Glassman',replace,'omit Vasiuk',omit,pool(data))

# Reference keys are deposit identifiers, not necessarily printed reference numbers.
edges = [
    ('10.3390/jcdd13070301','ref_143'),
    ('10.1038/s44161-026-00822-6','822_CR146'),
    ('10.1016/j.psychres.2026.117329','10.1016/j.psychres.2026.117329_bib0039'),
    ('10.1093/eurjpc/zwag144','2026032608242347600_zwag144-B4'),
    ('10.1016/j.pnpbp.2026.111801','10.1016/j.pnpbp.2026.111801_bb0485'),
    ('10.1007/978-3-662-72452-1_1','1_CR139'),
    ('10.3389/fphar.2025.1572578','B20'),
    ('10.4103/jmedsci.jmedsci_159_25','CIT0036-20260810'),
    ('10.3390/jcm15186967','ref_88'),
    ('10.1016/b978-3-437-21403-5.00054-0','10.1016/B978-3-437-21403-5.00054-0_bib7270'),
    ('10.1016/j.jpsychores.2026.113065','10.1016/j.jpsychores.2026.113065_bb0035'),
]
if __name__ == "__main__" and len(sys.argv) > 1:
    for i,(doi,key) in enumerate(edges):
        if sys.argv[1] == '--live':
            from urllib.request import urlopen
            with urlopen('https://api.crossref.org/works/'+doi,timeout=30) as r:
                record = json.load(r)['message']
        else:
            record = json.loads((Path(sys.argv[1])/f'cross{i}.json').read_text())
        assert record['DOI'].lower() == doi
        assert any(r.get('key') == key and r.get('DOI','').lower() ==
                   '10.1186/s12888-025-06843-y' for r in record['reference'])
    print('Crossref matches',len(edges))
