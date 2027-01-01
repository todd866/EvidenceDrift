"""Brow scores in tenths. Cieri et al. Table 1. See CONTEMPORARIES.md."""
from fractions import Fraction as F
from itertools import product
import csv
import sys

# Sums of sites with just one score, and the two pairs in each period.
single = (7451, 8498)
pairs = (((1855,1649),(1622,832)), ((1628,995),(906,966)))
q6,q9 = pairs[0][1]
early,late = (s+sum(map(sum,p)) for s,p in zip(single,pairs))

def check(path):
    with open(path) as f:
        rows = [r for r in csv.DictReader(f, delimiter='\t') if r['brow']!='.']
    assert len(rows)==22
    for i,period in enumerate(('early','late')):
        groups = {}
        male = []
        for r in rows:
            if r['period']!=period:
                continue
            x = F(r['brow'])*10
            groups.setdefault(r['site'],[]).append(x)
            if r['sex']=='M':
                male.append(x)
        assert sum(v[0] for v in groups.values() if len(v)==1)==single[i]
        assert [tuple(v) for v in groups.values() if len(v)>1]==list(pairs[i])
        assert (sum(male),len(male))==[(9858,6),(late,13)][i]
        if i==0:
            assert groups['Qafzeh']==[q6,q9]
        else:
            assert groups['Ohalo']==[1008]

def gaps():
    for a,b in product(product(*pairs[0]),product(*pairs[1])):
        yield F(single[0]+sum(a),70)-F(single[1]+sum(b),110)

def report():
    for label,total,n in [('all',early,9),('omit Q9',early-q9,8),
                         ('omit Qafzeh',early-q6-q9,7),('printed M',9858,6),
                         ('printed M plus Q9',9858+q9,7)]:
        print(label,n,'early mean, gap vs late',round(total/(10*n),3),
              round(float(F(total,n*10)-F(late,130)),3))
    g=list(gaps())
    print('one per site',len(g),'min mean max',*(round(float(x),3) for x in
          (min(g),sum(g)/len(g),max(g))))
    print('Qafzeh minus Ohalo',[(x-1008)/10 for x in (q6,q9)])
    print('Skhul and Qafzeh vs Ohalo',sorted((s+q-2016)/20 for s,q in product(*pairs[0])))
    print('same-site differences', [abs(x-y)/10 for group in pairs for x,y in group])

if __name__=='__main__':
    if len(sys.argv)>1:
        check(sys.argv[1])
    report()
