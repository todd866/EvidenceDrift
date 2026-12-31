"""Reproduce selection of the first finding from sixteen distinct flagged papers."""
from hashlib import sha256
from pathlib import Path
import sys
from xml.etree import ElementTree as ET
from panel_audit import trauma
from cap_screen import text

SEED='024704a275e5c5c39a4c96436ba0c12d7cff91f3'
# Ordered record of human/agent source reading. Anchors are regression checks only.
REVIEW=[
('13327555','conditional',['430 (16.9%)','124 (22.1%)','307 (15.5%)']),
('3673816','direct',['99 (40.7)','26 (23.2)','72 (55.8)']),
('11684849','conditional',['418 (26.5)','230 (95.0)','11 (44.0)']),
('9887835','conditional',['Asian363.4','1.79 (1.11–2.89)']),
('11133898','conditional',['Non-CKD (n = 62)','17.2%']),
('11349335','direct',['293 (61.9)','287 (80.8)','0.02','p < 0.0001']),
('13588819','conditional',['median 3 vs. 6 days','2 (1–2)']),
('13273372','unresolved',['68 (36.4%)','23 (12.3%)','13 (7.0%)']),
('4767566','direct',['211504','141494','79123']),
('11366269','direct',['13.40±1.95','13.15±2.31','12.51±2.59']),
('9416763','unresolved',['$22,862','$21,886','$9,967']),
('13199829','direct',['134 (46.1%)','157 (54.0%)']),
('13552341','direct',['2.8 (10.71)','1.0 (0.0, 9.0)']),
('3338082','direct',['538 eligible patients','150 (26%)']),
('9601128','direct',['153 patients','45 (28.8%)']),
('9545392','direct',['0.05 (0.01–0.32)','0.39 (0.10–1.60)'])]


def select(rows):
    return sorted((r['id'] for r in rows if r['finding']),
                  key=lambda k:sha256((SEED+':'+k).encode()).digest())[:16]


def check(folder):
    from collections import Counter
    rows,pending=trauma(folder)
    if pending or len(rows)!=116 or sum(bool(r['finding']) for r in rows)!=94:
        raise ValueError('screen changed')
    for key,(pmc,tag,anchors) in zip(select(rows),REVIEW,strict=True):
        if key!='PMC'+pmc:
            raise ValueError(key)
        root=ET.parse(sorted(folder.glob(key+'.*xml'))[-1])
        body=''.join(text(root.getroot()).split())
        for a in anchors:
            if ''.join(a.split()) not in body:
                raise ValueError((key,a))
    return Counter(tag for _,tag,_ in REVIEW)


if __name__=='__main__':
    print(check(Path(sys.argv[1])))
