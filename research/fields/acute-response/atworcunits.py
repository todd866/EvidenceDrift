"""Verify the AtWoRC time unit and both citation screens. Python and curl."""
from hashlib import sha256
from pathlib import Path
from subprocess import check_output
import re
import sys
from xml.etree import ElementTree as ET

def fetch(name, url):
    if sys.argv[1:]:
        return (Path(sys.argv[1])/name).read_bytes()
    return check_output(['curl','-fsSL','--max-time','45','--retry','2',url])

source = fetch('atcost.html','https://www.cambridge.org/core/journals/cns-spectrums/article/canadian-economic-impact-of-improved-workplace-productivity-in-patients-with-major-depressive-disorder-treated-with-vortioxetine/02C90941BA64D632E6B30CB49EA60602').decode()
assert re.search(r'cumulative 52-week economic impact[^<]{1,230}C\$4550 when factoring in the cost of therapy',source)
# Europe PMC CITES:31120009_MED then CITES:37732077_MED, fixed OA subset.
# PMID, PMC number, SHA-256 of archived JATS XML.
direct = """
41184028 12584567 5dca11f0933417ba4500a5666a21dbdb8952e2064633be836e880c21bb65f736
41254696 12625635 66245d8edea1485a861ab33f229d869687abc5226e1c9ac465953357da3f9fad
40693923 12871415 b2955c66033c04a3131c24f20d81a00cb6467b0e8f975f09d36f0fc0be36df12
38863483 11166150 4f779f138797ae04176f52edb238fffdbf3d2667235bcebe61df919ed2642884
37732077 10508062 28059b5c1e3ddaf3e85965bb6a16d08d75372a3dbce85e9a20573db83b0eb1b3
37465430 10350542 0dbb3a1d9e7808b449b6bf59b333b30a5f82035d2830ecdd51e4bf64558b8c78
32214816 7081063 01f69ce96b4caac8ccfb9c049d15d128f156c9ff175231e56dbe482f8ecbb816
"""
later = """
40863400 12387601 4336047b712c3fc9cd08a8a328c5095e48c90501f638524970b539a129e44685
39685784 11642684 e3ef25e6d4690899707e78277af76068f650d8260e655a390db3b156d324a8c0
39670146 11635104 fc81cd1142fe0af9ac0921c81392bbb2a42d702f6ac916e136410341f2e60ed4
39619493 11608001 7d2501ae092419dafda6eb2a09d9b47b7eb3405605a82374b778a37f36240f70
39051384 11270281 3cc835fafcbc0389d6d455e8807c7203a1921080e16241c2cdcbd117d060d63a
"""

def flat(node):
    return ' '.join(' '.join(node.itertext()).split())

def scan(records,title):
    hits = {}
    for line in records.strip().splitlines():
        pmid,num,digest = line.split()
        name = 'PMC'+num+'.1'
        data = fetch(name,f'https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml')
        assert sha256(data).hexdigest()==digest
        root = ET.fromstring(data)
        assert root.find(".//article-id[@pub-id-type='pmid']").text==pmid
        ref, = [r for r in root.iter('ref') if title in flat(r).lower()]
        body = root.find('body')
        counts = re.findall(r'(?<!\d)(?:4[, ]?550|236[, ]?600)(?!\d)',flat(body))
        print(pmid,ref.get('id'),counts)
        if counts:
            hits[pmid] = [flat(p) for p in body.iter('p') if any(
                x.get('rid')==ref.get('id') for x in p.iter('xref'))]
    return hits

hits = scan(direct,'canadian economic impact')
assert set(hits)=={'37732077','38863483'}
assert any('4,550/per patient/per week' in p for p in hits['37732077'])
assert any('4550 per patient over the 52 weeks' in p for p in hits['38863483'])
assert not scan(later,'practical pathway')
print('source weekly equivalent',4550/52,'review literal annual equivalent',4550*52)
