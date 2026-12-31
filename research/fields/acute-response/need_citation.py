"""Verify two citation paths and what survives binary recoding."""
from contextlib import redirect_stdout
from io import StringIO
from xml.etree import ElementTree as ET
from hashlib import sha256
from urllib.request import urlopen
from collections import Counter
with redirect_stdout(StringIO()):
    from revision_pairs import us,vol,inv

def check(i,digest,ref,tag,claim):
    raw=urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/PMC{i}.1/PMC{i}.1.xml',timeout=30).read()
    assert sha256(raw).hexdigest()==digest
    root=ET.fromstring(raw)
    def clean(e):
        return ' '.join(''.join(e.itertext()).split())
    cited=clean(root.find(f'.//ref[@id="{ref}"]'))
    assert 'Gardner' in cited and '1385' in cited
    hits=[clean(e) for e in root.findall('.//'+tag)
          if e.find(f'.//xref[@rid="{ref}"]') is not None and claim in clean(e)]
    assert len(hits)==1

check(6320377,'e2e1cc6d54f212382a40e677b97583c45903df89cd5f1ba5e33c2856228afa44',
      'B10','p','necessary and useful')
check(12459180,'abde94d4050dd6edfe372ba240039d9d9c6783a7632aef1285d15f8dcbc6aec2',
      'CIT0018','tr','majority of involuntary patients did not believe they needed hospitalisation')

diss=lambda tab:tab['UU']+tab['UY']
assert diss(inv)==36 and diss(vol)==26 and sum(inv.values())==76
print('dissent given involuntary, involuntary given dissent',36/76,36/62)
assert (64-26)<40
# Each marginal distribution has two occupied categories. The identities
# and observed binary transitions are preserved in both constructions.
for pre,post in [((3,6),(1,4)),((1,4),(3,6))]:
    pairs=[(pre[a=='Y'],post[b=='Y']) for (a,b),n in us.items() for _ in range(n)]
    assert Counter(('Y' if a>3 else 'U')+('Y' if b>3 else 'U') for a,b in pairs)==us
    up=sum(b>a for a,b in pairs)
    down=sum(b<a for a,b in pairs)
    print('constructed six-level movement',up,down)
    assert (up,down)==((33,228) if pre==(3,6) else (252,9))
