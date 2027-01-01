"""Check exact PDF versions and locate the passages. Python 3.12+, pypdf 7.4.2."""
from hashlib import sha256
from io import BytesIO
from pathlib import Path
from sys import argv
from unicodedata import normalize
from urllib.request import urlopen
from pypdf import PdfReader

sources = [
    ('cip.pdf', 'https://research-information.bris.ac.uk/ws/files/159142305/1_s2.0_S0140673617328027_main.pdf',
     '678c9a74cd96cde86bd39567c2e07b9edd653065a3a9d4d5277940a7936ece6c',
     ['withdrew for any reason', 'fluoxetine (0·88, 0·80–0·96)',
      'higher withdrawal rates than placebo', 'null, except agomelatine',
      '20% or more of participants', 'were more tolerable than']),
    ('nh.pdf', 'https://www.rightdecisions.scot.nhs.uk/media/4s1liz4m/mhs-mrg-49-difficult-to-treat-depression-pathway.pdf',
     '0f0ee62be0a54e6d06d031786616f85234bcee523c9d1e594ffcf8d23ca49b3b',
     ['Agomelatine and fluoxetine', 'better tolerated than placebo',
      'not directly applicable to TRD', 'Cipriani A et al.', 'Lancet 2018;391:1357-66']),
    ('can2.pdf', 'https://s18637.pcdn.co/wp-content/uploads/sites/4/CANMAT-2023-Update-on-Clinical-Guidelines-for-M.pdf',
     '9c59757e1b050a80a600cd62ed2d12362b1dcc300f3f10582e06dadfaea4a0db',
     ['a proxy for tolerability', 'Acceptability refers to all-cause',
      'Other Tolerability refers to side effects'])
]

def compact(s):
    return ''.join(normalize('NFKC', s).lower().split())

for name, url, digest, targets in sources:
    if len(argv) == 2:
        data = (Path(argv[1]) / name).read_bytes()
    else:
        with urlopen(url, timeout=60) as response:
            data = response.read()
    if sha256(data).hexdigest() != digest:
        raise ValueError(f'{name} changed, review before comparing')
    pages = [compact(p.extract_text()) for p in PdfReader(BytesIO(data)).pages]
    for i, target in enumerate(targets, 1):
        hits = [j for j, page in enumerate(pages, 1) if compact(target) in page]
        if not hits:
            raise ValueError((name, i))
        print(name, 'anchor', i, 'PDF pages', hits)

# Live HTML can change independently of the three versioned PDFs.
if len(argv) == 2:
    html = (Path(argv[1]) / 'ni.html').read_bytes()
else:
    with urlopen('https://evidence.nihr.ac.uk/alert/the-most-effective-antidepressants-for-adults-revealed-in-major-review/', timeout=60) as response:
        html = response.read()
for target in ('assessed as drop-out rate', 'the trials were all placebo controlled'):
    if compact(target) not in compact(html.decode('utf-8')):
        raise ValueError('Recheck NIHR HTML')
print('NIHR anchors present', sha256(html).hexdigest())
