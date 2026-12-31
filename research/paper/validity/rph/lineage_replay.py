"""Replay the frozen discovery frame without a mutable OpenAlex query."""
import csv
import hashlib
import json
from pathlib import Path
import sys
import tempfile
import urllib.request
from lineage import trace
from septum import check


def replay(cache):
    with open(Path(__file__).with_name('lineage.csv')) as f:
        rows = list(csv.DictReader(f))
    works = []
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        for row in rows:
            doi = row['doi']
            works.append(dict(id='https://openalex.org/'+row['openalex'],
                              doi='https://doi.org/'+doi if doi else None))
            if row['xml_sha256']:
                p = row['source']
                name = p+'.xml'
                raw = ((cache/name).read_bytes() if (cache/name).exists() else
                       urllib.request.urlopen(f'https://pmc-oa-opendata.s3.amazonaws.com/{p}.1/{p}.1.xml',
                                              timeout=40).read())
                check(hashlib.sha256(raw).hexdigest()==row['xml_sha256'],p)
                (path/name).write_bytes(raw)
        (path/'liuseptforward.json').write_text(json.dumps(
            dict(meta=dict(count=len(works)),results=works)))
        check([list(map(str,r)) for r in trace(path)]==[list(r.values()) for r in rows],
              'replay differs')


if __name__=='__main__':
    replay(Path(sys.argv[1]))
