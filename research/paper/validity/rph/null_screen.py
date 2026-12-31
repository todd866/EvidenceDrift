"""Screen explicitly typed comparisons. Require adjacency, never infer the p target."""
import html
import json
from pathlib import Path
import re
import sys

NUM = r'-?(?:\d+(?:\.\d+)?|\.\d+)'
MATCH = re.compile(
    rf'\b(?P<metric>OR|RR|HR|MD|SMD|WMD|odds ratio|risk ratio|relative risk|mean difference)'
    rf'\b[\s=:(,]*?(?P<point>{NUM})[\s,;(\[]+95\s*%\s*'
    rf'(?:confidence intervals?\s*(?:[(\[]CI[)\]])?|CI)[\s:=(,\[]*'
    rf'(?P<lo>{NUM})\s*(?:to|-|,|~)\s*(?P<hi>{NUM})'
    rf'[\s;,\])]+p\s*(?P<op>[=<>])\s*(?P<p>{NUM})(?![0-9]|\.\d|[eE][+-]?\d|\s*[×x]\s*10)',re.I)


def scan(text):
    text = ' '.join(re.sub(r'<[a-zA-Z/][^>]*>', ' ', html.unescape(text or '')).split())
    text = re.sub('[−–—]', '-', text)
    text = re.sub(r'(\d\.)\s+(?=\d)', r'\1', text)
    for match in MATCH.finditer(text):
        metric = match['metric'].lower()
        neutral = 0 if metric in {'mean difference','md','smd','wmd'} else 1
        point,lo,hi,p = (float(match[k]) for k in ('point','lo','hi','p'))
        if not 0<=p<=1 or not lo<=point<=hi or lo==hi or (neutral and lo<0):
            label = 'malformed_or_inverted'
        elif neutral in (lo,hi) or (p==.05 and match['op']=='='):
            label = 'boundary'
        elif (lo>neutral or hi<neutral) and p>=.05 and match['op']!='<':
            label = 'excludes_null_high_p'
        elif lo<neutral<hi and p<=.05 and match['op']!='>':
            label = 'spans_null_low_p'
        elif (match['op']=='<' and p>.05) or (match['op']=='>' and p<.05):
            label = 'indeterminate'
        else:
            label = 'aligned'
        yield label,match[0]


def frame(folder):
    pages=sorted(folder.glob('page*.json'))
    seen=set()
    for path in pages:
        page=json.loads(path.read_text())
        for r in page['rows']:
            if r['id'] in seen:
                raise ValueError('repeated PMID')
            seen.add(r['id'])
            yield r
    if not pages or len(seen)!=page['count']:
        raise ValueError('incomplete retrieval')


def audit(folder):
    from collections import Counter,defaultdict
    counts=Counter()
    papers=defaultdict(set)
    for r in frame(folder):
        pmid=r['id']
        papers['all'].add(pmid)
        if r['abstractText']:
            papers['abstract'].add(pmid)
        for label,part in scan(r['abstractText']):
            papers['parsed'].add(pmid)
            papers[label].add(pmid)
            counts[label]+=1
            if label in ('excludes_null_high_p','spans_null_low_p'):
                papers['discordant'].add(pmid)
                print(pmid,r['pmcid'],label,part)
    print('frame', {k:len(v) for k,v in sorted(papers.items())})
    print('comparisons',dict(sorted(counts.items())))


if __name__=='__main__':
    audit(Path(sys.argv[1]))
