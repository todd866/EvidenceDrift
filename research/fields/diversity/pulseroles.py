"""Audit the order and uncertainty of aggregate LaNeta results in Dataset S4."""
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path
import sys
import openpyxl

SHA = '3ee9ce2b96bc813536a3d7d1527849da64508a9cb1cdc2e8a0d8f605fabce406'


@dataclass(frozen=True)
class Fit:
    row: int
    target: str
    left: str
    right: str
    distance: object
    values: tuple
    widths: tuple

    def oldest(self, years=27):
        return years*sum(self.values[:2])

    def envelope(self):
        spread = 27*sum(self.widths[:2])
        return self.oldest()-spread, self.oldest()+spread

    def positive(self):
        return all(x>h for x,h in zip(self.values,self.widths))


def read(path):
    if sha256(Path(path).read_bytes()).hexdigest()!=SHA:
        raise ValueError('unexpected workbook')
    rows = list(openpyxl.load_workbook(path,read_only=True,data_only=True).active.values)
    assert rows[3][4:8]==rows[3][8:12]==('t1','t2','m1','m2')
    result = []
    for i,r in enumerate(rows[4:],5):
        if r[0]:
            target = r[0]
        fit = Fit(i,target,r[1].strip(),(r[2] or '').strip(),r[3],r[4:8],r[8:12])
        assert abs(fit.oldest()-r[13])<1e-6 and abs(27*r[5]-r[12])<1e-6
        assert min(fit.widths)>=0
        result.append(fit)
    return result


def pairs(rows):
    groups = defaultdict(list)
    for r in rows:
        if r.target!='Sorong' and r.right:
            groups[r.target,tuple(sorted([r.left,r.right]))].append(r)
    for a,b in groups.values():
        assert (a.left,a.right)==(b.right,b.left)
    return list(groups.values())


def classify(groups, threshold, years=27):
    counts = [0,0,0]
    for group in groups:
        counts[sum(r.oldest(years)>threshold for r in group)] += 1
    return counts


def bracket(groups,dates,inflate):
    counts = [0,0,0]
    for a,b in groups:
        key = tuple(sorted((a.left,a.right)))
        if key not in dates[a.target]:
            continue
        t,se,_ = dates[a.target][key]
        # Expand each age range independently, a sensitivity test only.
        def overlaps(r):
            low = 27*(r.values[1]-inflate*r.widths[1])
            high = r.oldest()+inflate*27*sum(r.widths[:2])
            return low <= t+inflate*1.96*se and high >= t-inflate*1.96*se
        counts[sum(map(overlaps,(a,b)))] += 1
    return counts


def report(rows,dates):
    groups = pairs(rows)
    print('total, single reference, Sorong, Wallacean pairs',len(rows),
          sum(not r.right for r in rows),sum(r.target=='Sorong' for r in rows),len(groups))
    print('missing distance rows',*[r.row for r in rows if r.distance is None])
    duplicates = defaultdict(list)
    for r in rows:
        duplicates[r.values,r.widths].append(r.row)
    print('identical parameter and width rows',*[v for v in duplicates.values() if len(v)>1])
    print('years boundary | neither, one, both older')
    for years in (25,27,30):
        for b in (3500,10000):
            print(years,b,*classify(groups,b,years))
    for target in sorted({g[0].target for g in groups}):
        print(target,*classify([g for g in groups if g[0].target==target],3500))
    for label,subset in [('all',groups),('complete distance',[g for g in groups if all(r.distance==1 for r in g)]),
                         ('no Taiwan',[g for g in groups if 'Taiwan' not in (g[0].left,g[0].right)]),
                         ('omit duplicate blocks',[g for g in groups if not any(29<=r.row<=32 for r in g)])]:
        print(label,*classify(subset,3500))
    print('both lower endpoints above 3500',sum(all(r.envelope()[0]>3500 for r in g) for g in groups))
    print('opposite sides even at endpoints',
          [(a.row,b.row) for a,b in groups if min(a.envelope()[1],b.envelope()[1])<3500
           <max(a.envelope()[0],b.envelope()[0])])
    print('all four marginal lower endpoints positive',
          [r.row for g in groups for r in g if r.positive()])
    print('both orders all positive',[(a.row,b.row) for a,b in groups if a.positive() and b.positive()])
    print('both lower endpoints older rows',[(a.row,b.row) for a,b in groups
          if min(a.envelope()[0],b.envelope()[0])>3500])
    for inflate in (0,1):
        print('bracket MALDER in zero, one, two orders, expanded',inflate,*bracket(groups,dates,inflate))
    print('Daa Sorong Taiwan MALDER',*dates['Daa']['Sorong','Taiwan'][:2])
    print('row target recent older envelope lower upper | positive t1 t2 m1 m2')
    for r in rows:
        if r.target=='Sorong' or r.row in [39,40]:
            print(r.row,r.target,*(f'{v:.2f}' for v in (r.values[1]*27,r.oldest(),*r.envelope())),
                  *(int(a>b) for a,b in zip(r.values,r.widths)))


if __name__ == '__main__':
    import islanddates
    report(read(sys.argv[1]),islanddates.read(sys.argv[2]))
