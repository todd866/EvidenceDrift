"""Trace two abstract estimates. Optional local cache as described in ESCCHAIN.md."""
from hashlib import sha256
from pathlib import Path
import re
from urllib.request import urlopen
import sys
import xml.etree.ElementTree as ET
from contextlib import redirect_stdout
from io import StringIO

# This import verifies 2023 XML, figures and the transcription against their subtotals.
with redirect_stdout(StringIO()):
    from esc4111 import rows,response,pool,raw
mid=ET.fromstring(raw)
pins={
    "PMC10869574": "7ab63eb380387de7d5340a16a151291a720aaaa9da788a342e0e319af5377bab",
    "PMC11405046": "f6e04ed0146469b8b5c3fbf41da3120c47a6d40447e6a0457214be6f81cd1da7",
    "PMC11557551": "a00a1e58293513e14de058e628767b8d2e07b1052b388fb291d5800071685ead",
    "PMC11655517": "a0f8d3baa4d3a165ca4f8c3754b7df638736848015affff56c596a330a102a86",
    "PMC11759304": "01c3e95c6c0af19c7370f33b4dae97fc205e12ddd6414962774fbef34a396a69",
    "PMC11809177": "ea8a2e7a3156852dbbf448bcb39efe16ef4edf53e32e2b15a8bd318cdd514e3a",
    "PMC12209303": "ecb1aefae8a190e881db3339423a3019f161ff07e5598519b03deb446545536c",
    "PMC12500817": "15f8c7f2592857b22bf7436f6a4b68d96ce9617352946efdc9c8cf06656bfc52",
    "PMC12783789": "280f7d4ab69d3bf8f04ad16754b5b8da110668562ad0c296483724d5006493fc",
    "PMC12902959": "cdf2f7a02241c5b8634aec677cddd80a918c857478e70505f1c0854947205b09",
    "PMC13009148": "58815174ac7b1630ea3b7758f89ce129af4a1e386eb4ade8a52bf3c30e63526f",
    "PMC13022901": "17efdc2cffae672028ea8dd6737deebcdf01c85b5e15b7983625aca521b5838f",
    "PMC13076089": "96a2b083727a0137b871011db2e254eeacb25a2e9b5d638f25cf097495d975c4",
    "PMC13183980": "48f82b526651a92ae035269c82e2c26f2f1fb24f92db1003c6da533825c15dfc",
    "PMC13342514": "e1dfd0450d8ebb5cfe97e016a1da674c00dd8a8168bd4cce38751ba952b02468",
    "PMC13367596": "436fccb9a9018404599c1a008b823c8f22ff17be163aff20067a9bd022471ba6",
    "PMC13571199": "8d0d85c5a2062311828a7484d1bfa71a9966f6338d02647fa3d09bafc168053e",
    "PMC13629126": "a7095c2f398c8ee0c819930f110370316440328639f5c310bc0f89ad6c706283",
    "PMC13633451": "b0fa7581808c95f852240407f8bab51b27a992374df0f9e6c1472ad78f223b95",
    "PMC13669680": "bd593d27b2cc9494bad8cb67372dbf79f50ac058eda7cf5db6dbf66bc3034163",
    "PMC13693230": "45a21f11f2d80ffac9498696b731affa93f272bca0b889e01c1bc1d0351f12e3",
    "PMC13720856": "f360e973c1161bf7f32156a9ba06993c21e3bff4c603aafce3a69b02450454b7",
    "PMC13729473": "bebae3b8768ab96d2a12bed1fe4e0872aa731baabf65a949a1b76f6b8868541a",
}
no_xml_pmids="43215070 42508696 42454596 42544431 42372810 41690627 41241123 41240758 40956419 40576678 39576355 40535689".split()
assert len(pins)+len(no_xml_pmids)==35

def fetch(pmc,digest,old=False):
    name=pmc+'.1'
    url=f'https://pmc-oa-opendata.s3.amazonaws.com/{name}/{name}.xml'
    path=name if old else 'escforward/'+name+'.xml'
    buf=(Path(sys.argv[1])/path).read_bytes() if sys.argv[1:] else urlopen(url,timeout=45).read()
    assert sha256(buf).hexdigest()==digest
    return ET.fromstring(buf)

def flat(node):
    return ' '.join(''.join(node.itertext()).split())

def match(s):
    return re.findall(r'(?<![0-9])0[.]\d{2}(?![0-9])',s)

target=['0.67','0.50','0.87','0.53','0.30','0.93']
def has_six(s):
    nums=match(s)
    return any(nums[i:i+6]==target for i in range(len(nums)-5))

old=fetch('PMC4164382','80e84d1b5985efb0e456ebce686d653ae8fdd788b521323ef9cc1768ad7d954e',True)
for paper,measure in [(old,'OR'),(mid,'RR')]:
    abstract=flat(paper.find('.//abstract'))
    assert has_six(abstract)
    for x in ['0.67','0.53']:
        assert measure+' '+x in abstract
assert 'CD006532' in flat(mid.find(".//ref[@id='CR20']"))
for n,data in [(1,response),(4,rows)]:
    table,=[t for t in old.iter('table-wrap') if flat(t).startswith(f'Comparison {n}Failure')]
    r,=[r for r in table.iter('tr') if flat(r[0])=='1.1 Versus Citalopram']
    assert [flat(c) for c in r[1:3]]==['6','1823'] and 'Odds Ratio' in flat(r[3])
    shared=[v for v in data if v[0]!='Ou']
    assert sum(n+m for _,a,n,b,m in shared)==1823
    values=['%.2f'%v for v in pool(shared,True)[:3]]
    assert values==match(flat(r[4]))
    print('2009 table and six-row reconstruction',n,values)

hits=[]
linked=0
for pmc,digest in pins.items():
    x=fetch(pmc,digest)
    ref,=[r for r in x.iter('ref') if any(s in flat(r).lower() for s in
         ['05382-8','38001423','escitalopram versus other antidepressive agents for major depressive disorder'])]
    ps=list(x.iter('p'))
    direct=[p for p in ps if any(ref.get('id') in a.get('rid','').split() for a in p.iter('xref'))]
    linked+=bool(direct)
    if any(has_six(flat(p)) for p in ps):
        hits.append(pmc)
        assert any(has_six(flat(p)) and 'RR' in flat(p) for p in direct)
        print('citation with both estimates',pmc,ref.get('id'))
print('articles, directly linked, matches',len(pins),linked,len(hits))
assert linked==22 and hits==['PMC13720856']
