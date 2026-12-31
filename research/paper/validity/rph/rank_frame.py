"""Screen explicit full numeric SUCRA columns without imputing missing treatments."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from math import ceil
import sys
from fractions import Fraction as F
import gzip
import re
from xml.etree import ElementTree as ET


def text(x):
    return ' '.join(''.join(x.itertext()).split()) if x is not None else ''


def interval(s, scale):
    s = s.strip().rstrip('%').strip()
    if not re.fullmatch(r'(?:\d+|\d*\.\d+)', s):
        raise ValueError(s)
    step = F(1,10**len(s.partition('.')[2]))/scale
    center = F(s)/scale
    return max(F(0),center-step/2), min(F(1),center+step/2)


def audit(boxes):
    n = len(boxes)
    if n < 2 or any(l < 0 or h > 1 or l > h for l,h in boxes):
        raise ValueError("invalid rank box")
    # Smallest k scores must jointly beat at least k(k-1)/2 opponents.
    for label, values in (("low", [h for l,h in boxes]),
                          ("high",[1-l for l,h in boxes])):
        total = F(0)
        for k,x in enumerate(sorted(values),1):
            total += x
            deficit = F(k*(k-1),2*(n-1))-total
            if deficit > 0:
                return label,k,deficit
    return "pass",0,F(0)


def tables(root):
    for idx,t in enumerate(root.findall('.//table-wrap'),1):
        head = t.findall(".//thead/tr")
        if not head or 'sucra' not in text(t.find('.//thead')).lower():
            continue
        yield idx,t,head


def screen(root):
    for idx,t,head in tables(root):
        rows = t.findall('.//tbody/tr')
        header = head[-1]
        if len(rows)<3 or any(len(r)!=len(header) or any(
                c.get('colspan','1')!='1' or c.get('rowspan','1')!='1' for c in r)
                for r in [header]+rows):
            continue
        for j,c in enumerate(header):
            if not re.search(r'\bsucra\b',text(c),re.I):
                continue
            v = [text(r[j]) for r in rows]
            pct = '%' in text(c) or any('%' in s for s in v)
            try:
                unit = 100 if pct or any(F(s)>1 for s in v) else 1
                boxes = [interval(s,unit) for s in v]
                result = audit(boxes)
            except (ValueError,ZeroDivisionError):
                continue
            yield idx,j+1,unit,v,result



def lower_size(boxes):
    """Necessary size of any full network, even with omitted treatments."""
    n = len(boxes)
    for side in ([h for l,h in boxes],[1-l for l,h in boxes]):
        total = F(0)
        for k, val in enumerate(sorted(side),1):
            total += val
            if k >= 2:
                if total == 0:
                    return None
                n = max(n,1+ceil(F(k*(k-1),2)/total))
    return n


def first_only(mass, preferred):
    """Place preferred second unless first. Permute all remaining slots uniformly."""
    n = len(mass)
    if n < 2 or min(mass)<0 or sum(mass)!=1 or not 0<=preferred<n:
        raise ValueError("expected probability simplex and valid index")
    out = [F(0)]*n
    for top,p in enumerate(mass):
        for j in range(n):
            if j==top:
                out[j] += p
            elif j==preferred:
                out[j] += F(n-2,n-1)*p
            else:
                out[j] += F(n-2 if top==preferred else n-3,2*(n-1))*p
    return out


def focused(key,root):
    # Freeze endpoint layout only after checking clinical labels.
    for i,t,h in tables(root):
        if (key,i) not in {("PMC12488206",2),("PMC12665759",3),
                           ("PMC12665759",5),("PMC12665759",7),
                           ("PMC11974604",3),("PMC11974604",4)}:
            continue
        columns = [[text(r[j]) for r in t.findall('.//tbody/tr')
                    if text(r[j]) not in ('—','')] for j,c in enumerate(h[-1])
                   if 'SUCRA' in text(c)]
        if key=="PMC12665759":
            columns = [sum(columns,[])]
        for v in columns:
            boxes = [interval(s,100) for s in v]
            print(key,i,len(v),float(sum(map(F,v))),lower_size(boxes))
            if key=="PMC12488206":
                mass = [F(s)/100 for s in v]
                print("winners witnessed",[j+1 for j in range(len(v))
                      if (scores:=first_only(mass,j))[j] == max(scores)])


def replay(base):
    manifest = Path(__file__).with_name('rank_frame.tsv').read_text().splitlines()
    counts = Counter()
    seen = set()
    for line in manifest:
        key, digest = line.split()
        if key in seen or not re.fullmatch(r'PMC[0-9]+',key):
            raise ValueError("duplicate or malformed identity")
        seen.add(key)
        raw = gzip.decompress((base/(key+'.xml.gz')).read_bytes())
        if sha256(raw).hexdigest()!=digest:
            raise ValueError("changed XML "+key)
        root = ET.fromstring(raw)
        counts['frame'] += 1
        counts['header'] += int(bool(list(tables(root))))
        out = list(screen(root))
        counts['papers'] += bool(out)
        counts['columns'] += len(out)
        failed = [r for r in out if r[-1][0]!='pass']
        counts['flagged_papers'] += bool(failed)
        counts['flagged_columns'] += len(failed)
        if failed:
            print(key,[(i,j,reason,k) for i,j,_,_,(reason,k,gap) in failed])
            focused(key,root)
    print(dict(counts))
    return counts


if __name__ == "__main__":
    observed = replay(Path(sys.argv[1]))
    expected = dict(frame=418,header=83,papers=38,columns=82,flagged_papers=14,flagged_columns=24)
    if observed != expected:
        raise ValueError("frozen screen counts changed")
