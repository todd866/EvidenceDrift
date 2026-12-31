"""Audit the review's stated horizon, preserving the original data."""
import csv
import sys
from ivf_bundle import ROWS,BASE,mh,sensitivity


def audit():
    for label,row in [('figure6',ROWS['Oudshoorn']),('tableII',(169,255,185,266))]:
        a,n,c,m=row
        for group,keys in [('high',BASE[:2]),('all',BASE),('add_Zhang',BASE+('Zhang',))]:
            source=dict(ROWS,Oudshoorn=row)
            rows=[source[k] for k in keys]
            yield [label,group,sum(r[1]+r[3] for r in rows),
                   *[f'{v:.6f}' for v in (a/n,c/m,a/n-c/m,*mh(rows),*sensitivity(rows))]]


if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow(('source pool denominator Oud_reduced Oud_standard Oud_difference '
                  'MH lower upper Q I2_pct DL DL_low DL_high').split())
    out.writerows(audit())
