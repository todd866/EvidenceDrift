"""Check the Maine prior authorization chain against archival PMC XML."""
import hashlib,sys,math
from pathlib import Path
from xml.etree import ElementTree as E
def source(pmc,digest):
    b=(Path(sys.argv[1])/('PMC'+pmc+'.xml')).read_bytes()
    assert hashlib.sha256(b).hexdigest()==digest
    return E.fromstring(b)
def text(node):return ' '.join(''.join(node.itertext()).split())
first=source('6498839','23440fa0bb35956cc44eff0e9d9b1a7e7d2062748e4739bd5f8d2f25fa61fd59')
starts=source('6524522','27c333997a5df3d68015bedad239b04c55fb829e14360727fc3c00a149704ce7')
later=source('3053119','0289b077b61662958084f8312456fa2aeca202c89236fa7ce7821323cd37057b')
assert '1.36–4.33' in text(first.find('.//abstract'))
assert '1.15–4.52' in text(first.find('body'))
assert '1.36–4.33' in text(later.find('body'))
for lo,hi in [(1.36,4.33),(1.15,4.52)]:
    print('log-symmetric midpoint',math.sqrt(lo*hi))
assert '32.3%' in text(starts) and 'no information on actual prescribing or requests for PA' in text(starts)
assert 'non-comparability of baseline trends' in text(later)
assert '$3.40' in text(first) and '$144,072' in text(first)
assert 5336*27==144072
print('constant monthly gap, slope starting month 0, slope starting month 1',
      [round(3.4*x,2) for x in [8,sum(range(8)),sum(range(1,9))]])
for row in list(later.iter('table-wrap'))[1].iter('tr'):
    if 'Emergency room visits' in text(row) or 'Psychiatric visits' in text(row):
        print([text(c) for c in row][-3:])
