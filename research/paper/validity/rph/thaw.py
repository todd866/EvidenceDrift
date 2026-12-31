"""Reconstruct the displayed clinical pregnancy synthesis and change one arm mapping."""
import csv
from pathlib import Path
import sys
import xml.etree.ElementTree as ET
from arm_screen import text
from comparator import Study, pool


def estimates(folder):
    tab=ET.parse(folder/'PMC8143007.xml').findall('.//table-wrap')[2]
    rows=[[text(c) for c in row] for row in tab.findall('.//tbody/tr')]
    counts=[tuple(map(int,r[1:5])) for r in rows[:3]]
    if counts!=[(60,195,40,166),(18,89,101,415),(189,321,285,531)]:
        raise ValueError(rows[:3])
    for label,first in [('printed',counts[0]),('timing_aligned',(40,166,60,195)),('omit',None)]:
        data=([first] if first else [])+counts[1:]
        stats=pool([Study(i,False,('short','overnight'),c) for i,c in enumerate(data)])
        yield label,*(round(x,6) for x in stats[:-1]),'|'.join(f'{100*t:.1f}' for t in stats[-1])


if __name__=='__main__':
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('scenario rr lower upper Q tau2 weights'.split())
    w.writerows(estimates(Path(sys.argv[1])))
