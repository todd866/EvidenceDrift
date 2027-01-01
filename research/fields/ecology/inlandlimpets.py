"""Spatial constraints on VR003 shell finds. All internal distances in metres."""
import sys
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations, product
from math import dist, radians, tan
from pathlib import Path
from statistics import mean

import openpyxl


def read(path):
    assert sha256(path.read_bytes()).hexdigest() == '13715622f188fad0a8554c8366becc275bc2e2049e1e5c9e5359760e481ca356'
    with path.open('rb') as stream:
        b = openpyxl.load_workbook(stream, read_only=True, data_only=True)
        def rows(sheet):
            return list(b[sheet].values)[1:]
        positions = defaultdict(list)
        codes = {}
        for r in rows('base_spatial'):
            key = f'{r[0]}-{r[1]}'
            positions[key].append(r[6:9])
            codes[key] = r[2]
        shell = rows('mollusc_data')
        species = {r[0]: r[1].strip() for r in shell}
        assert len(species) == len(shell) == 26 and all(r[2] == 1 for r in shell)
        linked = {r[1]: ('VR003-'+str(r[39]), r[2]) for r in rows('lithic_data') if r[39]}
        assert len(linked) == 24
        assert all(linked[j] == (i, m) and codes[i] == 'LITHIC'
                   for i, (j, m) in linked.items())
        pairs = [(i,j,m) for i,(j,m) in linked.items() if i < j]
        b.close()
    return positions, codes, shell, species, pairs


def excess(p, q, angle):
    return abs(p[2]-q[2]) - tan(radians(angle))*dist(p[:2], q[:2])


def cover(points, angle, width):
    rank = {}
    for p in sorted(points, key=lambda x: x[2]):
        rank[p] = 1 + max((k for q,k in rank.items()
                           if excess(p,q,angle) > width), default=0)
    return max(rank.values(), default=0)


def thickness(points, angle):
    return max([0] + [excess(p,q,angle) for p,q in combinations(points,2)])


def report(path):
    pos, codes, shell, species, pairs = read(path)
    mid = {i: tuple(map(mean,zip(*pos[i]))) for i in species if i in pos}
    print('spatial codes', sorted(Counter(codes.get(i,'missing') for i in species).items()))
    for s in sorted(set(species.values())):
        records = [r for r in shell if species[r[0]] == s]
        print(s, len(records), 'burnt', sum(r[5]=='Y' for r in records))
    a,b = [mid[r[0]] for r in shell if r[3]]
    print('apices horizontal, vertical cm %.2f %.2f' % (100*dist(a[:2],b[:2]),100*abs(a[2]-b[2])))
    print('stone materials', sorted(Counter(m for _,_,m in pairs).items()))
    for angle in (0,10.8,15,20,25):
        worst = [(max(0, max(excess(p,q,angle) for p,q in product(pos[i],pos[j]))),m)
                 for i,j,m in pairs]
        print('angle',angle,'stone max cm %.3f excluding hrnf %.3f split at 5cm %d' %
              (100*max(worst)[0],100*max(x for x,m in worst if m!='hrnf'),sum(x>.05 for x,m in worst)))
    for mode in ('SHELL','POINT','BUCKET-INCLUDED'):
        ids = [i for i in mid if codes[i]=='SHELL' or mode=='BUCKET-INCLUDED'
               or (mode=='POINT' and codes[i]=='OTHER')]
        g = [i for i in ids if species[i]=='Cymbula granatina']
        a = [i for i in ids if species[i]=='Scutellastra argenvillei']
        print(mode,'granite above Argenville', sum(mid[i][2]>mid[j][2] for i,j in product(g,a)),
              'of',len(g)*len(a))
        if mode=='BUCKET-INCLUDED':
            continue
        for t in (10.8,15,20,25):
            gaps = [excess(mid[i],mid[j],t) for i,j in combinations(ids,2)]
            print("shell pairs split at 5cm", t, sum(x>.05 for x in gaps), "of", len(gaps))
        for group, keys in [('all',ids),('named limpets',g+a),('granite',g)]:
            pts = [mid[i] for i in keys]
            print(group,len(keys),'angle, minimum cm, bands at 2 5 10 15 20 cm')
            for t in (0,10.8,15,20,25):
                print(t,'%.3f' % (100*thickness(pts,t)),*(cover(pts,t,w/100) for w in [2,5,10,15,20]))
            print('omit one at 10.8/5',sorted(Counter(cover(pts[:k]+pts[k+1:],10.8,.05)
                                                     for k in range(len(pts))).items()))
            print('endpoint alternatives at 10.8/5',sorted(set(cover(p,10.8,.05)
                for p in product(*(pos[i] for i in keys)))))
    for i,j in [(8109,5553),(5553,2189),(8109,3423)]:
        p,q = (mid['VR003-'+str(k)] for k in (i,j))
        print(i,j,'horizontal, rise, excess mm %.3f %.3f %.3f' %
              (1000*dist(p[:2],q[:2]),1000*(q[2]-p[2]),1000*excess(p,q,10.8)))


if __name__ == '__main__':
    report(Path(sys.argv[1]))
