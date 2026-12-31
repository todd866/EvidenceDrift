"""Fixed Europe PMC frame. Cache completed pages privately to allow restart."""
import json
from pathlib import Path
import sys
import time
from urllib.parse import urlencode
from urllib.request import urlopen

QUERY = 'TITLE_ABS:(fracture OR fractures) AND TITLE:"meta-analysis" AND SRC:MED AND FIRST_PDATE:[2020-01-01 TO 2025-12-31]'


def collect(folder):
    folder.mkdir(parents=True,exist_ok=True)
    cursor = '*'
    seen = set()
    for i in range(100):
        path = folder/f'page{i:03d}.json'
        if not path.exists():
            url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(
                dict(query=QUERY,format='json',pageSize=100,resultType='core',cursorMark=cursor))
            for retry in range(4):
                try:
                    with urlopen(url,timeout=55) as f:
                        page=json.load(f)
                    break
                except OSError:
                    if retry==3:
                        raise
                    time.sleep(3*2**retry)
            rows=[{k:r.get(k) for k in ('id','title','abstractText','doi','pmcid','firstPublicationDate','journalTitle')}
                  for r in page['resultList']['result']]
            obj=dict(query=QUERY,cursor=cursor,next=page.get('nextCursorMark'),count=page['hitCount'],rows=rows)
            temp=path.with_suffix('.partial')
            temp.write_text(json.dumps(obj))
            temp.replace(path)
            time.sleep(.45)
        obj=json.loads(path.read_text())
        if obj['query']!=QUERY or obj['cursor']!=cursor:
            raise ValueError('stale page')
        for row in obj['rows']:
            if row['id'] in seen:
                raise ValueError('duplicate PMID')
            seen.add(row['id'])
        print(i,len(seen),obj['count'],flush=True)
        if len(seen)==obj['count']:
            return
        cursor=obj['next']
        if not cursor or not obj['rows']:
            break
    raise ValueError('incomplete frame')


if __name__=='__main__':
    collect(Path(sys.argv[1]))
