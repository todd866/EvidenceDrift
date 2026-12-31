"""Audit Poppler layout text. Keep missing estimates out of downstream risk arithmetic."""
import csv
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

SOURCE='https://www.eshre.eu/-/media/sitecore-files/Guidelines/COS/2025/2025_Annex-6_Summary-of-findings-tables_.pdf'
DIGEST='3040298dc645ab9b9ded8a94950b36d0832b51763f4768be6c4978ff823c0051'


def screen(text):
    for p,page in enumerate(text.split('\f'),1):
        lines=page.splitlines()

        def hits(pattern):
            return [(i,m.start()) for i,l in enumerate(lines) for m in re.finditer(pattern,l,re.I)]

        def preceding(anchor,positions,dx):
            i,x=anchor
            matches=[(j,y) for j,y in positions if 0<=i-j<=2 and abs(x-y)<=dx]
            if len(matches)!=1:
                raise ValueError((p,anchor,'ambiguous layout'))
            return matches[0]

        used=set()
        for idx,(est,ci) in enumerate(zip(hits(r'\bestimable\b'),hits(r'\(0 to 0\)'),strict=True),1):
            neg=preceding(est,hits(r'\bnot\b'),7)
            zero=preceding(ci,hits(r'\b0 per 1,000'),2)
            if (abs(est[0]-ci[0])>2 or zero[1]>=neg[1] or
                    zero in used or neg in used):
                raise ValueError((p,idx,'unpaired cells'))
            used.update((zero,neg))
            yield [p,idx,zero[0]+1,ci[0]+1,neg[0]+1,est[0]+1,'quarantine',None]


def main(path):
    if sha256(path.read_bytes()).hexdigest()!=DIGEST:
        raise ValueError('source changed')
    text=subprocess.check_output(['pdftotext','-layout',str(path),'-'],text=True)
    rows=list(screen(text))
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('page ordinal zero_line ci_line not_line estimable_line status usable_risk'.split())
    out.writerows(rows)


if __name__=='__main__':
    main(Path(sys.argv[1]))
