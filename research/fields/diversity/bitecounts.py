"""Reconcile printed aggregates in Lee et al. Tables 4 and 5."""
from fractions import Fraction as F
import re
import sys
import xml.etree.ElementTree as ET


def extract(path):
    d = ET.parse(path)
    def rows(i):
        t = d.find(f".//table-wrap[@id='t{i}-wjem-22-1301']")
        return [[''.join(c.itertext()).strip() for c in r] for r in t.iter('tr')]
    a = rows(4)
    head = sum(int(r[1].split('(')[0]) for r in a[2:6])
    start = next(i for i,r in enumerate(a) if r[0]=='Level of intervention')
    repairs = [int(r[1].split('(')[0]) for r in a[start+1:start+5]]
    b = rows(5)[1:]
    return head,repairs,[(r[0],int(r[1]),F(re.search(r'\(([.0-9]+)%',r[3])[1])/100,F(r[6])) for r in b]


def report(path):
    n,repairs,rows = extract(path)
    print('Table 4 pit bull body-site sum, intervention sum, OR count',n,sum(repairs),repairs[-1])
    print('Table 5 event sum',sum(t[1] for t in rows))
    print('category | events | dog share | crude share ratio using 967 | printed RR')
    for name,k,p,r in rows:
        print('%s | %d | %.2f%% | %.3f | %.2f'%(name,k,100*p,k/(967*p),r))
    _,k,p,r = rows[0]
    print('pit bull events implied at printed RR %.2f; dog share implied at 75 events %.3f%%' %
          (967*p*r,100*k/(967*r)))
    print('conditional scenario: fraction of 593 unknown events needed %.3f%%'%
          (100*(967*p*r-k)/rows[-1][1]))


if __name__ == '__main__':
    report(sys.argv[1])
