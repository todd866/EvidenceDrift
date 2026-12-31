"""Select one reviewed witness for each *additional* trial, never count pooled papers per trial."""
import csv
from collections import defaultdict,Counter
from pathlib import Path
import sys

# Manually screened PubMed abstract witnesses, one per trial without a registry hit.
NUMERIC=set('21806579 26956551 26561614 31593582 25740882 40714031 28854590 28130435 26255087 22791754 27132052 25336707 24074027 28854592 25788569 28655015 33367742 39673334 32593936 27565253 28333318 27912901 24695882 28175316 31463874 26690008 33992421 32220517 29957401 29626233 31551154 30895237 29320655 32416978 30477915 32856073 38368518 32563188 30927417 39237545 33814126 39547931 38723189 30542782 33845988 30895244 34062308 34584462 37700375 34561715 38196458 26192876 26515147 33722477 34412973'.split())
LIMITED=set('28620528 29126319 21315341 35222266'.split())
SHARED=set('37699851 33534895'.split())
QUAL=set('31569274 29040589 32964939 24014214 34131726 37420186 39472511 33645399 39003483 34338114'.split())
REVIEW=set('33539543 35506389 33347618 34110001 32898291 33851429 33053612 34808697 29713542'.split())
PRESENCE=set('27397626 41625240 26635965 40447224 25599824 25296654 28333292 23993662 23993664 27855085 38824764 32000803 37886820 37632249'.split())


def recover(frame,edges):
    grouped=defaultdict(list)
    used=set()
    for r in edges:
        if r['nct'] not in frame:
            raise ValueError('trial outside frame')
        grouped[r['nct']].append(r)
    for k,t in frame.items():
        group=grouped[k]
        hits={r['pmid']:r['via'] for r in group if int(r['live'])}
        pm=''
        if int(t['numeric_L']):
            label='registry'
        elif not hits:
            label='no_hit'
        else:
            for name,candidates in [('numeric',NUMERIC),('limited',LIMITED),('shared',SHARED),
                                    ('qualitative',QUAL),('context',PRESENCE),('review',REVIEW)]:
                match=sorted(candidates.intersection(hits))
                if match:
                    pm=match[0]
                    label=name
                    break
            else:
                raise ValueError('unadjudicated '+k)
            if label=='numeric':
                # One publication explicitly separates two trial results.
                witness=pm
                if pm=='40714031':
                    witness={'NCT03740737':'RITA-1','NCT03738618':'RITA-2'}[k]
                if witness in used:
                    raise ValueError('duplicate numeric witness')
                used.add(witness)
        yield [k,t['industry'],t['results'],len(group),len(hits),label,pm,hits.get(pm,'')]


def main(path):
    with Path(__file__).with_name('full_frame.csv').open() as f:
        frame={r['nct']:r for r in csv.DictReader(f)}
    with path.open() as f:
        rows=list(recover(frame,csv.DictReader(f)))
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('nct industry posted links abstract_hits status witness_pmid route'.split())
    out.writerows(rows)
    for i in '01':
        rs=[r for r in rows if r[1]==i]
        print(i,len(rs),sum(bool(r[3]) for r in rs),Counter(r[5] for r in rs),file=sys.stderr)
        print(Counter((r[2],'ABSTRACT' in r[7]) for r in rs if r[5]=='numeric'),file=sys.stderr)


if __name__=='__main__':
    main(Path(sys.argv[1]))
