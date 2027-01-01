"""Check report identities and enrollment arithmetic against pinned public JATS."""
import hashlib
import re
import subprocess
import xml.etree.ElementTree as ET

def fetch(pmc, digest):
    stem = f'PMC{pmc}.1'
    url = f'https://pmc-oa-opendata.s3.amazonaws.com/{stem}/{stem}.xml'
    data = subprocess.check_output(['curl', '-fsSL', '--max-time', '45', url])
    assert hashlib.sha256(data).hexdigest() == digest
    return ET.fromstring(data)

def text(node):
    return ' '.join(''.join(node.itertext()).split())

review = fetch(12459035, '4d9068227a833c3f2836b55abf3f48eb0a2975540d2b8c69fef054a7e74cd31c')
pilot = text(fetch(6911955, '82165ac4e44df5a6e0c8473a4d871082e4882571ecb847dfc4ffe3f62894cf46'))
trial = text(fetch(7066840, 'c83a09c69dc2b7ead8bfcd51dec1760e1b89e8f94f2351b9c95820cbc1058c63'))
assert '471 participants' in text(review) and 'only counted once' in text(review)
counts = {}
for row in review.findall(".//table-wrap[@id='Tab3']//tr"):
    if len(row) > 2 and row[0].tag == 'td':
        ref = int(re.search(r'\[(\d+)\]', text(row[0]))[1])
        counts[ref] = int(re.search(r'n = (\d+)', text(row[2]))[1])
assert counts == {64:60, 30:156, 31:40, 53:156, 32:51, 67:108, 33:56}, counts
grade = text(review.find(".//table-wrap[@id='Tab4']"))
assert '367 (4 RCTs of generally good quality [32, 33, 53, 67])' in grade
assert '367 (5 RCTs of generally good quality [30, 32, 33, 53, 67])' in grade
assert 'waves 1 and 2 (Luttenberger et al., 2015)' in pilot
assert 'waves 3 and 4 (Stelzer et al., 2018)' in pilot
assert 'combined the two samples' in pilot and '108 participants fulfilled' in pilot
assert '79 participants were randomly assigned to the BPT, 77 to the CBT, and 77 to the EP' in trial
assert counts[30] == counts[53] == 79+77
long = counts[67]+counts[53]
short = long+77
print('long report sum, cohort reconstruction',sum(counts[i] for i in [32,33,53,67]),long)
print('short cohort reconstruction, all enrollment',short,short+counts[64]+counts[31])
