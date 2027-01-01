"""Reconstruct compatible requests from rounded summaries of experiment 1."""
from itertools import combinations_with_replacement, permutations
from pathlib import Path
from xml.etree import ElementTree
from hashlib import sha256
import sys


def triples(mean, sd):
    # Units of 0.1 percentage points. Square the sample SD interval.
    for t in combinations_with_replacement(range(25), 3):
        if not (2*mean-1)*72 <= 2000*sum(t) < (2*mean+1)*72:
            continue
        variance6 = 3*sum(x*x for x in t)-sum(t)**2
        if (2*sd-1)**2*6*24**2 <= 2000**2*variance6 < (2*sd+1)**2*6*24**2:
            yield t


def source(path):
    raw = Path(path).read_bytes()
    assert sha256(raw).hexdigest() == '82027c212b98c3f9b5f4115d036485051117a595319c06ff765de043cf43c34e'
    table = ElementTree.fromstring(raw).find(".//table-wrap[@id='pone-0007416-t001']")
    rows = [r for r in table.findall('.//tr') if len(r.findall('td')) == 13]
    data = {r[0].text.strip():tuple(int(c.text) for c in r[1:]) for r in rows if r[1].text.strip().isdigit()}
    total, taken, prompted, voluntary = (data[key] for key in
        ('tool transfer','tolerated theft','upon request','voluntary'))
    assert all(t == a+b+c for t,a,b,c in zip(total,taken,prompted,voluntary))
    assert sum(total)==170 and sum(prompted)==127
    return total, prompted


def report(path):
    total, prompted = source(path)
    # Recipient group, donor columns (zero based), mean and sample SD of requests.
    groups = [('mother',1,847,158),('offspring',0,931,87),
              ('higher',7,639,481),('lower',6,111,127)]
    requests = 0
    for name,i,m,s in groups:
        (t,) = triples(m,s)
        a = prompted[i:i+6:2]
        b = total[i:i+6:2]
        choices = sorted({v for v in permutations(t) if all(x<=y for x,y in zip(a,v))})
        assert choices
        requests += sum(t)
        print(name,'obtained',b,'prompted',a,'requests',choices)
        print('active after request',sum(a),'/',sum(t))
    print('role total',requests,'pooled',176,'gap',requests-176)
    assert requests == 182
    for j in range(3):
        print('omit pair',j+1,'higher minus lower acquisitions',
              sum(total[7::2])-sum(total[6::2])-total[7+2*j]+total[6+2*j])


if __name__ == '__main__':
    report(sys.argv[1])
