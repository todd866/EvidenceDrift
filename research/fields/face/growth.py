"""Cross-sectional brow resorption. All manual plot bounds are conditional."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from statistics import median, mean, stdev
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import sys


def rows(table):
    return [[' '.join(''.join(c.itertext()).split()) for c in r]
            for r in table.findall('.//tr')]


def read(path):
    tables = ET.parse(path/'grow.xml').findall('.//table-wrap')
    assert rows(tables[0])[1] == ['Brow ridge','5','15','13','4','9','46']
    assert rows(tables[3])[1] == ['Brow ridge','16.5','12.4','7.1','10.6','18.5','15.1 (11.3)']
    with ZipFile(path/'detail.docx') as z:
        doc = ET.fromstring(z.read('word/document.xml'))
    surface, shape = [[[''.join(c.itertext()) for c in r.findall('{*}tc')]
                       for r in t.findall('{*}tr')] for t in doc.findall('.//{*}tbl')]
    def extract(t, j, target):
        groups = [[int(r[j]) for r in t[i:i+5]] for i in [1,7,13]]
        assert [sum(x) for x in zip(*groups)] == list(map(int,target[1:6]))
        assert sum(map(sum,groups)) == int(target[6])
        print(target[0], 'cell sums', list(map(sum,groups)), 'printed',
              [int(t[i][j]) for i in [6,12,18]])
        return list(zip(*groups))
    n = extract(surface,2,rows(tables[0])[1])
    for j in [1,2]:
        extract(shape,j+1,rows(tables[1])[j])
    return n[2], n[4]


def extreme(values, counts, low):
    # Equal weight per collection. Swap any inverted pair to reach the extreme.
    weights = [F(1,len(counts)*n) for n in counts for _ in range(n)]
    return sum(a*b for a,b in zip(sorted(values),sorted(weights,reverse=low),strict=True))


def synthetic():
    # Two distinct assignments of identical stage distributions, in table order.
    h, l = 38.25563384707489, 23.464366152925116
    for young, old in [
        ([[24,27,21],[5,19,3,14],[6,4,7.1,1,16,2]], [[18.5,22,21,20],[2,19,1],[3,4]]),
        ([[1,5,2],[4,6,3,24],[14,27,16,7.1,19,21]], [[18.5,4,3,2],[20,1,19],[22,21]])]:
        stages = [[5,16.5,16.5,h,h],[5]*5+[12.4]*3+[l]*5+[h]*2,
                  sorted(sum(young,[])),[5,10.6,10.6,h],sorted(sum(old,[]))]
        yield stages,[mean(a)-mean(b) for a,b in zip(old,young)]


def main(path):
    m1,m3 = read(path)
    assert (m1,m3) == ((3,4,6),(4,3,2))
    for stages,d in synthetic():
        x = sum(stages,[])
        print('Table only, synthetic',list(map(median,stages)),round(mean(x),2),
              round(stdev(x),2),'changes', [round(v,2) for v in d])
    cases = [v for v in product(*(range(n+1) for n in m3)) if sum(v)>=5]
    print('Minimum collections with high adult',min(sum(x>0 for x in v) for v in cases))
    print('Minimum strict majorities',min(sum(2*x>n for x,n in zip(v,m3)) for v in cases))
    # Tenths of a percentage point. Widen the median readings by 0.1.
    for name,y,a in [('Ranges',[72]*7+[170]*6,[60]*4+[184]*5),
                     ('Quartiles',[10]*4+[72]*3+[110]*3+[170]*3,
                      [60]*2+[80]*2+[184]*2+[220]*2+[280])]:
        print(name,'equal-weight lower bound',float((extreme(a,m3,True)-extreme(y,m1,False))/10))
    # Hundredths. Opposite endpoints of the rounding interval favour compatibility.
    lower = sum((x-1515)**2 for x in [3500,8000,4500,2800])+7*(1505-720)**2
    print('Squared deviations, minimum contribution',lower/10000,
          'maximum budget',46*1135**2/10000)


if __name__ == '__main__':
    main(Path(sys.argv[1]))
